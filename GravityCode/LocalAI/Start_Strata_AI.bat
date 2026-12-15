@echo off
chcp 65001 >nul
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
cd /d "%~dp0"
start "" pythonw -X utf8 LocalAI_Strata_Studio.py
exit
