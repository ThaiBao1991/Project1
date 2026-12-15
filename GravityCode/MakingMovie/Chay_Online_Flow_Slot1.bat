@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -u -X utf8 run_online_flow_test.py
