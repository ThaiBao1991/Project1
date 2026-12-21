@echo off
setlocal EnableExtensions
chcp 65001 >nul
cd /d "%~dp0"

set "HUB_CAND="
if exist "%~dp0..\SharedAIHub\tools\hub_doctor.py" (
    for %%I in ("%~dp0..\SharedAIHub") do set "HUB_CAND=%%~fI"
) else if exist "%USERPROFILE%\.shared-ai-hub\tools\hub_doctor.py" (
    for %%I in ("%USERPROFILE%\.shared-ai-hub") do set "HUB_CAND=%%~fI"
) else if exist "%~dp0SharedAIHub\tools\hub_doctor.py" (
    for %%I in ("%~dp0SharedAIHub") do set "HUB_CAND=%%~fI"
)

if "%HUB_CAND%"=="" (
    echo [!] Khong tim thay SharedAIHub tai ..\SharedAIHub hoac %USERPROFILE%\.shared-ai-hub.
    set /p "HUB_CAND=Nhap duong dan day du toi thu muc SharedAIHub: "
)

if not exist "%HUB_CAND%\tools\hub_doctor.py" (
    echo [LOI] Khong tim thay tools\hub_doctor.py tai: %HUB_CAND%
    pause
    exit /b 1
)

echo [OK] Da tim thay SharedAIHub tai: %HUB_CAND%
python -B -X utf8 "%HUB_CAND%\tools\hub_doctor.py" --wire-all --projects "%~dp0."
python -B -X utf8 "%HUB_CAND%\tools\bootstrap_deps.py" --status
if /I not "%~1"=="--silent" pause
