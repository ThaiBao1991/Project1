@echo off
echo Stopping MFAWeb Frontend, MFAWeb API, MFAServer, and Portable MySQL...
taskkill /FI "WINDOWTITLE eq MFA_WebUI_3000*" /T /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq MFA_WebAPI_8001*" /T /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq MFA_Server_8000*" /T /F >nul 2>&1
D:\MFA_IOT_DASHBOARD-main\_runtime\mysql\bin\mysqladmin.exe -u root -h 127.0.0.1 shutdown >nul 2>&1
echo Done.
pause
