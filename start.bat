@echo off
REM aktualny folder projektu
set CURRENT_DIR=%~dp0

REM usuwamy ostatni backslash
set CURRENT_DIR=%CURRENT_DIR:~0,-1%

REM folder autostartu
set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
set AUTOSTART_FILE=%STARTUP_FOLDER%\P2PTablica.bat

REM tworzymy plik autostartu z katalogiem roboczym ustawionym na projekt
(
echo @echo off
echo cd /d "%CURRENT_DIR%"
echo start "" pythonw.exe "app.py"
) > "%AUTOSTART_FILE%"