@echo off
REM Groq Chatbot Startup Script
REM Finds Python 3.9.5 and starts backend and frontend in separate terminals

echo Checking for Python 3.9.5...

python --version 2>&1 | findstr "3.9.5" >nul
if %errorlevel% neq 0 (
    echo Error: Python 3.9.5 not found in PATH. Please ensure Python 3.9.5 is installed and in PATH.
    pause
    exit /b 1
)

echo Python 3.9.5 found. Starting backend...

REM Start backend in a new terminal
start "Backend Server" cmd /k "cd /d %~dp0backend && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 3 /nobreak >nul

echo Starting frontend...

REM Open frontend in browser (served by backend)
start http://localhost:8000

echo Chatbot started! Backend running on port 8000, frontend opened in browser.
pause