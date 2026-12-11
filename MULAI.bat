@echo off
cd /d "%~dp0"
start "" /min cmd /c "timeout /t 2 >nul & start http://127.0.0.1:8777/ & start http://127.0.0.1:8777/panel"
if exist lingkungan\Scripts\python.exe (lingkungan\Scripts\python.exe -u server.py) else (python -u server.py)
pause
