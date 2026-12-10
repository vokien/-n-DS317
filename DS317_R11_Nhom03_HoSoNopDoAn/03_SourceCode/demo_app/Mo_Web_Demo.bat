@echo off
chcp 65001 >nul
title DS317 - Web Demo Dieu Do Cau Ben (Streamlit)
cd /d "%~dp0"
echo Dang khoi dong Web Demo Streamlit (http://localhost:8501)...
echo Nhan Ctrl+C hoac dong cua so nay de tat ung dung.
python -m streamlit run "%~dp0app.py"
if %errorlevel% neq 0 (
    echo.
    echo [LOI] Khong khoi dong duoc Streamlit. Kiem tra lai Python va thu vien trong requirements.txt.
    pause
)

