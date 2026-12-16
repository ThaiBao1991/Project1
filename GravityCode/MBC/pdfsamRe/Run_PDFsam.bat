@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title PDFsam Py

set "PYTHON_CMD="
python --version >nul 2>&1 && set "PYTHON_CMD=python"
if not defined PYTHON_CMD py -3 --version >nul 2>&1 && set "PYTHON_CMD=py -3"
if not defined PYTHON_CMD py --version >nul 2>&1 && set "PYTHON_CMD=py"

if not defined PYTHON_CMD goto :NO_PYTHON

%PYTHON_CMD% "%~dp0main.py"
set "EXIT_CODE=%ERRORLEVEL%"

if "%EXIT_CODE%"=="0" exit /b 0
if "%EXIT_CODE%"=="2" exit /b 0

echo [ERROR] Application exited with code: %EXIT_CODE%
pause
exit /b %EXIT_CODE%

:NO_PYTHON
echo [ERROR] Python 3 was not found on this machine!
pause
exit /b 1
