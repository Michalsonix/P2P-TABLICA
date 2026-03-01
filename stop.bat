@echo off
REM folder autostartu bieżącego użytkownika
set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup

REM nazwa pliku autostartu
set AUTOSTART_FILE=%STARTUP_FOLDER%\P2PTablica.bat

REM usuwa plik autostartu
if exist "%AUTOSTART_FILE%" del "%AUTOSTART_FILE%"