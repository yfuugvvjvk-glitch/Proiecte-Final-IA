@echo off
chcp 65001 >nul
"C:\Program Files\Orange\python.exe" "%~dp0scripts\actualizeaza_date.py"
echo.
echo Datele au fost actualizate. Apasa o tasta pentru a deschide proiectul in Orange.
pause >nul
start "" "%~dp0PORNESTE_PROIECTUL.exe"
