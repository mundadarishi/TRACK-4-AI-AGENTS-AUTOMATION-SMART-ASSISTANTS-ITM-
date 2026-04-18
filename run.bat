@echo off
echo ==============================================
echo Starting Antigravity Academic AI System...
echo ==============================================

echo [1/2] Starting Backend Server (FastAPI)...
start "Antigravity Backend" cmd /k "cd backend && python -m uvicorn main:app --reload --port 8000"

echo [2/2] Starting Frontend Server (Vite/React)...
start "Antigravity Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ==============================================
echo Both servers are starting up in separate windows!
echo.
echo The Frontend will be available at: http://localhost:5173/
echo The Backend is running on: http://127.0.0.1:8000
echo ==============================================
echo To stop the servers, just close the two new command prompt windows.
pause
