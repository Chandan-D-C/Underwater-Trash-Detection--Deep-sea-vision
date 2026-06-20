@echo off
echo ===========================================
echo   Starting Deep See Application (Python 3.12)
echo ===========================================

:: Use Python 3.12 specifically
set PY_CMD=py -3.12

echo [1/3] Starting Backend API...
start "DeepSee Backend" %PY_CMD% backend/app.py

echo Waiting for backend to initialize...
timeout /t 5 >nul

echo [2/3] Starting Frontend Server...
cd frontend
start "DeepSee Frontend" %PY_CMD% -m http.server 8000

echo [3/3] Opening Browser...
timeout /t 2 >nul
start http://localhost:8000

echo ===========================================
echo   All Systems Go! 🚀
echo   - Backend running on port 5000
echo   - Frontend running on port 8000
echo   - Browser launched
echo ===========================================
echo   Do not close the popup terminal windows!
pause
