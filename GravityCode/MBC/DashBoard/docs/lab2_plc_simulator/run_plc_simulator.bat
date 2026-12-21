@echo off
title Lab 2 - PLC Simulator for Line A20
cd /d "%~dp0"
echo Dang chay PLC Simulator ban du lieu Line A20 moi 2 giay vao MFACollectorService (:6969)...
echo Hay mo song song trinh duyet: http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/
D:\MFA_IOT_DASHBOARD-main\_runtime\venvs\mfaweb\Scripts\python.exe -X utf8 "%~dp0plc_simulator_mfa.py" --line A20 --interval 2
pause
