@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title TikTok Favorites Cleaner - LDPlayer Clean VM

echo ============================================================
echo  TikTok Favorites Cleaner - LDPlayer Clean VM (No DB Needed)
echo ============================================================
echo.

set "PYTHON_CMD="
python --version >nul 2>&1 && set "PYTHON_CMD=python"
if not defined PYTHON_CMD py -3 --version >nul 2>&1 && set "PYTHON_CMD=py -3"
if not defined PYTHON_CMD py --version >nul 2>&1 && set "PYTHON_CMD=py"

if not defined PYTHON_CMD goto :NO_PYTHON

%PYTHON_CMD% -B -c "import customtkinter, PIL" >nul 2>&1
if not "%ERRORLEVEL%"=="0" goto :INSTALL_DEPS

:RUN_APP
%PYTHON_CMD% -B -X utf8 "%~dp0tools\setup_and_run_ld_unfavorite.py" %*
set "EXIT_CODE=%ERRORLEVEL%"

if "%EXIT_CODE%"=="0" exit /b 0
if "%EXIT_CODE%"=="2" exit /b 0

echo.
echo [ERROR] Tool exited with code: %EXIT_CODE%
if "%~1"=="" pause
exit /b %EXIT_CODE%

:INSTALL_DEPS
echo Installing required packages (customtkinter, Pillow)...
%PYTHON_CMD% -m pip install "customtkinter>=5.2.0" "Pillow>=10.0.0" --quiet
if not "%ERRORLEVEL%"=="0" %PYTHON_CMD% -m pip install --user "customtkinter>=5.2.0" "Pillow>=10.0.0" --quiet
if not "%ERRORLEVEL%"=="0" goto :DEPS_FAIL
goto :RUN_APP

:DEPS_FAIL
echo [ERROR] Failed to install customtkinter / Pillow!
pause
exit /b 1

:NO_PYTHON
echo [ERROR] Python 3 not found! Please install Python 3.10+ from https://python.org
pause
exit /b 1
