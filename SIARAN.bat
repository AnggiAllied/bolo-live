@echo off
rem Membuka layar siaran LIVE Bolo (jendela tegak) dan panel kendali. TIDAK memulai LIVE di TikTok.
cd /d "%~dp0"
set "PY="
if exist lingkungan\Scripts\python.exe set "PY=lingkungan\Scripts\python.exe"
if exist lingkungan\python.exe set "PY=lingkungan\python.exe"
if not defined PY (
  echo Jalankan PASANG.bat dulu.
  pause & exit /b 1
)
curl -s -m 2 http://127.0.0.1:8777/api/status >nul 2>&1
if errorlevel 1 start "Server LIVE Bolo - jangan ditutup" /min %PY% -u server.py
:tunggu
curl -s -m 2 http://127.0.0.1:8777/api/status >nul 2>&1
if errorlevel 1 (ping -n 2 127.0.0.1 >nul & goto tunggu)
set CH=%ProgramFiles%\Google\Chrome\Application\chrome.exe
if not exist "%CH%" set CH=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe
if not exist "%CH%" (
  echo Google Chrome belum terpasang.
  pause & exit /b 1
)
start "" "%CH%" --user-data-dir="%~dp0profil-siaran" --no-first-run --no-default-browser-check --autoplay-policy=no-user-gesture-required --disable-backgrounding-occluded-windows --disable-renderer-backgrounding --disable-background-timer-throttling --disable-features=CalculateNativeWinOcclusion --force_high_performance_gpu --window-size=480,832 --window-position=40,0 --app="http://127.0.0.1:8777/?siaran&mulai"
start "" http://127.0.0.1:8777/panel
