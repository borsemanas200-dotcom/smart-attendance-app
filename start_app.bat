@echo off
echo ==========================================
echo   Starting Smart Attendance App Servers
echo ==========================================

echo.
echo [1/2] Starting Backend Server (Port 8000)...
start "Backend Server (Do not close)" cmd /k "cd backend && python -m uvicorn app.main:app --reload --port 8000"

echo.
echo [2/2] Starting Frontend Server (Port 3000)...
start "Frontend Server (Do not close)" cmd /k "cd frontend && npm run dev"

echo.
echo ==========================================
echo   Servers are launching...
echo ==========================================
echo 1. Please keep the two new black windows OPEN.
echo 2. Wait about 30 seconds for them to initialize.
echo 3. Then open your browser to: http://localhost:3000
echo.
pause
