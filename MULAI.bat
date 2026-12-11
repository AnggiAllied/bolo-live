@echo off
cd /d "%~dp0"
set "PY="
if exist lingkungan\Scripts\python.exe set "PY=lingkungan\Scripts\python.exe"
if exist lingkungan\python.exe set "PY=lingkungan\python.exe"
if not defined PY (
  echo Jalankan PASANG.bat dulu.
  pause & exit /b 1
)
start "" /min cmd /c "timeout /t 3 >nul & start http://127.0.0.1:8777/ & start http://127.0.0.1:8777/panel"
%PY% -u server.py
pause
