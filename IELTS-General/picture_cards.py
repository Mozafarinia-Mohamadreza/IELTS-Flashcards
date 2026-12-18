import ctypes
import hashlib
import html
import io
import json
import os
import queue
import random
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import date, timedelta

import customtkinter as ctk

try:
    from PIL import Image
except ImportError:  # the app still works, just without pictures
    Image = None
try:
    from tkinter import filedialog, messagebox, ttk
except ImportError:  # only when tkinter is missing (tests)
    filedialog = messagebox = ttk = None

from general_deck import load_deck

DATA = os.path.join(os.path.expanduser("~"), "picture_flashcards.json")
IMG_DIR = os.path.join(os.path.expanduser("~"), "picture_flashcards_images")
FONT = "Segoe UI"
ACCENT_LANG = {"us": "en-US", "uk": "en-GB"}
SESSION_OPTIONS = [5, 10, 20, 30, 50]
TOPIC_ALL, TOPIC_STAR, TOPIC_MINE = "All topics", "★ Starred", "My words"

# (light, dark)
BG = ("#f4f5fa", "#0d0e12")
CARD = ("#ffffff", "#1b1c22")
FIELD = ("#eef0f6", "#24262e")
TEXT = ("#14161c", "#e9eaf0")
MUTED = ("#6b7280", "#8b8d98")
LINE = ("#d9dce6", "#2a2c35")
HILITE = ("#e6ebff", "#1f2330")
ACCENT = ("#4a63e7", "#aebffb")
ACCENT_HOVER = ("#3b52cf", "#c3d0fd")
ON_ACCENT = ("#ffffff", "#10131f")
GREEN = ("#16a34a", "#4ade80")
ORANGE = ("#d97706", "#fbbf24")
DANGER = ("#dc2626", "#f87171")
DANGER_HOVER = ("#fee2e2", "#3b2326")
WORD_C = "#6d6fe0"
IDIOM_C = "#e8923a"
COLL_C = "#2f9e92"

KIND_COLOR = {"word": WORD_C, "idiom": IDIOM_C, "collocation": COLL_C}
KIND_TAG = {"word": " WORD ", "idiom": " IDIOM ", "collocation": " COLLOCATION "}
KINDS = (("word", "Word"), ("idiom", "Idiom"), ("collocation", "Collocation"))
POS_FULL = {"v": "verb", "n": "noun", "adj": "adjective", "adv": "adverb", "phr v": "phrasal verb"}
POS_SHORT = {"v": "v.", "n": "n.", "adj": "adj.", "adv": "adv.", "phr v": "phr. v."}
CHIP_LABEL = {"word": "Words", "idiom": "Idioms", "collocation": "Colloc.", "star": "★ Star"}
CHIP_ORDER = ("word", "idiom", "collocation", "star")
NEW_MIX = ["word", "word", "idiom", "collocation", "word"]  # new cards per day are mixed 3:1:1
NEW_OPTIONS = [5, 10, 15, 20, 30, 50]

# days until the next review after reaching box N (1..5)
INTERVALS = {1: 0, 2: 1, 3: 3, 4: 7, 5: 14}

UA = {"User-Agent": "FlashcardsApp/1.0 (personal study tool)"}


def F(size, weight="normal", **kw):
    return ctk.CTkFont(FONT, size, weight, **kw)



# ======================================================================
#  Voice (British / American) - Google TTS mp3 -> Windows MCI, offline fallback: Windows SAPI
# ======================================================================
def _tts_file(text, accent):
    folder = os.path.join(tempfile.gettempdir(), "fc_voice")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, hashlib.md5(f"{accent}|{text}".encode("utf-8")).hexdigest() + ".mp3")
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path
    url = ("https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl="
           + ACCENT_LANG[accent] + "&q=" + urllib.parse.quote(text))
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=6).read()
        if len(data) < 500:
            return None
        with open(path, "wb") as f:
            f.write(data)
        return path
    except Exception:
        return None


_VOICE_GEN = [0]


def _play_mp3(path, gen):
    """Play an mp3 with Windows MCI and keep this worker thread alive until it ends
    (MCI devices belong to the thread that opened them)."""
    if sys.platform != "win32":
        return False
    try:
        mci = ctypes.windll.winmm.mciSendStringW
        mci("close fcvoice", None, 0, 0)
        if mci('open "' + path + '" type mpegvideo alias fcvoice', None, 0, 0) != 0:
            return False
        if mci("play fcvoice", None, 0, 0) != 0:
            mci("close fcvoice", None, 0, 0)
            return False
        buf = ctypes.create_unicode_buffer(64)
        for _ in range(120):  # at most ~12 s
            if _VOICE_GEN[0] != gen:  # a newer request replaced this one
                break
            mci("status fcvoice mode", buf, 63, 0)
            if buf.value in ("stopped", ""):
                break
            time.sleep(0.1)
        mci("close fcvoice", None, 0, 0)
        return True
    except Exception:
        return False


def _speak_sapi(text, accent):
    if sys.platform != "win32":
        return
    safe = text.replace("'", "''")
    ps = ("Add-Type -AssemblyName System.Speech; "
          "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
          "try { $s.SelectVoiceByHints([System.Speech.Synthesis.VoiceGender]::NotSet, "
          "[System.Speech.Synthesis.VoiceAge]::NotSet, 0, "
          "[System.Globalization.CultureInfo]::GetCultureInfo('" + ACCENT_LANG[accent] + "')) } catch {}; "
          "$s.Speak('" + safe + "')")
    try:
        subprocess.Popen(["powershell", "-NoProfile", "-Command", ps], creationflags=0x08000000)
    except Exception:
        pass


def speak(text, accent="us"):
    """Say text aloud in a background thread (never blocks the window)."""
    text = (text or "").strip()
    if not text:
        return

    _VOICE_GEN[0] += 1
    gen = _VOICE_GEN[0]

    def run():
        path = _tts_file(text, accent)
        if _VOICE_GEN[0] != gen:
            return
        if not (path and _play_mp3(path, gen)):
            _speak_sapi(text, accent)

    threading.Thread(target=run, daemon=True).start()


# ======================================================================
#  Online lookup (runs in a background thread)
# ======================================================================
def http_json(url, timeout=7):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def clean(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def uniq(seq, limit=8):
    out, seen = [], set()
    for w in seq:
        w = (w or "").strip()
        if w and w.lower() not in seen:
            seen.add(w.lower())
            out.append(w)
    return out[:limit]


def parse_dictapi(data):
    """api.dictionaryapi.dev  ->  {'phonetic','definition','example','synonyms','antonyms'}"""
    if not isinstance(data, list) or not data:
        return None
    defs, syn, ant, example, phon = [], [], [], "", ""
    for e in data:
        if not phon:
            phon = e.get("phonetic") or next(
                (p.get("text") for p in e.get("phonetics", []) if p.get("text")), "") or ""
        for m in e.get("meanings", []):
            pos = m.get("partOfSpeech", "")
            items = m.get("definitions", [])
            if items and len(defs) < 3 and items[0].get("definition"):
                d = items[0]["definition"]
                defs.append(f"({pos}) {d}" if pos else d)
            for it in items:
                if not example and it.get("example"):
                    example = it["example"]
                syn += it.get("synonyms", [])
                ant += it.get("antonyms", [])
            syn += m.get("synonyms", [])
            ant += m.get("antonyms", [])
    if not defs:
        return None
    return {"phonetic": phon, "definition": "\n".join(defs), "example": example,
            "synonyms": uniq(syn), "antonyms": uniq(ant)}


def parse_wiktionary(data):
    """en.wiktionary.org REST page/definition  ->  same shape as parse_dictapi"""
    entries = data.get("en") if isinstance(data, dict) else None
    if not entries:
        return None
    defs, example = [], ""
    for ent in entries[:3]:
        pos = (ent.get("partOfSpeech") or "").lower()
        for d in (ent.get("definitions") or [])[:2]:
            text = clean(d.get("definition", ""))
            if not text:
                continue
            if len(defs) < 3:
                defs.append(f"({pos}) {text}" if pos else text)
            if not example:
                for ex in d.get("examples") or []:
                    if clean(ex):
                        example = clean(ex)
                        break
            if not example:
                for pe in d.get("parsedExamples") or []:
                    if clean(pe.get("example", "")):
                        example = clean(pe["example"])
                        break
    if not defs:
        return None
    return {"phonetic": "", "definition": "\n".join(defs), "example": example,
            "synonyms": [], "antonyms": []}


def fetch_dict(text):
    url = "https://api.dictionaryapi.dev/api/v2/entries/en/" + urllib.parse.quote(text, safe="")
    try:
        return parse_dictapi(http_json(url))
    except urllib.error.HTTPError as e:
        if e.code in (400, 404):
            return None
        raise


def fetch_wikt(text):
    for variant in uniq([text.lower(), text], 2):
        url = ("https://en.wiktionary.org/api/rest_v1/page/definition/"
               + urllib.parse.quote(variant, safe=""))
        try:
            got = parse_wiktionary(http_json(url))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                continue
            raise
        if got:
            return got
    return None


def datamuse(rel, word):
    url = f"https://api.datamuse.com/words?rel_{rel}={urllib.parse.quote(word, safe='')}&max=10"
    return [x["word"] for x in http_json(url) if x.get("word")]


_DECK_CACHE = None


def deck_cards():
    global _DECK_CACHE
    if _DECK_CACHE is None:
        try:
            _DECK_CACHE = load_deck()
        except Exception:
            _DECK_CACHE = []
    return _DECK_CACHE


def deck_hit(kind, text):
    """Offline: find the typed text in the built-in IELTS deck (exact, then partial for phrases)."""
    q = text.strip().lower()
    cards = [c for c in deck_cards() if c["kind"] == kind]
    for c in cards:
        if c["front"].lower() == q:
            return c
    if kind != "word":
        for c in cards:  # partial matches only when they are specific enough
            f = c["front"].lower()
            if (len(q) >= 5 and f.startswith(q)) or (" " in q and q in f):
                return c
    return None


def datamuse_ml(text):
    url = f"https://api.datamuse.com/words?ml={urllib.parse.quote(text, safe='')}&max=8"
    return [x["word"] for x in http_json(url) if x.get("word")]


def fetch_example(text):
    """A short real sentence containing the phrase (Tatoeba)."""
    url = ("https://tatoeba.org/en/api_v0/search?from=eng&sort=relevance&query="
           + urllib.parse.quote('"' + text + '"'))
    data = http_json(url)
    for r in data.get("results", []):
        sent = (r.get("text") or "").strip()
        if text.lower() in sent.lower() and 30 <= len(sent) <= 130:
            return sent
    return ""


def lookup_collocation(text):
    """Collocations: IELTS deck (offline) -> Wiktionary -> 'similar meaning' (Datamuse) + example (Tatoeba)."""
    res = {"phonetic": "", "definition": "", "synonyms": [], "antonyms": [],
           "example": "", "source": "", "error": "", "matched": ""}
    hit = deck_hit("collocation", text)
    if hit:
        res.update(definition=hit["definition"], example=hit["example"], source="IELTS deck",
                   matched=hit["front"])
        return res
    net_err = srv_err = False
    src = []

    def run(fn, *a):
        nonlocal net_err, srv_err
        try:
            return fn(*a)
        except urllib.error.HTTPError:
            srv_err = True
        except Exception:
            net_err = True
        return None

    got = run(fetch_wikt, text)
    if got:
        res["definition"], res["example"] = got["definition"], got["example"]
        src.append("Wiktionary")
    if not res["definition"]:
        sim = run(datamuse_ml, text)
        if sim:
            res["definition"] = "Similar in meaning: " + ", ".join(sim[:6])
            src.append("Datamuse")
    if not res["example"]:
        ex = run(fetch_example, text)
        if ex:
            res["example"] = ex
            src.append("Tatoeba")
    res["source"] = " + ".join(src)
    if not res["definition"] and not res["example"]:
        res["error"] = "offline" if net_err else ("unavailable" if srv_err else "notfound")
    return res


def lookup(kind, text, use_deck=True):
    """Returns dict: phonetic, definition, synonyms, antonyms, example, source, error."""
    text = text.strip()
    if kind == "collocation":
        return lookup_collocation(text)
    res = {"phonetic": "", "definition": "", "synonyms": [], "antonyms": [],
           "example": "", "source": "", "error": ""}
    hit = deck_hit(kind, text) if use_deck else None  # your own deck first: instant, works offline
    if hit:
        pos = {"v": "v.", "n": "n.", "adj": "adj.", "adv": "adv.", "phr v": "phr. v."}.get(hit["pos"], "")
        res.update(definition=(f"({pos}) " if pos else "") + hit["definition"],
                   synonyms=list(hit["synonyms"]), antonyms=list(hit["antonyms"]),
                   example=hit["example"], source="IELTS deck")
        return res
    net_err = srv_err = False
    got = None
    # single words: dictionary first; idioms / phrases: Wiktionary first
    order = [("Free Dictionary", fetch_dict), ("Wiktionary", fetch_wikt)]
    if kind == "idiom":
        order.reverse()
    for name, fn in order:
        try:
            got = fn(text)
        except urllib.error.HTTPError:
            srv_err = True
        except Exception:
            net_err = True
        if got:
            res.update(got)
            res["source"] = name
            break
    if got and kind == "word" and " " not in text:
        try:
            if len(res["synonyms"]) < 4:
                res["synonyms"] = uniq(res["synonyms"] + datamuse("syn", text))
                res["source"] += " + Datamuse"
            if len(res["antonyms"]) < 2:
                res["antonyms"] = uniq(res["antonyms"] + datamuse("ant", text))
        except Exception:
            pass
    if not res["definition"]:
        res["error"] = "offline" if net_err else ("unavailable" if srv_err else "notfound")
    return res




# ======================================================================
#  Pictures: Wikipedia thumbnail -> Wikimedia Commons search, cached on disk
# ======================================================================
def image_candidates(query, word):
    """Picture URLs for a card, best first. Query prefixes: w:Title (Wikipedia), c:words (Commons), - (none)."""
    q = (query or "").strip()
    if q == "-":
        return []
    mode = "auto"
    if q.startswith("w:"):
        mode, q = "w", q[2:].strip()
    elif q.startswith("c:"):
        mode, q = "c", q[2:].strip()
    elif not q:
        q = word
    urls = []
    if mode in ("auto", "w"):
        try:
            data = http_json("https://en.wikipedia.org/api/rest_v1/page/summary/"
                             + urllib.parse.quote(q.replace(" ", "_"), safe=""))
            if data.get("type") != "disambiguation":
                src = (data.get("thumbnail") or {}).get("source")
                if src:
                    urls.append(src)
        except Exception:
            pass
    try:
        search = q.replace("_", " ")
        url = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
               "&gsrnamespace=6&gsrlimit=8&prop=imageinfo&iiprop=url%7Cmime&iiurlwidth=480&gsrsearch="
               + urllib.parse.quote(search + " filetype:bitmap"))
        pages = ((http_json(url).get("query") or {}).get("pages") or {}).values()
        for p in sorted(pages, key=lambda p: p.get("index", 0)):
            ii = (p.get("imageinfo") or [{}])[0]
            u = ii.get("thumburl") or ii.get("url")
            if u and ii.get("mime", "").startswith("image/"):
                urls.append(u)
    except Exception:
        pass
    seen, out = set(), []
    for u in urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def cache_image(url):
    """Download one picture, shrink it and keep it as a JPEG in the cache folder."""
    if Image is None:
        return None
    os.makedirs(IMG_DIR, exist_ok=True)
    path = os.path.join(IMG_DIR, hashlib.md5(url.encode("utf-8")).hexdigest() + ".jpg")
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=10).read()
    im = Image.open(io.BytesIO(data))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    im.thumbnail((640, 480))
    im.save(path, "JPEG", quality=88)
    return path


def find_image(card, offset=0):
    """(path, index) of the first picture that can be downloaded, starting at candidate `offset`."""
    cands = image_candidates(card.get("img", ""), card["front"])
    for k in range(len(cands)):
        i = (offset + k) % len(cands)
        try:
            path = cache_image(cands[i])
            if path:
                return path, i
        except Exception:
            continue
    return None, 0


# ======================================================================
#  App
# ======================================================================
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.cards = []
        self.theme = "dark"
        self.tab = "study"
        self.topic = TOPIC_ALL
        self.cards_topic = TOPIC_ALL
        self.flipped = False
        self.queue = []
        self.practice_all = False
        self.session_size = 20
        self.accent = "us"
        self.front_mode = "picture"
        self.s_total = self.s_done = self.s_ok = 0
        self.front = self.back = None
        self.pic_lbl = None
        self.star_btn = None
        self.iq, self.rq = queue.Queue(), queue.Queue()
        self._pic_seen, self._img_cache = set(), {}
        self._save_job = None
        self.imported = set()
        self.edited, self.req_id, self._deb, self._last_q = set(), 0, None, None
        self.chosen_pic = ""
        self.load()
        for c in self.cards:
            self.norm(c)
        self.import_deck()
        ctk.set_appearance_mode(self.theme)

        self.title("Picture Cards · IELTS General")
        self.geometry("560x790")
        self.minsize(540, 720)
        self.configure(fg_color=BG)

        self.build_header()
        self.body = ctk.CTkFrame(self, fg_color="transparent")
        self.body.pack(fill="both", expand=True, padx=18, pady=(8, 16))
        self.build_study()
        self.build_add()
        self.build_cards()
        self.show_tab("study")

        self.bind("<space>", lambda e: self.tab == "study" and self.flip())
        self.bind("<Left>", lambda e: self.tab == "study" and self.flipped and self.rate(False))
        self.bind("<Right>", lambda e: self.tab == "study" and self.flipped and self.rate(True))
        self.bind("<s>", lambda e: self.tab == "study" and self.queue and self.toggle_star(self.queue[0]))
        self.bind("<p>", lambda e: self.speak_card())
        self.after(120, self.poll)
        self.protocol("WM_DELETE_WINDOW", self.close)

    # ------------------------------------------------------------ header
    def build_header(self):
        hd = ctk.CTkFrame(self, fg_color="transparent")
        hd.pack(fill="x", padx=18, pady=(14, 6))
        logo = ctk.CTkFrame(hd, width=34, height=34, corner_radius=10, fg_color=ACCENT)
        logo.pack(side="left")
        logo.pack_propagate(False)
        ctk.CTkLabel(logo, text="▣", text_color=ON_ACCENT, font=F(16, "bold")).pack(expand=True)
        ctk.CTkLabel(hd, text="Picture Cards", text_color=TEXT, font=F(19, "bold")).pack(side="left", padx=10)
        ctk.CTkLabel(hd, text="IELTS General", text_color=MUTED, font=F(12)).pack(side="left")
        self.theme_btn = ctk.CTkButton(hd, text="", width=36, height=34, corner_radius=10, fg_color=CARD,
                                       hover_color=HILITE, text_color=TEXT, font=F(15),
                                       command=self.toggle_theme)
        self.theme_btn.pack(side="right")
        self.update_theme_btn()
        if Image is None:
            ctk.CTkLabel(self, text="⚠ Pictures need Pillow:  python -m pip install pillow",
                         text_color=DANGER, font=F(12)).pack(fill="x", padx=18)
        tabs = ctk.CTkFrame(self, fg_color=CARD, corner_radius=14)
        tabs.pack(fill="x", padx=18, pady=(6, 0))
        self.tab_btns = {}
        for key in ("study", "add", "cards"):
            b = ctk.CTkButton(tabs, text="", height=34, corner_radius=11, fg_color="transparent",
                              text_color=MUTED, hover_color=HILITE, font=F(13, "bold"),
                              command=lambda k=key: self.show_tab(k))
            b.pack(side="left", fill="x", expand=True, padx=3, pady=3)
            self.tab_btns[key] = b

    def refresh_tabs(self):
        today = date.today().isoformat()
        due = sum(1 for c in self.cards if c["reps"] > 0 and c["due"] <= today)
        labels = {"study": f"Study · {due}" if due else "Study", "add": "Add",
                  "cards": f"Cards · {len(self.cards)}"}
        for k, b in self.tab_btns.items():
            act = k == self.tab
            b.configure(text=labels[k], fg_color=ACCENT if act else "transparent",
                        text_color=ON_ACCENT if act else MUTED,
                        hover_color=ACCENT_HOVER if act else HILITE)

    def show_tab(self, tab):
        self.tab = tab
        for f in (self.study_f, self.add_f, self.cards_f):
            f.pack_forget()
        {"study": self.study_f, "add": self.add_f, "cards": self.cards_f}[tab].pack(fill="both", expand=True)
        self.refresh_tabs()
        self.focus()
        if tab == "study":
            self.build_queue()
            self.render_study()
        elif tab == "cards":
            self.render_cards()
        else:
            self.f_word.focus()

    def toggle_theme(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        ctk.set_appearance_mode(self.theme)
        self.update_theme_btn()
        self.style_tree()
        self.save()

    def update_theme_btn(self):
        self.theme_btn.configure(text="☀" if self.theme == "dark" else "☾")

    def topics(self):
        """Topic names in alphabetical order, with your own words last."""
        names = {c["unit"] or TOPIC_MINE for c in self.cards}
        return sorted(names - {TOPIC_MINE}) + ([TOPIC_MINE] if TOPIC_MINE in names else [])

    # ------------------------------------------------------------ study
    def build_study(self):
        f = self.study_f = ctk.CTkFrame(self.body, fg_color="transparent")
        top = ctk.CTkFrame(f, fg_color="transparent")
        top.pack(fill="x", pady=(4, 0))
        self.stats = ctk.CTkLabel(top, text="", text_color=MUTED, font=F(13))
        self.stats.pack(side="left")
        self.sessmenu = self.menu(top, [str(n) for n in SESSION_OPTIONS], self.set_session_size, 64)
        self.sessmenu.set(str(self.session_size))
        self.sessmenu.pack(side="right")
        ctk.CTkLabel(top, text="Cards / session", text_color=MUTED, font=F(12)).pack(side="right", padx=6)

        row2 = ctk.CTkFrame(f, fg_color="transparent")
        row2.pack(fill="x", pady=(8, 0))
        self.topicmenu = self.menu(row2, [TOPIC_ALL, TOPIC_STAR] + self.topics(), self.set_topic, 220)
        self.topicmenu.set(self.topic)
        self.topicmenu.pack(side="left")
        self.modemenu = self.menu(row2, ["Front: picture", "Front: word"], self.set_mode, 130)
        self.modemenu.set("Front: picture" if self.front_mode == "picture" else "Front: word")
        self.modemenu.pack(side="right")

        self.sbar = ctk.CTkProgressBar(f, height=6, corner_radius=3, fg_color=LINE, progress_color=ACCENT)
        self.sbar.set(0)
        self.sbar.pack(fill="x", pady=(10, 0))

        self.ctrl = ctk.CTkFrame(f, fg_color="transparent")
        self.ctrl.pack(side="bottom", fill="x")
        self.btn_show = ctk.CTkButton(self.ctrl, text="Show answer", height=46, corner_radius=14,
                                      fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color=ON_ACCENT,
                                      font=F(15, "bold"), command=self.flip)
        self.btn_row = ctk.CTkFrame(self.ctrl, fg_color="transparent")
        self.btn_row.grid_columnconfigure((0, 1), weight=1, uniform="r")
        ctk.CTkButton(self.btn_row, text="Again", height=46, corner_radius=14, fg_color=FIELD,
                      hover_color=DANGER_HOVER, text_color=DANGER, font=F(15, "bold"),
                      command=lambda: self.rate(False)).grid(row=0, column=0, sticky="ew", padx=(0, 5))
        ctk.CTkButton(self.btn_row, text="Got it", height=46, corner_radius=14, fg_color=GREEN,
                      hover_color=GREEN, text_color=ON_ACCENT, font=F(15, "bold"),
                      command=lambda: self.rate(True)).grid(row=0, column=1, sticky="ew", padx=(5, 0))

        self.face = ctk.CTkFrame(f, corner_radius=24, fg_color=CARD, border_width=1, border_color=LINE)
        self.face.pack(fill="both", expand=True, pady=12)

    def menu(self, parent, values, command, width):
        return ctk.CTkOptionMenu(parent, values=values, width=width, height=28, corner_radius=8,
                                 fg_color=FIELD, button_color=FIELD, button_hover_color=HILITE,
                                 text_color=TEXT, dropdown_fg_color=CARD, dropdown_text_color=TEXT,
                                 dropdown_hover_color=HILITE, font=F(12), command=command)

    def set_session_size(self, v):
        self.session_size = int(v)
        self.practice_all = False
        self.save()
        self.build_queue()
        self.render_study()

    def set_topic(self, v):
        self.topic = v
        self.practice_all = False
        self.build_queue()
        self.render_study()

    def set_mode(self, v):
        self.front_mode = "picture" if v.endswith("picture") else "word"
        self.save()
        self.build_queue()
        self.render_study()

    def pool(self, topic=None):
        t = topic or self.topic
        if t == TOPIC_ALL:
            return list(self.cards)
        if t == TOPIC_STAR:
            return [c for c in self.cards if c.get("star")]
        return [c for c in self.cards if (c["unit"] or TOPIC_MINE) == t]

    def build_queue(self):
        """A session = at most `session_size` cards: due reviews first, then new cards in deck order."""
        today = date.today().isoformat()
        pool = self.pool()
        if self.practice_all or self.topic == TOPIC_STAR:
            q = list(pool)
            random.shuffle(q)
        else:
            review = [c for c in pool if c["reps"] > 0 and c["due"] <= today]
            random.shuffle(review)
            fresh = [c for c in pool if c["reps"] == 0]
            fresh.sort(key=lambda c: bool(c["unit"]))  # your own words first
            q = review + fresh
        self.queue = q[:self.session_size]
        self.s_total, self.s_done, self.s_ok = len(self.queue), 0, 0
        self.flipped = False

    def practice(self):
        self.practice_all = True
        self.build_queue()
        self.render_study()

    def next_session(self):
        self.practice_all = False
        self.build_queue()
        self.render_study()

    def render_study(self):
        for w in self.face.winfo_children():
            w.destroy()
        self.front = self.back = self.pic_lbl = self.star_btn = None
        self.btn_show.pack_forget()
        self.btn_row.pack_forget()
        self.topicmenu.configure(values=[TOPIC_ALL, TOPIC_STAR] + self.topics())
        self.stats.configure(text=f"{len(self.queue)} left  ·  {len(self.pool())} cards")
        self.sbar.set(self.s_done / self.s_total if self.s_total else 0)
        self.face.configure(fg_color=CARD)
        self.refresh_tabs()
        if not self.pool():
            msg = ("Tap ☆ on a card (or press S) to collect it here." if self.topic == TOPIC_STAR
                   else "Add your first card in the Add tab.")
            self.empty_state("No cards here", msg, None, None)
            return
        if not self.queue:
            if self.s_done:
                self.show_summary()
            else:
                self.empty_state("All caught up", "Nothing is due right now.",
                                 None if self.practice_all else "Practise anyway", self.practice)
            return
        c = self.queue[0]
        self.build_cardtop(c)
        self.pic_frame = ctk.CTkFrame(self.face, height=200, corner_radius=16, fg_color=FIELD)
        self.pic_frame.pack(fill="x", padx=16, pady=(8, 6))
        self.pic_frame.pack_propagate(False)
        self.pic_lbl = ctk.CTkLabel(self.pic_frame, text="", text_color=MUTED, font=F(15))
        self.pic_lbl.pack(expand=True)
        self.front = ctk.CTkFrame(self.face, fg_color="transparent")
        self.back = ctk.CTkFrame(self.face, fg_color="transparent")
        self.build_front(self.front, c)
        self.build_back(self.back, c)
        self.bind_flip(self.front)
        self.bind_flip(self.pic_frame)
        self.bind_flip(self.pic_lbl)
        self.show_side()
        self.prefetch()

    def show_side(self):
        if self.front is None:
            return
        if self.flipped:
            self.front.pack_forget()
            self.back.pack(fill="both", expand=True, padx=14, pady=(0, 10))
            self.btn_show.pack_forget()
            self.btn_row.pack(fill="x")
        else:
            self.back.pack_forget()
            self.front.pack(fill="both", expand=True, padx=14, pady=(0, 10))
            self.btn_row.pack_forget()
            self.btn_show.pack(fill="x")
        self.update_picture()

    def update_picture(self):
        if self.pic_lbl is None or not self.queue:
            return
        c = self.queue[0]
        visible = self.flipped or self.front_mode == "picture"
        path = c.get("img_path")
        if visible and path and os.path.exists(path) and Image is not None:
            ci = self._img_cache.get(path)
            if ci is None:
                im = Image.open(path)
                w, h = im.size
                r = min(440 / w, 184 / h)
                ci = ctk.CTkImage(light_image=im, dark_image=im, size=(max(1, int(w * r)), max(1, int(h * r))))
                self._img_cache[path] = ci
            self.pic_lbl.configure(image=ci, text="")
        elif not visible:
            self.pic_lbl.configure(image=None, text="?", font=F(54, "bold"))
        elif c.get("img") == "-" and not path:
            self.pic_lbl.configure(image=None, text=c["front"][:1].upper(), font=F(54, "bold"))
        else:
            self.pic_lbl.configure(image=None, text="Looking for a picture…", font=F(14))

    def build_cardtop(self, c):
        top = ctk.CTkFrame(self.face, fg_color="transparent")
        top.pack(fill="x", padx=16, pady=(12, 0))
        ctk.CTkLabel(top, text=" " + (c["unit"] or TOPIC_MINE).upper() + " ", height=22, corner_radius=8,
                     fg_color=ACCENT, text_color=ON_ACCENT, font=F(10, "bold")).pack(side="left")
        self.star_btn = ctk.CTkButton(top, text="★" if c.get("star") else "☆", width=30, height=26,
                                      corner_radius=8, fg_color="transparent", hover_color=HILITE,
                                      text_color=ORANGE if c.get("star") else MUTED, font=F(18),
                                      command=lambda: self.toggle_star(c))
        self.star_btn.pack(side="right")
        self.acc_btn = ctk.CTkButton(top, text=self.accent.upper(), width=34, height=24, corner_radius=8,
                                     fg_color=FIELD, hover_color=HILITE, text_color=ACCENT,
                                     font=F(11, "bold"), command=self.toggle_accent)
        self.acc_btn.pack(side="right", padx=(0, 4))
        ctk.CTkButton(top, text="♪", width=30, height=26, corner_radius=8, fg_color=FIELD,
                      hover_color=HILITE, text_color=TEXT, font=F(15),
                      command=self.speak_card).pack(side="right", padx=(0, 4))
        ctk.CTkButton(top, text="…", width=30, height=26, corner_radius=8, fg_color=FIELD,
                      hover_color=HILITE, text_color=TEXT, font=F(14),
                      command=lambda: self.pick_picture(c)).pack(side="right", padx=(0, 4))
        ctk.CTkButton(top, text="↻", width=30, height=26, corner_radius=8, fg_color=FIELD,
                      hover_color=HILITE, text_color=TEXT, font=F(15),
                      command=lambda: self.other_picture(c)).pack(side="right", padx=(0, 4))

    def build_front(self, parent, c):
        if self.front_mode == "picture":
            mid = ctk.CTkFrame(parent, fg_color="transparent")
            mid.pack(expand=True)
            ctk.CTkLabel(mid, text="What is this?", text_color=TEXT, font=F(22, "bold")).pack()
            ctk.CTkLabel(mid, text="Tap the card to see the word", text_color=MUTED, font=F(12)).pack(pady=(4, 0))
        else:
            mid = ctk.CTkFrame(parent, fg_color="transparent")
            mid.pack(expand=True)
            ctk.CTkLabel(mid, text=c["front"], text_color=TEXT, wraplength=470, justify="center",
                         font=F(36 if len(c["front"]) <= 14 else 26, "bold")).pack()
            if c["pos"]:
                ctk.CTkLabel(mid, text=c["pos"], text_color=MUTED, font=F(14)).pack(pady=(4, 0))
            ctk.CTkLabel(mid, text="Tap the card to see the picture", text_color=MUTED,
                         font=F(12)).pack(pady=(8, 0))

    def build_back(self, parent, c):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x")
        ctk.CTkLabel(row, text=c["front"], text_color=TEXT, anchor="w", font=F(26, "bold")).pack(side="left")
        if c["pos"]:
            ctk.CTkLabel(row, text=c["pos"], text_color=MUTED, font=F(13)).pack(side="left", padx=8)
        ctk.CTkLabel(parent, text=c["definition"], text_color=TEXT, anchor="w", justify="left",
                     wraplength=470, font=F(14)).pack(fill="x", pady=(2, 0))
        if c.get("fa"):
            ctk.CTkLabel(parent, text=c["fa"], text_color=ACCENT, anchor="e", justify="right",
                         wraplength=470, font=F(16)).pack(fill="x", pady=(4, 0))
        if c.get("example"):
            ctk.CTkLabel(parent, text="“" + c["example"] + "”", text_color=MUTED, anchor="w",
                         justify="left", wraplength=470, font=F(13, slant="italic")).pack(fill="x", pady=(4, 0))

    def bind_flip(self, w):
        if isinstance(w, ctk.CTkButton):
            return
        w.bind("<Button-1>", lambda e: self.flip(), add="+")
        for ch in w.winfo_children():
            self.bind_flip(ch)

    def empty_state(self, title, sub, btn_text, cmd):
        box = ctk.CTkFrame(self.face, fg_color="transparent")
        box.pack(expand=True)
        ctk.CTkLabel(box, text=title, text_color=TEXT, font=F(22, "bold")).pack()
        ctk.CTkLabel(box, text=sub, text_color=MUTED, font=F(13), wraplength=400).pack(pady=(6, 14))
        if btn_text:
            ctk.CTkButton(box, text=btn_text, height=38, corner_radius=12, fg_color=ACCENT,
                          hover_color=ACCENT_HOVER, text_color=ON_ACCENT, font=F(14, "bold"),
                          command=cmd).pack()

    def show_summary(self):
        box = ctk.CTkFrame(self.face, fg_color="transparent")
        box.pack(expand=True)
        ctk.CTkLabel(box, text="Session complete", text_color=TEXT, font=F(24, "bold")).pack()
        pct = round(100 * self.s_ok / self.s_done) if self.s_done else 0
        ctk.CTkLabel(box, text=f"{self.s_done} cards  ·  {self.s_ok} got it  ·  {self.s_done - self.s_ok} again",
                     text_color=MUTED, font=F(14)).pack(pady=(8, 2))
        ctk.CTkLabel(box, text=f"{pct}%", text_color=GREEN if pct >= 70 else ORANGE,
                     font=F(40, "bold")).pack()
        ctk.CTkButton(box, text=f"Next {self.session_size} cards", height=40, corner_radius=12,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color=ON_ACCENT,
                      font=F(14, "bold"), command=self.next_session).pack(pady=(14, 0))

    def flip(self):
        if self.front is None or not self.queue:
            return
        self.flipped = not self.flipped
        self.show_side()

    def rate(self, ok):
        if not self.queue or not self.flipped:
            return
        c = self.queue.pop(0)
        today = date.today()
        c["reps"] += 1
        if ok:
            c["box"] = min(5, c["box"] + 1)
            c["due"] = (today + timedelta(days=INTERVALS[c["box"]])).isoformat()
            self.s_ok += 1
        else:
            c["box"] = 1
            c["due"] = today.isoformat()
        self.s_done += 1
        self.flipped = False
        self.save()
        self.render_study()

    def toggle_star(self, c):
        c["star"] = not c.get("star")
        self.save()
        if self.tab == "study" and self.star_btn is not None and self.queue and self.queue[0] is c:
            self.star_btn.configure(text="★" if c["star"] else "☆", text_color=ORANGE if c["star"] else MUTED)
        elif self.tab == "cards":
            self.update_card_row(c)

    # ---- voice
    def speak_card(self):
        if self.tab == "study" and self.queue:
            speak(self.queue[0]["front"], self.accent)

    def toggle_accent(self):
        self.accent = "uk" if self.accent == "us" else "us"
        self.acc_btn.configure(text=self.accent.upper())
        self.save()
        self.speak_card()

    # ---- pictures
    def prefetch(self):
        for c in self.queue[:3]:
            self.start_picture(c)

    def start_picture(self, c, offset=0, force=False):
        if Image is None or (c.get("img") == "-" and not force):
            return
        if not force and (c.get("img_path") and os.path.exists(c["img_path"]) or c["id"] in self._pic_seen):
            return
        self._pic_seen.add(c["id"])
        threading.Thread(target=self._pic_worker, args=(c, offset), daemon=True).start()

    def _pic_worker(self, c, offset):
        path, i = find_image(c, offset)
        self.iq.put((c["id"], path, i))

    def other_picture(self, c):
        if Image is None:
            return
        if self.pic_lbl is not None:
            self.pic_lbl.configure(image=None, text="Looking for another picture…", font=F(14))
        self.start_picture(c, offset=c.get("img_i", 0) + 1, force=True)

    def pick_picture(self, c):
        if Image is None or filedialog is None:
            return
        path = filedialog.askopenfilename(title="Choose a picture for “" + c["front"] + "”",
                                          filetypes=[("Pictures", "*.jpg *.jpeg *.png *.webp *.bmp *.gif")])
        if not path:
            return
        try:
            c["img_path"] = self.import_picture(path)
            self.save()
            self.update_picture()
        except Exception:
            messagebox.showerror("Picture", "This file could not be opened as a picture.")

    def import_picture(self, path):
        os.makedirs(IMG_DIR, exist_ok=True)
        out = os.path.join(IMG_DIR, "own_" + uuid.uuid4().hex + ".jpg")
        im = Image.open(path).convert("RGB")
        im.thumbnail((640, 480))
        im.save(out, "JPEG", quality=88)
        return out

    def apply_picture(self, cid, path, i):
        c = next((x for x in self.cards if x["id"] == cid), None)
        if not c or not path:
            return
        c["img_path"], c["img_i"] = path, i
        self.save()
        if self.tab == "study" and self.queue and self.queue[0] is c:
            self.update_picture()

    # ------------------------------------------------------------ add
    def build_add(self):
        f = self.add_f = ctk.CTkFrame(self.body, fg_color="transparent")
        card = ctk.CTkFrame(f, fg_color=CARD, corner_radius=20)
        card.pack(fill="both", expand=True, pady=(8, 0))
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=16, pady=14)
        br = ctk.CTkFrame(inner, fg_color="transparent")
        br.pack(fill="x", side="bottom", pady=(12, 0))
        ctk.CTkButton(br, text="Save card", height=40, corner_radius=12, fg_color=ACCENT,
                      hover_color=ACCENT_HOVER, text_color=ON_ACCENT, font=F(14, "bold"),
                      command=self.save_card).pack(fill="x")
        self.f_word = ctk.CTkEntry(inner, height=46, corner_radius=12, border_width=0, fg_color=FIELD,
                                   text_color=TEXT, font=F(18), placeholder_text="Type an English word…")
        self.f_word.pack(fill="x")
        self.f_word.bind("<KeyRelease>", self.on_word_key)
        self.f_word.bind("<Return>", lambda e: self.request_lookup())
        self.status = ctk.CTkLabel(inner, text="", anchor="w", text_color=MUTED, font=F(12))
        self.status.pack(fill="x", pady=(4, 0))

        def lab(t):
            ctk.CTkLabel(inner, text=t, anchor="w", text_color=MUTED, font=F(10, "bold")).pack(fill="x", pady=(8, 2))

        lab("MEANING")
        self.f_def = ctk.CTkTextbox(inner, height=80, corner_radius=12, border_width=0, fg_color=FIELD,
                                    text_color=TEXT, font=F(13), wrap="word")
        self.f_def.pack(fill="x")
        self.f_def.bind("<Key>", lambda e: self.edited.add("definition"))
        lab("EXAMPLE")
        self.f_ex = ctk.CTkEntry(inner, height=34, corner_radius=10, border_width=0, fg_color=FIELD,
                                 text_color=TEXT, font=F(13), placeholder_text="optional")
        self.f_ex.pack(fill="x")
        self.f_ex.bind("<Key>", lambda e: self.edited.add("example"))
        lab("PERSIAN (optional)")
        self.f_fa = ctk.CTkEntry(inner, height=34, corner_radius=10, border_width=0, fg_color=FIELD,
                                 text_color=TEXT, font=F(14), justify="right")
        self.f_fa.pack(fill="x")
        lab("TOPIC")
        self.f_topic = self.menu(inner, self.topics() + [TOPIC_MINE], lambda v: None, 260)
        self.f_topic.set(TOPIC_MINE)
        self.f_topic.pack(anchor="w")
        lab("PICTURE")
        pr = ctk.CTkFrame(inner, fg_color="transparent")
        pr.pack(fill="x")
        ctk.CTkButton(pr, text="Choose from computer…", width=170, height=32, corner_radius=10, fg_color=FIELD,
                      hover_color=HILITE, text_color=TEXT, font=F(12, "bold"),
                      command=self.choose_new_picture).pack(side="left")
        self.pic_name = ctk.CTkLabel(pr, text="automatic (found online)", text_color=MUTED, font=F(12))
        self.pic_name.pack(side="left", padx=10)

    def choose_new_picture(self):
        if filedialog is None:
            return
        path = filedialog.askopenfilename(filetypes=[("Pictures", "*.jpg *.jpeg *.png *.webp *.bmp *.gif")])
        if path:
            self.chosen_pic = path
            self.pic_name.configure(text=os.path.basename(path))

    def set_status(self, text, color=MUTED):
        self.status.configure(text=text, text_color=color)

    def on_word_key(self, e):
        if e.keysym in ("Return", "KP_Enter"):
            return
        if self._deb:
            self.after_cancel(self._deb)
        self._deb = self.after(800, self.request_lookup) if self.f_word.get().strip() else None

    def request_lookup(self):
        self._deb = None
        text = self.f_word.get().strip()
        if len(text) < 2 or len(text) > 60 or self._last_q == text:
            return
        self._last_q = text
        self.req_id += 1
        self.set_status("Looking it up…")
        rid = self.req_id

        def work():
            try:
                res = lookup("word", text)
            except Exception:
                res = {"error": "offline"}
            self.rq.put((rid, text, res))

        threading.Thread(target=work, daemon=True).start()

    def apply_lookup(self, rid, text, res):
        if rid != self.req_id or text != self.f_word.get().strip():
            return
        if res.get("error"):
            self.set_status("Nothing found — type the meaning yourself.", DANGER)
            return
        if "definition" not in self.edited:
            self.f_def.delete("1.0", "end")
            self.f_def.insert("1.0", res["definition"])
        if "example" not in self.edited and res.get("example"):
            self.f_ex.delete(0, "end")
            self.f_ex.insert(0, res["example"])
        self.set_status(f"✓ Filled automatically · {res['source']}", GREEN)

    def save_card(self):
        front = self.f_word.get().strip()
        definition = self.f_def.get("1.0", "end").strip()
        if not front:
            self.set_status("Type a word first.", DANGER)
            return
        if not definition:
            self.set_status("Add the meaning (it is filled in automatically when found).", DANGER)
            return
        if any(c["front"].lower() == front.lower() for c in self.cards):
            self.set_status("This word already exists.", ORANGE)
            return
        topic = self.f_topic.get()
        card = {"id": uuid.uuid4().hex, "kind": "word", "front": front, "pos": "", "definition": definition,
                "synonyms": [], "antonyms": [], "fa": self.f_fa.get().strip(),
                "example": self.f_ex.get().strip(), "note": "", "unit": "" if topic == TOPIC_MINE else topic,
                "img": "", "img_path": "", "img_i": 0}
        self.norm(card)
        if self.chosen_pic and Image is not None:
            try:
                card["img_path"] = self.import_picture(self.chosen_pic)
            except Exception:
                pass
        self.cards.append(card)
        self.save()
        self.req_id += 1
        self._last_q, self.chosen_pic = None, ""
        self.edited.clear()
        self.f_word.delete(0, "end")
        self.f_def.delete("1.0", "end")
        self.f_ex.delete(0, "end")
        self.f_fa.delete(0, "end")
        self.pic_name.configure(text="automatic (found online)")
        self.set_status(f"✓ Saved “{front}”  ·  {len(self.cards)} cards", GREEN)
        self.refresh_tabs()
        self.f_word.focus()

    # ------------------------------------------------------------ cards table
    def build_cards(self):
        f = self.cards_f = ctk.CTkFrame(self.body, fg_color="transparent")
        top = ctk.CTkFrame(f, fg_color="transparent")
        top.pack(fill="x", pady=(6, 8))
        self.search = ctk.CTkEntry(top, height=38, corner_radius=12, border_width=0, fg_color=CARD,
                                   text_color=TEXT, font=F(14), placeholder_text="Search your cards…")
        self.search.pack(side="left", fill="x", expand=True)
        self.search.bind("<KeyRelease>", lambda e: self.render_cards())
        self.cardsmenu = self.menu(top, [TOPIC_ALL, TOPIC_STAR] + self.topics(), self.set_cards_topic, 190)
        self.cardsmenu.set(TOPIC_ALL)
        self.cardsmenu.pack(side="left", padx=(8, 0))
        bar = ctk.CTkFrame(f, fg_color="transparent")
        bar.pack(side="bottom", fill="x", pady=(8, 0))
        self.n_lbl = ctk.CTkLabel(bar, text="", text_color=MUTED, font=F(12))
        self.n_lbl.pack(side="left")
        ctk.CTkButton(bar, text="Delete", width=80, height=32, corner_radius=10, fg_color=FIELD,
                      hover_color=DANGER_HOVER, text_color=DANGER, font=F(12, "bold"),
                      command=self.delete_selected).pack(side="right")
        ctk.CTkButton(bar, text="★ Star / unstar", width=120, height=32, corner_radius=10, fg_color=FIELD,
                      hover_color=HILITE, text_color=TEXT, font=F(12, "bold"),
                      command=lambda: self.selected_card() and self.toggle_star(self.selected_card())
                      ).pack(side="right", padx=6)
        box = ctk.CTkFrame(f, fg_color=CARD, corner_radius=14)
        box.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(box, columns=("star", "front", "unit", "meaning"), show="headings",
                                 selectmode="browse", style="Pc.Treeview")
        for col, text, w, anchor, stretch in (("star", "★", 38, "center", False), ("front", "Word", 150, "w", False),
                                              ("unit", "Topic", 130, "w", False), ("meaning", "Meaning", 220, "w", True)):
            self.tree.heading(col, text=text, anchor="center" if col == "star" else "w")
            self.tree.column(col, width=w, minwidth=w if not stretch else 120, anchor=anchor, stretch=stretch)
        sb = ctk.CTkScrollbar(box, command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y", padx=(0, 4), pady=8)
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=8)
        self.tree.bind("<Button-1>", self.on_tree_click)
        self.tree.bind("<Double-1>", self.on_tree_double)
        self.tree.bind("<Delete>", lambda e: self.delete_selected())
        self.cmap, self.iid_of = {}, {}
        self.style_tree()

    def rc(self, color):
        return color[1] if self.theme == "dark" else color[0]

    def style_tree(self):
        if ttk is None:
            return
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("Pc.Treeview", background=self.rc(CARD), fieldbackground=self.rc(CARD),
                     foreground=self.rc(TEXT), rowheight=30, borderwidth=0, font=(FONT, 10))
        st.map("Pc.Treeview", background=[("selected", self.rc(ACCENT))],
               foreground=[("selected", self.rc(ON_ACCENT))])
        st.configure("Pc.Treeview.Heading", background=self.rc(CARD), foreground=self.rc(MUTED),
                     borderwidth=0, relief="flat", font=(FONT, 9, "bold"))
        st.map("Pc.Treeview.Heading", background=[("active", self.rc(CARD))])
        st.layout("Pc.Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        if hasattr(self, "tree"):
            self.tree.tag_configure("starred", foreground=self.rc(ORANGE))

    def set_cards_topic(self, v):
        self.cards_topic = v
        self.render_cards()

    @staticmethod
    def row_values(c):
        m = c["definition"]
        return ("★" if c.get("star") else "☆", c["front"], c["unit"] or TOPIC_MINE,
                m[:110] + ("…" if len(m) > 110 else ""))

    def render_cards(self):
        q = self.search.get().strip().lower()
        self.cardsmenu.configure(values=[TOPIC_ALL, TOPIC_STAR] + self.topics())
        items = [c for c in self.pool(self.cards_topic)
                 if not q or q in (c["front"] + " " + c["definition"] + " " + c["fa"]).lower()]
        self.tree.delete(*self.tree.get_children())
        self.cmap, self.iid_of = {}, {}
        for n, c in enumerate(items):
            iid = f"c{n}"
            self.cmap[iid], self.iid_of[id(c)] = c, iid
            self.tree.insert("", "end", iid=iid, values=self.row_values(c),
                             tags=("starred",) if c.get("star") else ())
        self.n_lbl.configure(text=f"{len(items)} cards")

    def update_card_row(self, c):
        iid = self.iid_of.get(id(c))
        if not iid:
            return
        if self.cards_topic == TOPIC_STAR and not c.get("star"):
            self.tree.delete(iid)
            self.cmap.pop(iid, None)
            self.n_lbl.configure(text=f"{len(self.cmap)} cards")
            return
        self.tree.item(iid, values=self.row_values(c), tags=("starred",) if c.get("star") else ())

    def selected_card(self):
        sel = self.tree.selection()
        return self.cmap.get(sel[0]) if sel else None

    def on_tree_click(self, e):
        if self.tree.identify_region(e.x, e.y) == "cell" and self.tree.identify_column(e.x) == "#1":
            iid = self.tree.identify_row(e.y)
            if iid in self.cmap:
                self.toggle_star(self.cmap[iid])
                return "break"

    def on_tree_double(self, e):
        c = self.cmap.get(self.tree.identify_row(e.y))
        if c and self.tree.identify_column(e.x) != "#1":
            lines = [c["definition"]] + ([c["example"]] if c["example"] else []) + ([c["fa"]] if c["fa"] else [])
            messagebox.showinfo(c["front"], "\n\n".join(lines))

    def delete_selected(self):
        c = self.selected_card()
        if c and messagebox.askyesno("Delete card", f"Delete “{c['front']}”?"):
            self.cards.remove(c)
            self.save()
            self.refresh_tabs()
            self.render_cards()

    # ------------------------------------------------------------ storage
    @staticmethod
    def norm(c):
        today = date.today().isoformat()
        for k, v in (("pos", ""), ("fa", ""), ("example", ""), ("unit", ""), ("img", ""), ("img_path", ""),
                     ("img_i", 0), ("box", 1), ("reps", 0), ("created", today), ("due", today),
                     ("star", False), ("definition", "")):
            c.setdefault(k, v)

    def import_deck(self):
        deck = load_deck()
        by_id = {d["id"]: d for d in deck}
        changed = False
        for c in self.cards:  # keep progress, but follow the deck's current topic names
            d = by_id.get(c.get("id"))
            if d and (c["unit"] != d["unit"] or (c["img"] != d["img"] and not c["img_path"])):
                c["unit"], c["img"] = d["unit"], d["img"]
                changed = True
        have = {c["front"].lower() for c in self.cards}
        today, added = date.today().isoformat(), 0
        for d in deck:
            if d["id"] in self.imported:
                continue
            self.imported.add(d["id"])
            if d["front"].lower() in have:
                continue
            self.cards.append(dict(d, img_path="", img_i=0, box=1, reps=0, due=today, created=today, star=False))
            have.add(d["front"].lower())
            added += 1
        if added or changed:
            self.save()

    def load(self):
        try:
            with open(DATA, encoding="utf-8") as f:
                d = json.load(f)
            self.cards = d.get("cards", [])
            self.theme = d.get("theme", "dark")
            self.session_size = int(d.get("session_size", 20))
            self.accent = d.get("accent") if d.get("accent") in ACCENT_LANG else "us"
            self.front_mode = d.get("front_mode", "picture")
            self.imported = set(d.get("imported", []))
        except Exception:
            pass

    def save(self):
        """Debounced: many quick changes become one write."""
        if self._save_job is None:
            try:
                self._save_job = self.after(1200, self._flush)
            except Exception:
                self._flush()

    def _flush(self):
        self._save_job = None
        try:
            with open(DATA, "w", encoding="utf-8") as f:
                json.dump({"theme": self.theme, "session_size": self.session_size, "accent": self.accent,
                           "front_mode": self.front_mode, "imported": sorted(self.imported),
                           "cards": self.cards}, f, ensure_ascii=False, separators=(",", ":"))
        except Exception:
            pass

    def poll(self):
        try:
            while True:
                self.apply_picture(*self.iq.get_nowait())
        except queue.Empty:
            pass
        try:
            while True:
                self.apply_lookup(*self.rq.get_nowait())
        except queue.Empty:
            pass
        self.after(120, self.poll)

    def close(self):
        self._flush()
        self.destroy()


if __name__ == "__main__":
    App().mainloop()
