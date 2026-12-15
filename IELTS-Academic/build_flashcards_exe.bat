@echo off
REM Builds Flashcards.exe from flashcards.py (run on Windows, in the same folder as flashcards.py)
python -m pip install --upgrade customtkinter pyinstaller
python -m PyInstaller --noconsole --onefile --collect-all customtkinter --name Flashcards flashcards.py
echo.
echo Done. Your app is here: dist\Flashcards.exe
pause
