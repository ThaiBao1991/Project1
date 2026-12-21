@echo off
title MFA Host - All Services (MFAServer + MFAWeb)
set "SCRIPTS_DIR=%~dp0"
set "APP_ROOT=D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard"
set "RT_ROOT=D:\MFA_IOT_DASHBOARD-main\_runtime"

echo [1/4] Starting Portable MySQL 8.4 (127.0.0.1:3306)...
start "MFA_MySQL_3306" /min "%RT_ROOT%\mysql\bin\mysqld.exe" --defaults-file="%RT_ROOT%\mysql\my.ini" --console
timeout /t 8 /nobreak >nul

echo [2/4] Starting MFAServer Django + Daphne (0.0.0.0:8000)...
start "MFA_Server_8000" /min cmd /k "cd /d %APP_ROOT%\MFAServer && "%RT_ROOT%\venvs\mfaserver\Scripts\python.exe" -m daphne -b 0.0.0.0 -p 8000 VNM.asgi:application"

echo [3/4] Starting MFAWeb FastAPI Backend (0.0.0.0:8001)...
start "MFA_WebAPI_8001" /min cmd /k "cd /d %APP_ROOT%\MFAWeb\backend && "%RT_ROOT%\venvs\mfaweb\Scripts\python.exe" -X utf8 -m app --mode production"

echo [4/4] Starting MFAWeb React Frontend SPA (0.0.0.0:3000)...
start "MFA_WebUI_3000" /min cmd /k "cd /d "%SCRIPTS_DIR%" && "%RT_ROOT%\node\node.exe" "%SCRIPTS_DIR%serve_frontend.mjs""

echo.
echo ============================================================
echo Da khoi dong ca 2 he thong Dashboard!
echo - MFAServer Realtime : http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/
echo - MFAWeb Insight UI  : http://127.0.0.1:3000/
echo - MFAWeb API Docs    : http://127.0.0.1:8001/docs
echo.
echo Truy cap tu may khac trong mang LAN (sau khi chay open_firewall_admin.bat voi quyen Admin):
echo - Qua IP     : http://192.168.43.172:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/
echo                http://192.168.43.172:3000/
echo - Qua Domain : http://%COMPUTERNAME%.vdm.mabuchi-motor.co.jp:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/
echo                http://%COMPUTERNAME%.vdm.mabuchi-motor.co.jp:3000/
echo ============================================================
pause
