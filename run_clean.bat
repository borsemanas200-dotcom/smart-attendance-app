@echo off
echo ========================================================
echo   SMART ATTENDANCE APP - CLEAN START
echo ========================================================
echo.
echo [1/4] Stopping any existing servers...
taskkill /F /IM python.exe /T >nul 2>&1
taskkill /F /IM node.exe /T >nul 2>&1

echo.
echo [2/4] Resetting Database (Fixing "Signup Failed" error)...
cd backend
if exist *.db del /F /Q *.db
if exist *.db.bak del /F /Q *.db.bak
cd ..

echo.
echo [3/4] Starting Backend (Port 8000)...
start "Backend (Do Not Close)" cmd /k "cd backend && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

echo.
echo [4/4] Starting Frontend (Port 3000)...
start "Frontend (Do Not Close)" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================================
echo   Setup Complete!
echo ========================================================
echo Please wait 30 seconds for the servers to start.
echo.
echo Then go to: http://127.0.0.1:3000/signup
echo (Use 127.0.0.1, not localhost)
echo.
pause
