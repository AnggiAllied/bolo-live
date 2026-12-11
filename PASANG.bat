@echo off
rem Memasang semua kebutuhan LIVE Bolo. Cukup dijalankan sekali.
cd /d "%~dp0"
title Pemasang LIVE Bolo
if exist lingkungan\python.exe (
  echo Versi ini sudah siap pakai. Langsung jalankan MULAI.bat atau SIARAN.bat.
  pause & exit /b 0
)
set "PY="
py -3.12 -c "pass" >nul 2>&1 && set "PY=py -3.12"
if not defined PY python -c "import sys; sys.exit(sys.version_info[:2] != (3, 12))" >nul 2>&1 && set "PY=python"
if not defined PY (
  echo Python 3.12 belum ada.
  echo Pasang dulu dari https://www.python.org/downloads/ lalu centang "Add python.exe to PATH".
  pause & exit /b 1
)
echo [1/3] Membuat lingkungan...
%PY% -m venv lingkungan || goto gagal
echo [2/3] Mengunduh pustaka...
lingkungan\Scripts\python.exe -m pip install --disable-pip-version-check -r requirements.txt || goto gagal
echo [3/3] Merekam suara Bolo, bisa beberapa menit...
lingkungan\Scripts\python.exe rekam.py || goto gagal
echo.
echo Selesai. Jalankan MULAI.bat untuk mencoba, atau SIARAN.bat untuk siaran.
pause
exit /b 0
:gagal
echo.
echo Pemasangan gagal. Periksa internet, lalu jalankan lagi.
pause
exit /b 1
