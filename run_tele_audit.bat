@echo off
title TELEGRAM WEB AUDITOR (PRO)
mode con: cols=85 lines=30
color 0B

cd /d "%~dp0"

echo ===========================================
echo    TELEGRAM WEB AUDITOR - PREMIUM V1
echo ===========================================
echo.

:: Check for Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [LOI] Khong tim thay Python! 
    echo Vui long tai va cai tai: python.org
    pause
    exit /b
)

:: Install Dependencies
echo [1/3] Dang cai dat Flask va Telethon...
pip install flask telethon >nul 2>&1

:: Start Server
echo [2/3] Dang khoi dong Backend Server...
start "" http://127.0.0.1:5000
python app.py

pause
