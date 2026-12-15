@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ========================================
echo  TikTok Download Manager (v1.13.0)
echo ========================================
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found! Please install Python 3.9+ from https://python.org
    pause
    exit /b 1
)

python -B -c "import yt_dlp, customtkinter, requests" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing required packages...
    pip install -r "%~dp0requirements.txt" --quiet
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

python -B -X utf8 "%~dp0src\app_launcher.py" %*
if %errorlevel% neq 0 pause
