@echo off
setlocal
title Plan A - Fix step 3
call "%~dp0_common.bat"
if errorlevel 1 goto :fail
"%PYEXE%" "%~dp0Fix_Step3.py" %*
echo.
pause
exit /b 0
:fail
pause
exit /b 1