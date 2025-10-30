@echo off
cd /d "D:\projects\chatbot\backend"
echo Starting server from: %cd%
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause