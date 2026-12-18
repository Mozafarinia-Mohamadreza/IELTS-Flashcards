@echo off
REM Builds PictureCards.exe from picture_cards.py (run on Windows, in the same folder as picture_cards.py and general_deck.py)
python -m pip install --upgrade customtkinter pillow pyinstaller
python -m PyInstaller --noconsole --onefile --collect-all customtkinter --name PictureCards picture_cards.py
echo.
echo Done. Your app is here: dist\PictureCards.exe
pause
