@echo off
title Lab 2 - MFACollectorService (Port 6969)
cd /d D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard\MFACollectorService
echo Dang khoi dong MFACollectorService tai http://0.0.0.0:6969/maindata_new02 ...
D:\MFA_IOT_DASHBOARD-main\_runtime\venvs\collector\Scripts\python.exe -X utf8 mfaCollectorService.py
pause
