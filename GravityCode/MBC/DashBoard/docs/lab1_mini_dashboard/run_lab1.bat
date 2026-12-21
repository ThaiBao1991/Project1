@echo off
title Lab 1 - Mini OEE Dashboard (Port 8090)
cd /d "%~dp0"
echo Dang mo Lab 1 Mini OEE Dashboard tai: http://127.0.0.1:8090/
echo Nhan Ctrl+C de dung.
D:\MFA_IOT_DASHBOARD-main\_runtime\venvs\mfaweb\Scripts\python.exe -X utf8 "%~dp0mini_server.py"
pause
