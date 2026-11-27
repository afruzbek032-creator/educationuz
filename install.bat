@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

where py >nul 2>&1
if errorlevel 1 (
  echo Python topilmadi. https://python.org/downloads/ sahifasidan Python 3.11+ o'rnating.
  echo O'rnatishda "Add Python to PATH" bandini belgilang.
  pause
  exit /b 1
)

py -3.11 -m venv venv 2>nul
if not exist venv\Scripts\python.exe py -3.12 -m venv venv
if not exist venv\Scripts\python.exe py -3 -m venv venv

call venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if not exist .env copy .env.example .env

echo.
echo O'rnatish tugadi. .env faylida BOT_TOKEN va ADMIN_TELEGRAM_ID ni kiriting.
pause
