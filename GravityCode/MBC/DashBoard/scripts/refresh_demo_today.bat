@echo off
cd /d "%~dp0"
D:\MFA_IOT_DASHBOARD-main\_runtime\venvs\mfaserver\Scripts\python.exe -X utf8 "%~dp0seed_demo_data.py"
pause
