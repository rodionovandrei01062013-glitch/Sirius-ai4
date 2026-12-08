@echo off
cd /d "%~dp0"
py -m pip install -r requirements.txt
py -m PyInstaller --noconfirm --onefile --windowed --name Sirius main.py
echo Build complete. See dist\Sirius.exe
pause
