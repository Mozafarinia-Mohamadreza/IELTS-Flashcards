import ctypes
import hashlib
import html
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
    from tkinter import messagebox, ttk
except ImportError:  # only when tkinter is missing (tests)
    messagebox = ttk = None

LAZY_UNITS = ("Essential IELTS", "504 Words")  # cards whose extras are fetched when first studied
ACCENT_LANG = {"us": "en-US", "uk": "en-GB"}
SESSION_OPTIONS = [5, 10, 20, 30, 50]

DECK_ERROR = ""
try:  # the IELTS 7-8 deck lives next to this file
    from ielts_deck import load_deck
except Exception as _e:  # pragma: no cover
    DECK_ERROR = f"{type(_e).__name__}: {_e}"

    def load_deck():
        return []

DATA = os.path.join(os.path.expanduser("~"), "flashcards_en.json")
FONT = "Segoe UI"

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
#  App
# ======================================================================
SEED = [
    {"kind": "word", "front": "ephemeral", "phonetic": "/ɪˈfɛm(ə)rəl/",
     "definition": "(adjective) Lasting for a very short time.",
     "synonyms": ["fleeting", "transient", "short-lived"],
     "antonyms": ["permanent", "lasting", "enduring"],
     "example": "Fame can be ephemeral."},
    {"kind": "idiom", "front": "break the ice", "phonetic": "",
     "definition": "To say or do something that relieves tension and gets a conversation started.",
     "synonyms": [], "antonyms": [],
     "example": "He told a joke to break the ice at the meeting."},
    {"kind": "word", "front": "resilient", "phonetic": "",
     "definition": "(adjective) Able to recover quickly from difficulties.",
     "synonyms": ["tough", "adaptable", "hardy"], "antonyms": ["fragile", "vulnerable"],
     "example": "Children are often more resilient than adults expect."},
]


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.cards = []
        self.theme = "dark"
        self.tab = "study"
        self.filter = "word"
        self.flipped = False
        self.queue = []
        self.practice_all = False
        self.kind = "word"
        self.req_id = 0
        self.rq = queue.Queue()
        self.edited = set()
        self.cur_phonetic = ""
        self._deb = None
        self._last_q = None
        self.session_size = 20
        self.accent = "us"
        self.s_total = self.s_done = self.s_ok = 0
        self.front = self.back = None
        self.fq = queue.Queue()
        self._fetch_seen = set()
        self._save_job = None
        self.cards_filter = "word"
        self.imported = set()
        self.load()
        for c in self.cards:
            self.norm(c)
        self.import_deck()
        ctk.set_appearance_mode(self.theme)

        self.title("Flashcards")
        self.geometry("560x820")   # wide and tall enough: filters and a whole card fit without scrolling
        self.minsize(540, 740)
        self.configure(fg_color=BG)

        self.build_header()
        self.body = ctk.CTkFrame(self, fg_color="transparent")
        self.body.pack(fill="both", expand=True, padx=18, pady=(8, 16))
        self.build_study()
        self.build_add()
        self.build_cards()
        self.show_tab("study")

        self.bind("<space>", lambda e: self.on_space())
        self.bind("<s>", lambda e: self.on_star_key())
        self.bind("<p>", lambda e: self.speak_card())
        self.bind("<Left>", lambda e: self.on_arrow(False))
        self.bind("<Right>", lambda e: self.on_arrow(True))
        self.after(120, self.poll)
        self.protocol("WM_DELETE_WINDOW", self.close)

    # ------------------------------------------------------------ header
    def build_header(self):
        hd = ctk.CTkFrame(self, fg_color="transparent")
        hd.pack(fill="x", padx=18, pady=(16, 6))
        logo = ctk.CTkFrame(hd, width=34, height=34, corner_radius=10, fg_color=ACCENT)
        logo.pack(side="left")
        logo.pack_propagate(False)
        ctk.CTkLabel(logo, text="✦", text_color=ON_ACCENT, font=F(16, "bold")).pack(expand=True)
        ctk.CTkLabel(hd, text="Flashcards", text_color=TEXT, font=F(20, "bold")).pack(side="left", padx=10)
        self.theme_btn = ctk.CTkButton(hd, text="", width=36, height=34, corner_radius=10,
                                       fg_color=CARD, hover_color=HILITE, text_color=TEXT,
                                       font=F(15), command=self.toggle_theme)
        self.theme_btn.pack(side="right")
        self.update_theme_btn()

        tabs = ctk.CTkFrame(self, fg_color=CARD, corner_radius=14)
        tabs.pack(fill="x", padx=18, pady=(6, 0))
        if DECK_ERROR:
            ctk.CTkLabel(self, text="⚠ IELTS deck not loaded (" + DECK_ERROR + "). Keep ielts_deck.py "
                         "in the same folder as flashcards.py.", text_color=DANGER, wraplength=420,
                         justify="left", font=F(12)).pack(fill="x", padx=18, pady=(6, 0))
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
        {"study": self.study_f, "add": self.add_f, "cards": self.cards_f}[tab].pack(
            fill="both", expand=True)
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

    # ------------------------------------------------------------ study
    def build_study(self):
        f = self.study_f = ctk.CTkFrame(self.body, fg_color="transparent")
        top = ctk.CTkFrame(f, fg_color="transparent")
        top.pack(fill="x", pady=(4, 0))
        self.stats = ctk.CTkLabel(top, text="", text_color=MUTED, font=F(13))
        self.stats.pack(side="left")
        self.sessmenu = ctk.CTkOptionMenu(
            top, values=[str(n) for n in SESSION_OPTIONS], width=64, height=26, corner_radius=8,
            fg_color=FIELD, button_color=FIELD, button_hover_color=HILITE, text_color=TEXT,
            dropdown_fg_color=CARD, dropdown_text_color=TEXT, dropdown_hover_color=HILITE,
            font=F(12), command=self.set_session_size)
        self.sessmenu.set(str(self.session_size))
        self.sessmenu.pack(side="right")
        ctk.CTkLabel(top, text="Cards / session", text_color=MUTED, font=F(12)).pack(side="right", padx=6)

        row2 = ctk.CTkFrame(f, fg_color="transparent")
        row2.pack(fill="x", pady=(8, 0))
        self.chips = {}
        for i, key in enumerate(CHIP_ORDER):
            row2.grid_columnconfigure(i, weight=1, uniform="chip")
            b = ctk.CTkButton(row2, text=CHIP_LABEL[key], height=28, corner_radius=8, font=F(11),
                              command=lambda k=key: self.set_filter(k))
            b.grid(row=0, column=i, sticky="ew", padx=2)
            self.chips[key] = b

        self.sbar = ctk.CTkProgressBar(f, height=6, corner_radius=3, fg_color=LINE,
                                       progress_color=ACCENT)
        self.sbar.set(0)
        self.sbar.pack(fill="x", pady=(10, 0))

        # controls are packed first (bottom) so the card can never push them out of view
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

        self.face = ctk.CTkFrame(f, corner_radius=24, fg_color=CARD, border_width=1,
                                 border_color=LINE)
        self.face.pack(fill="both", expand=True, pady=12)

    def set_session_size(self, v):
        self.session_size = int(v)
        self.practice_all = False
        self.save()
        self.build_queue()
        self.render_study()

    def count_kind(self, k):
        if k == "star":
            return sum(1 for c in self.cards if c.get("star"))
        return sum(1 for c in self.cards if c["kind"] == k)

    def toggle_star(self, c):
        c["star"] = not c.get("star")
        self.save()
        if self.tab == "study":
            if getattr(self, "star_btn", None) is not None and self.queue and self.queue[0] is c:
                self.star_btn.configure(text="★" if c["star"] else "☆",
                                        text_color=ORANGE if c["star"] else MUTED)
            self.update_chips()
        elif self.tab == "cards":
            self.update_card_row(c)
        self.refresh_tabs()

    def pool(self):
        if self.filter == "star":
            return [c for c in self.cards if c.get("star")]
        return [c for c in self.cards if c["kind"] == self.filter]

    def set_filter(self, k):
        self.filter = k
        self.practice_all = False
        self.build_queue()
        self.render_study()

    def build_queue(self):
        """A session = at most `session_size` cards: due reviews first, then new cards in book order."""
        today = date.today().isoformat()
        pool = self.pool()
        n = self.session_size
        if self.practice_all or self.filter == "star":
            q = list(pool)
            random.shuffle(q)
        else:
            review = [c for c in pool if c["reps"] > 0 and c["due"] <= today]
            random.shuffle(review)
            fresh = [c for c in pool if c["reps"] == 0]
            fresh.sort(key=lambda c: bool(c["unit"]))  # your own new cards first, then the deck
            q = review + fresh
        self.queue = q[:n]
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

    def pill(self, parent, kind):
        return ctk.CTkLabel(parent, text=KIND_TAG.get(kind, " WORD "), height=22,
                            corner_radius=8, fg_color=KIND_COLOR.get(kind, WORD_C),
                            text_color="#ffffff", font=F(11, "bold"))

    def update_chips(self):
        for k, b in self.chips.items():
            act = k == self.filter
            b.configure(text=f"{CHIP_LABEL[k]} {self.count_kind(k)}", fg_color=ACCENT if act else FIELD,
                        hover_color=ACCENT_HOVER if act else HILITE,
                        text_color=ON_ACCENT if act else MUTED)

    # ---- the card: both sides are built once, flipping only swaps them (instant)
    def render_study(self):
        self.update_chips()
        for w in self.face.winfo_children():
            w.destroy()
        self.front = self.back = None
        self.star_btn = None
        self.btn_show.pack_forget()
        self.btn_row.pack_forget()
        pool = self.pool()
        left = len(self.queue)
        self.stats.configure(text=f"{left} left  ·  {len(pool)} cards")
        self.sbar.set(self.s_done / self.s_total if self.s_total else 0)
        self.face.configure(fg_color=CARD)
        self.refresh_tabs()

        if not pool and self.filter == "star":
            self.empty_state("No starred cards", "Tap ☆ at the top-right of any card (or press S) to "
                             "collect it here and see it again later.", None, None)
            return
        if not pool:
            self.empty_state("No cards yet", "Add your first card in the Add tab.",
                             "Add a card", lambda: self.show_tab("add"))
            return
        if not self.queue:
            if self.s_done:
                self.show_summary()
            else:
                self.empty_state("All caught up", "Nothing is due right now. Come back later, or practise "
                                 "anyway.", None if self.practice_all else "Practise anyway",
                                 self.practice)
            return

        c = self.queue[0]
        self.build_cardtop(c)
        self.front = ctk.CTkFrame(self.face, fg_color="transparent")
        self.back = ctk.CTkFrame(self.face, fg_color="transparent")
        self.build_front(self.front, c)
        self.build_back(self.back, c)
        self.bind_flip(self.front)
        self.show_side()
        self.prefetch()

    def show_side(self):
        if self.front is None:
            return
        if self.flipped:
            self.front.pack_forget()
            self.back.pack(fill="both", expand=True, padx=10, pady=(0, 10))
            self.face.configure(fg_color=HILITE)
            self.btn_show.pack_forget()
            self.btn_row.pack(fill="x")
        else:
            self.back.pack_forget()
            self.front.pack(fill="both", expand=True)
            self.face.configure(fg_color=CARD)
            self.btn_row.pack_forget()
            self.btn_show.pack(fill="x")

    def build_cardtop(self, c):
        top = ctk.CTkFrame(self.face, fg_color="transparent")
        top.pack(fill="x", padx=16, pady=(12, 0))
        self.pill(top, c["kind"]).pack(side="left")
        if c["unit"]:
            ctk.CTkLabel(top, text=c["unit"], text_color=MUTED, font=F(11)).pack(side="left", padx=8)
        self.star_btn = ctk.CTkButton(top, text="★" if c.get("star") else "☆", width=30, height=26,
                                      corner_radius=8, fg_color="transparent", hover_color=HILITE,
                                      text_color=ORANGE if c.get("star") else MUTED, font=F(18),
                                      command=lambda: self.toggle_star(c))
        self.star_btn.pack(side="right")
        self.acc_btn = ctk.CTkButton(top, text=self.accent.upper(), width=34, height=24,
                                     corner_radius=8, fg_color=FIELD, hover_color=HILITE,
                                     text_color=ACCENT, font=F(11, "bold"),
                                     command=self.toggle_accent)
        self.acc_btn.pack(side="right", padx=(0, 4))
        ctk.CTkButton(top, text="♪", width=30, height=26, corner_radius=8, fg_color=FIELD,
                      hover_color=HILITE, text_color=TEXT, font=F(15),
                      command=self.speak_card).pack(side="right", padx=(0, 4))
        box = c.get("box", 1)
        ctk.CTkLabel(top, text="●" * box + "○" * (5 - box), text_color=ACCENT,
                     font=F(10)).pack(side="right", padx=(0, 8))

    def build_front(self, parent, c):
        ctk.CTkLabel(parent, text="Tap the card to flip", text_color=MUTED,
                     font=F(12)).pack(side="bottom", pady=(0, 14))
        mid = ctk.CTkFrame(parent, fg_color="transparent")
        mid.pack(expand=True)
        size = 38 if len(c["front"]) <= 14 else (30 if len(c["front"]) <= 26 else 22)
        ctk.CTkLabel(mid, text=c["front"], text_color=TEXT, wraplength=470, justify="center",
                     font=F(size, "bold")).pack()
        sub = "  ".join(x for x in (POS_FULL.get(c["pos"], c["pos"]), c.get("phonetic", "")) if x)
        if sub:
            ctk.CTkLabel(mid, text=sub, text_color=MUTED, font=F(15)).pack(pady=(6, 0))

    def build_back(self, parent, c):
        """Everything is laid out in the open (no scrolling); long cards just use a smaller font."""
        defn = c["definition"]
        if c["pos"] in POS_SHORT:
            defn = f"({POS_SHORT[c['pos']]}) {defn}"
        syn, ant = ", ".join(c["synonyms"]), ", ".join(c["antonyms"])
        ex = f"“{c['example']}”" if c.get("example") else ""
        total = len(defn) + len(syn) + len(ant) + len(ex) + len(c.get("note", "")) + len(c.get("fa", ""))
        fs = 15 if total < 260 else 14 if total < 380 else 13 if total < 520 else 12
        ctk.CTkLabel(parent, text=c["front"], text_color=TEXT, anchor="w", justify="left",
                     wraplength=470, font=F(20, "bold")).pack(fill="x", padx=12, pady=(0, 0))

        def section(title, text, color, italic=False):
            ctk.CTkLabel(parent, text=title, text_color=MUTED, anchor="w",
                         font=F(10, "bold")).pack(fill="x", padx=12, pady=(7, 0))
            ctk.CTkLabel(parent, text=text, text_color=color, anchor="w", justify="left",
                         wraplength=470, font=F(fs, slant="italic" if italic else "roman")
                         ).pack(fill="x", padx=12)

        section("DEFINITION" if c["kind"] == "word" else "MEANING", defn, TEXT)
        if syn:
            section("SYNONYMS", syn, ACCENT)
        if ant:
            section("ANTONYMS", ant, ORANGE)
        if ex:
            section("EXAMPLE", ex, MUTED, italic=True)
        elif c["kind"] == "word" and c["unit"].startswith(LAZY_UNITS) and not c.get("fetched"):
            section("EXAMPLE", "Looking up an example…", MUTED, italic=True)
        if c.get("fa"):
            ctk.CTkLabel(parent, text="PERSIAN", text_color=MUTED, anchor="w",
                         font=F(10, "bold")).pack(fill="x", padx=12, pady=(7, 0))
            ctk.CTkLabel(parent, text=c["fa"], text_color=TEXT, anchor="e", justify="right",
                         wraplength=470, font=F(fs + 1)).pack(fill="x", padx=12)
        if c.get("note"):
            section("NOTE", c["note"], MUTED)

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
        again = self.s_done - self.s_ok
        pct = round(100 * self.s_ok / self.s_done) if self.s_done else 0
        ctk.CTkLabel(box, text=f"{self.s_done} cards  ·  {self.s_ok} got it  ·  {again} again",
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
        c["reps"] = c.get("reps", 0) + 1
        if ok:
            c["box"] = min(5, c.get("box", 1) + 1)
            c["due"] = (today + timedelta(days=INTERVALS[c["box"]])).isoformat()
            self.s_ok += 1
        else:
            c["box"] = 1
            c["due"] = today.isoformat()  # it comes back first in your next session
        self.s_done += 1
        self.flipped = False
        self.save()
        self.render_study()

    def on_star_key(self):
        if self.tab == "study" and self.queue:
            self.toggle_star(self.queue[0])

    def on_space(self):
        if self.tab == "study":
            self.flip()

    def on_arrow(self, ok):
        if self.tab == "study" and self.flipped:
            self.rate(ok)

    # ---- voice
    def speak_card(self):
        if self.tab == "study" and self.queue:
            speak(self.queue[0]["front"], self.accent)

    def toggle_accent(self):
        self.accent = "uk" if self.accent == "us" else "us"
        self.acc_btn.configure(text=self.accent.upper())
        self.save()
        self.speak_card()

    # ---- lazy extras for cards imported from the two books (synonyms, antonyms, example, phonetic)
    def prefetch(self):
        for c in self.queue[:3]:
            if (c["kind"] == "word" and c["unit"].startswith(LAZY_UNITS) and not c["example"]
                    and not c.get("fetched") and c["id"] not in self._fetch_seen):
                self._fetch_seen.add(c["id"])
                threading.Thread(target=self._fetch_worker, args=(c["id"], c["front"]),
                                 daemon=True).start()

    def _fetch_worker(self, cid, word):
        try:
            res = lookup("word", word, use_deck=False)
        except Exception:
            res = {"error": "offline"}
        self.fq.put((cid, res))

    def apply_fetch(self, cid, res):
        if res.get("error"):
            return
        c = next((x for x in self.cards if x["id"] == cid), None)
        if not c:
            return
        if res.get("example") and not c["example"]:
            c["example"] = res["example"]
        if res.get("synonyms") and not c["synonyms"]:
            c["synonyms"] = res["synonyms"]
        if res.get("antonyms") and not c["antonyms"]:
            c["antonyms"] = res["antonyms"]
        if res.get("phonetic") and not c.get("phonetic"):
            c["phonetic"] = res["phonetic"]
        c["fetched"] = True
        self.save()
        if self.tab == "study" and self.queue and self.queue[0] is c and self.back is not None:
            for w in self.back.winfo_children():
                w.destroy()
            self.build_back(self.back, c)

    # ------------------------------------------------------------ add
    def build_add(self):
        f = self.add_f = ctk.CTkFrame(self.body, fg_color="transparent")
        card = ctk.CTkFrame(f, fg_color=CARD, corner_radius=20)
        card.pack(fill="both", expand=True, pady=(8, 0))
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=16, pady=14)

        br = ctk.CTkFrame(inner, fg_color="transparent")
        br.pack(fill="x", side="bottom", pady=(12, 0))
        ctk.CTkButton(br, text="Auto-fill", width=100, height=40, corner_radius=12, fg_color=FIELD,
                      hover_color=HILITE, text_color=TEXT, font=F(13, "bold"),
                      command=lambda: self.request_lookup(force=True)).pack(side="left")
        ctk.CTkButton(br, text="Save card", height=40, corner_radius=12, fg_color=ACCENT,
                      hover_color=ACCENT_HOVER, text_color=ON_ACCENT, font=F(14, "bold"),
                      command=self.save_card).pack(side="left", fill="x", expand=True, padx=(8, 0))
        kr = ctk.CTkFrame(inner, fg_color="transparent")
        kr.pack(fill="x")
        self.k_btns = {}
        for key, label in KINDS:
            b = ctk.CTkButton(kr, text=label, height=32, corner_radius=10, font=F(13, "bold"),
                              command=lambda k=key: self.set_kind(k))
            b.pack(side="left", fill="x", expand=True, padx=(0, 6) if key != "collocation" else 0)
            self.k_btns[key] = b

        self.f_word = ctk.CTkEntry(inner, height=46, corner_radius=12, border_width=0,
                                   fg_color=FIELD, text_color=TEXT, font=F(18),
                                   placeholder_text="Type a word…")
        self.f_word.pack(fill="x", pady=(12, 0))
        self.f_word.bind("<KeyRelease>", self.on_word_key)
        self.f_word.bind("<Return>", self.on_word_enter)
        self.status = ctk.CTkLabel(inner, text="", anchor="w", text_color=MUTED, font=F(12))
        self.status.pack(fill="x", pady=(4, 0))

        def lab(parent, text):
            return ctk.CTkLabel(parent, text=text, anchor="w", text_color=MUTED,
                                font=F(10, "bold"))

        def entry(parent, key, ph):
            e = ctk.CTkEntry(parent, height=34, corner_radius=10, border_width=0, fg_color=FIELD,
                             text_color=TEXT, font=F(13), placeholder_text=ph)
            e.bind("<Key>", lambda ev, k=key: self.edited.add(k))
            return e

        self.def_lbl = lab(inner, "DEFINITION")
        self.def_lbl.pack(fill="x", pady=(8, 2))
        self.f_def = ctk.CTkTextbox(inner, height=88, corner_radius=12, border_width=0,
                                    fg_color=FIELD, text_color=TEXT, font=F(13), wrap="word")
        self.f_def.pack(fill="x")
        self.f_def.bind("<Key>", lambda ev: self.edited.add("definition"))

        self.sa_box = ctk.CTkFrame(inner, fg_color="transparent")
        self.sa_box.pack(fill="x")
        lab(self.sa_box, "SYNONYMS").pack(fill="x", pady=(8, 2))
        self.f_syn = entry(self.sa_box, "synonyms", "comma separated")
        self.f_syn.pack(fill="x")
        lab(self.sa_box, "ANTONYMS").pack(fill="x", pady=(8, 2))
        self.f_ant = entry(self.sa_box, "antonyms", "comma separated")
        self.f_ant.pack(fill="x")

        self.ex_box = ctk.CTkFrame(inner, fg_color="transparent")
        self.ex_box.pack(fill="x")
        lab(self.ex_box, "EXAMPLE").pack(fill="x", pady=(8, 2))
        self.f_ex = entry(self.ex_box, "example", "optional")
        self.f_ex.pack(fill="x")

        self.set_kind("word")

    def set_kind(self, kind):
        self.kind = kind
        for k, b in self.k_btns.items():
            act = k == kind
            b.configure(fg_color=ACCENT if act else FIELD, hover_color=ACCENT_HOVER if act else HILITE,
                        text_color=ON_ACCENT if act else MUTED)
        if kind == "word":
            self.sa_box.pack(fill="x", before=self.ex_box)
        else:
            self.sa_box.pack_forget()
        self.def_lbl.configure(text="DEFINITION" if kind == "word" else "MEANING")
        self.f_word.configure(placeholder_text={"word": "Type a word…", "idiom": "Type an idiom…",
                                                "collocation": "Type a collocation…"}[kind])
        self.clear_auto()
        self._last_q = None
        if self.f_word.get().strip():
            self.request_lookup()
        else:
            self.set_status("")

    def set_status(self, text, color=MUTED):
        self.status.configure(text=text, text_color=color)

    # --- auto lookup
    def on_word_key(self, e):
        if e.keysym in ("Return", "KP_Enter"):
            return
        if self._deb:
            self.after_cancel(self._deb)
            self._deb = None
        if not self.f_word.get().strip():
            self.req_id += 1
            self._last_q = None
            self.cur_phonetic = ""
            self.clear_auto()
            self.set_status("")
            return
        self._deb = self.after(800, self.request_lookup)

    def on_word_enter(self, e):
        if self._deb:
            self.after_cancel(self._deb)
            self._deb = None
        self.request_lookup()

    def request_lookup(self, force=False):
        self._deb = None
        text = self.f_word.get().strip()
        if len(text) < 2 or len(text) > 80:
            return
        if force:
            self.edited.clear()
        if not force and self._last_q == (self.kind, text):
            return
        self._last_q = (self.kind, text)
        self.req_id += 1
        self.set_status("Looking it up…", MUTED)
        threading.Thread(target=self._worker, args=(self.req_id, self.kind, text),
                         daemon=True).start()

    def _worker(self, rid, kind, text):
        try:
            res = lookup(kind, text)
        except Exception:
            res = {"error": "offline"}
        self.rq.put((rid, kind, text, res))

    def poll(self):
        try:
            while True:
                rid, kind, text, res = self.rq.get_nowait()
                if rid == self.req_id:
                    self.apply_lookup(kind, text, res)
        except queue.Empty:
            pass
        try:
            while True:
                cid, res = self.fq.get_nowait()
                self.apply_fetch(cid, res)
        except queue.Empty:
            pass
        self.after(120, self.poll)

    def apply_lookup(self, kind, text, res):
        if kind != self.kind or text != self.f_word.get().strip():
            return
        err = res.get("error")
        if err == "offline":
            self.set_status("No internet connection — fill it in yourself.", ORANGE)
            return
        if err == "unavailable":
            self.set_status("Dictionary service is busy — try again, or fill it in.", ORANGE)
            return
        if err:
            hint = " Try the Idiom type." if kind == "word" and " " in text else ""
            self.set_status("Nothing found — fill it in yourself." + hint, DANGER)
            return
        self.cur_phonetic = res.get("phonetic", "")
        self.set_field("definition", res["definition"])
        self.set_field("synonyms", ", ".join(res["synonyms"]))
        self.set_field("antonyms", ", ".join(res["antonyms"]))
        self.set_field("example", res["example"])
        src = res["source"] + (f" · matched “{res['matched']}”" if res.get("matched") else "")
        if not res["definition"]:
            self.set_status(f"Found an example only ({src}) — type the meaning yourself.", ORANGE)
        elif res["source"] == "Datamuse":
            self.set_status("Rough meaning only (Datamuse) — please check and edit it.", ORANGE)
        else:
            self.set_status(f"✓ Filled automatically · {src}", GREEN)

    def set_field(self, key, value):
        if key in self.edited:
            return
        if key == "definition":
            self.f_def.delete("1.0", "end")
            if value:
                self.f_def.insert("1.0", value)
            return
        w = {"synonyms": self.f_syn, "antonyms": self.f_ant, "example": self.f_ex}[key]
        w.delete(0, "end")
        if value:
            w.insert(0, value)

    def clear_auto(self):
        for k in ("definition", "synonyms", "antonyms", "example"):
            self.set_field(k, "")

    def save_card(self):
        front = self.f_word.get().strip()
        definition = self.f_def.get("1.0", "end").strip()
        if not front:
            self.set_status("Type a word first.", DANGER)
            return
        if not definition:
            self.set_status("Add a definition (or press Auto-fill).", DANGER)
            return
        if any(c["front"].lower() == front.lower() and c["kind"] == self.kind for c in self.cards):
            self.set_status("This card already exists.", ORANGE)
            return

        def split(s):
            return [x.strip() for x in re.split(r"[,;]", s) if x.strip()]

        word = self.kind == "word"
        today = date.today().isoformat()
        self.cards.append({
            "id": uuid.uuid4().hex, "kind": self.kind, "front": front, "pos": "",
            "phonetic": self.cur_phonetic if word else "",
            "definition": definition,
            "synonyms": split(self.f_syn.get()) if word else [],
            "antonyms": split(self.f_ant.get()) if word else [],
            "fa": "", "note": "", "unit": "",
            "example": self.f_ex.get().strip(),
            "box": 1, "reps": 0, "due": today, "created": today, "first_seen": today,
            "star": False,
        })
        self.save()
        self.req_id += 1
        self._last_q = None
        self.edited.clear()
        self.cur_phonetic = ""
        self.f_word.delete(0, "end")
        self.clear_auto()
        self.set_status(f"✓ Saved “{front}”  ·  {len(self.cards)} cards", GREEN)
        self.refresh_tabs()
        self.f_word.focus()

    # ------------------------------------------------------------ cards list
    def build_cards(self):
        f = self.cards_f = ctk.CTkFrame(self.body, fg_color="transparent")
        self.search = ctk.CTkEntry(f, height=40, corner_radius=12, border_width=0, fg_color=CARD,
                                   text_color=TEXT, font=F(14), placeholder_text="Search your cards…")
        self.search.pack(fill="x", pady=(6, 6))
        self.search.bind("<KeyRelease>", lambda e: self.render_cards())
        crow = ctk.CTkFrame(f, fg_color="transparent")
        crow.pack(fill="x", pady=(0, 8))
        self.cchips = {}
        for i, key in enumerate(CHIP_ORDER):
            crow.grid_columnconfigure(i, weight=1, uniform="cchip")
            b = ctk.CTkButton(crow, text="", height=28, corner_radius=8, font=F(11),
                              command=lambda k=key: self.set_cards_filter(k))
            b.grid(row=0, column=i, sticky="ew", padx=2)
            self.cchips[key] = b

        # bottom bar first so it is never squeezed out
        bar = ctk.CTkFrame(f, fg_color="transparent")
        bar.pack(side="bottom", fill="x", pady=(8, 0))
        self.n_lbl = ctk.CTkLabel(bar, text="", text_color=MUTED, font=F(12))
        self.n_lbl.pack(side="left")
        ctk.CTkButton(bar, text="Delete", width=80, height=32, corner_radius=10, fg_color=FIELD,
                      hover_color=DANGER_HOVER, text_color=DANGER, font=F(12, "bold"),
                      command=self.delete_selected).pack(side="right")
        ctk.CTkButton(bar, text="★ Star / unstar", width=120, height=32, corner_radius=10,
                      fg_color=FIELD, hover_color=HILITE, text_color=TEXT, font=F(12, "bold"),
                      command=self.star_selected).pack(side="right", padx=6)

        box = ctk.CTkFrame(f, fg_color=CARD, corner_radius=14)
        box.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(box, columns=("star", "front", "kind", "meaning"), show="headings",
                                 selectmode="browse", style="Fc.Treeview")
        for col, text, w, anchor, stretch in (("star", "★", 38, "center", False),
                                              ("front", "Card", 180, "w", False),
                                              ("kind", "Type", 78, "w", False),
                                              ("meaning", "Meaning", 240, "w", True)):
            self.tree.heading(col, text=text, anchor="center" if col == "star" else "w")
            self.tree.column(col, width=w, minwidth=w if not stretch else 120, anchor=anchor,
                             stretch=stretch)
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
        """Resolve a (light, dark) colour pair for widgets that don't switch themes themselves."""
        return color[1] if self.theme == "dark" else color[0]

    def style_tree(self):
        if ttk is None:
            return
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("Fc.Treeview", background=self.rc(CARD), fieldbackground=self.rc(CARD),
                     foreground=self.rc(TEXT), rowheight=30, borderwidth=0, font=(FONT, 10))
        st.map("Fc.Treeview", background=[("selected", self.rc(ACCENT))],
               foreground=[("selected", self.rc(ON_ACCENT))])
        st.configure("Fc.Treeview.Heading", background=self.rc(CARD), foreground=self.rc(MUTED),
                     borderwidth=0, relief="flat", font=(FONT, 9, "bold"))
        st.map("Fc.Treeview.Heading", background=[("active", self.rc(CARD))])
        st.layout("Fc.Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        if hasattr(self, "tree"):
            self.tree.tag_configure("starred", foreground=self.rc(ORANGE))

    def set_cards_filter(self, k):
        self.cards_filter = k
        self.render_cards()

    def update_card_chips(self):
        for k, b in self.cchips.items():
            act = k == self.cards_filter
            b.configure(text=f"{CHIP_LABEL[k]} {self.count_kind(k)}", fg_color=ACCENT if act else FIELD,
                        hover_color=ACCENT_HOVER if act else HILITE,
                        text_color=ON_ACCENT if act else MUTED)

    @staticmethod
    def row_values(c):
        first = c["definition"].split("\n")[0]
        pos = POS_SHORT.get(c["pos"], "")
        meaning = (f"({pos}) " if pos else "") + first
        kind = {"word": "Word", "idiom": "Idiom", "collocation": "Colloc."}[c["kind"]]
        return ("★" if c.get("star") else "☆", c["front"], kind,
                meaning[:140] + ("…" if len(meaning) > 140 else ""))

    def render_cards(self):
        """Fill the table with every matching card (a table handles thousands of rows instantly)."""
        q = self.search.get().strip().lower()
        self.update_card_chips()

        def hit(c):
            if self.cards_filter == "star":
                if not c.get("star"):
                    return False
            elif c["kind"] != self.cards_filter:
                return False
            hay = " ".join([c["front"], c["definition"], c["unit"], c["fa"], c["kind"],
                            " ".join(c["synonyms"])]).lower()
            return not q or q in hay

        mine = [c for c in reversed(self.cards) if not c["unit"]]
        deck = [c for c in self.cards if c["unit"]]
        items = [c for c in mine + deck if hit(c)]
        self.tree.delete(*self.tree.get_children())
        self.cmap, self.iid_of = {}, {}
        for n, c in enumerate(items):
            iid = f"c{n}"
            self.cmap[iid] = c
            self.iid_of[id(c)] = iid
            self.tree.insert("", "end", iid=iid, values=self.row_values(c),
                             tags=("starred",) if c.get("star") else ())
        self.n_lbl.configure(text=f"{len(items)} cards")

    def update_card_row(self, c):
        iid = self.iid_of.get(id(c))
        self.update_card_chips()
        if not iid:
            return
        if self.cards_filter == "star" and not c.get("star"):
            self.tree.delete(iid)
            self.iid_of.pop(id(c), None)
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
        iid = self.tree.identify_row(e.y)
        c = self.cmap.get(iid)
        if not c or self.tree.identify_column(e.x) == "#1":
            return
        lines = [("(" + POS_SHORT[c["pos"]] + ") " if c["pos"] in POS_SHORT else "") + c["definition"]]
        if c["synonyms"]:
            lines.append("Synonyms: " + ", ".join(c["synonyms"]))
        if c["antonyms"]:
            lines.append("Antonyms: " + ", ".join(c["antonyms"]))
        if c["example"]:
            lines.append("Example: " + c["example"])
        if c["fa"]:
            lines.append("Persian: " + c["fa"])
        if c["note"]:
            lines.append("Note: " + c["note"])
        if c["unit"]:
            lines.append("[" + c["unit"] + "]")
        messagebox.showinfo(c["front"], "\n\n".join(lines))

    def star_selected(self):
        c = self.selected_card()
        if c:
            self.toggle_star(c)

    def delete_selected(self):
        c = self.selected_card()
        if not c:
            return
        if messagebox.askyesno("Delete card", f"Delete “{c['front']}”?"):
            self.cards.remove(c)
            self.save()
            self.refresh_tabs()
            self.render_cards()

    # ------------------------------------------------------------ storage
    @staticmethod
    def norm(c):
        today = date.today().isoformat()
        for k, v in (("pos", ""), ("fa", ""), ("note", ""), ("unit", ""), ("phonetic", ""),
                     ("example", ""), ("box", 1), ("created", today), ("due", today), ("star", False),
                     ("fetched", False)):
            c.setdefault(k, v)
        c.setdefault("synonyms", [])
        c.setdefault("antonyms", [])
        c.setdefault("reps", 0 if c["box"] == 1 else 1)
        c.setdefault("first_seen", "" if c["unit"] else c["created"])

    def import_deck(self):
        """Add IELTS deck cards that were never imported before (deleted ones stay deleted)."""
        deck = load_deck()
        current = {d["id"] for d in deck}
        before = len(self.cards)
        # idioms / collocations that were dropped from the deck and never studied or starred
        self.cards = [c for c in self.cards
                      if not (str(c.get("id", "")).startswith("deck:")
                              and c["kind"] in ("idiom", "collocation")
                              and c["id"] not in current and c["reps"] == 0 and not c.get("star"))]
        removed = before - len(self.cards)
        have = {(c["kind"], c["front"].lower()) for c in self.cards}
        today = date.today().isoformat()
        added = 0
        for d in deck:
            if d["id"] in self.imported:
                continue
            self.imported.add(d["id"])
            if (d["kind"], d["front"].lower()) in have:
                continue
            card = dict(d, phonetic="", box=1, reps=0, due=today, created=today, first_seen="",
                        star=False, fetched=False)
            self.cards.append(card)
            added += 1
        if added or removed:
            self.save()

    def load(self):
        try:
            with open(DATA, encoding="utf-8") as f:
                d = json.load(f)
            self.cards = d.get("cards", [])
            self.theme = d.get("theme", "dark")
            self.session_size = int(d.get("session_size", 20))
            self.accent = d.get("accent", "us") if d.get("accent") in ACCENT_LANG else "us"
            self.imported = set(d.get("imported", []))
        except FileNotFoundError:
            today = date.today().isoformat()
            self.cards = [dict(s, id=uuid.uuid4().hex, box=1, reps=0, due=today, created=today,
                               first_seen=today) for s in SEED]
        except Exception:
            pass

    def save(self):
        """Debounced: many quick changes become one write, so the window never stutters."""
        if self._save_job is None:
            try:
                self._save_job = self.after(1200, self._flush)
            except Exception:
                self._flush()

    def _flush(self):
        self._save_job = None
        try:
            with open(DATA, "w", encoding="utf-8") as f:
                json.dump({"theme": self.theme, "session_size": self.session_size,
                           "accent": self.accent, "imported": sorted(self.imported),
                           "cards": self.cards}, f, ensure_ascii=False, separators=(",", ":"))
        except Exception:
            pass

    def close(self):
        self._flush()
        self.destroy()


if __name__ == "__main__":
    App().mainloop()
