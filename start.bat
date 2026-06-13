@echo off
echo.
echo  ===================================================
echo   VOXARIA: The Lost Voice Chronicles
echo   Every Quest Reclaims a Voice.
echo  ===================================================
echo.

:: ─── OPTION MENU ───
echo  What would you like to start?
echo.
echo   [1] Frontend only  (open in browser — no setup needed)
echo   [2] Backend API    (requires Python 3.10+)
echo   [3] Full Stack     (Frontend + Backend together)
echo   [4] Run Agent Tests
echo.
set /p choice="  Enter choice (1/2/3/4): "

if "%choice%"=="1" goto frontend
if "%choice%"=="2" goto backend
if "%choice%"=="3" goto fullstack
if "%choice%"=="4" goto tests
goto invalid

:: ─── FRONTEND ───
:frontend
echo.
echo  [*] Opening Voxaria frontend in your browser...
start frontend\index.html
echo  [+] Done! Voxaria is running in your browser.
goto end

:: ─── BACKEND ───
:backend
echo.
echo  [*] Setting up Voxaria backend...
cd backend

if not exist venv (
    echo  [*] Creating virtual environment...
    python -m venv venv
)

echo  [*] Activating virtual environment...
call venv\Scripts\activate

echo  [*] Installing dependencies...
pip install -r requirements.txt -q

echo.
echo  [+] Starting backend API on http://localhost:8000
echo  [+] API docs available at http://localhost:8000/docs
echo.
uvicorn main:app --reload --host 0.0.0.0 --port 8000
cd ..
goto end

:: ─── FULL STACK ───
:fullstack
echo.
echo  [*] Starting full Voxaria stack...

:: Open frontend
start frontend\index.html

:: Start backend
cd backend
if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate
pip install -r requirements.txt -q
echo  [+] Frontend: http://localhost:3000 (or opened in browser)
echo  [+] Backend API: http://localhost:8000
echo  [+] API Docs: http://localhost:8000/docs
echo.
uvicorn main:app --reload --host 0.0.0.0 --port 8000
cd ..
goto end

:: ─── TESTS ───
:tests
echo.
echo  [*] Running Voxaria agent tests...
cd agents

if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate
pip install -r requirements.txt -q
pip install pytest pytest-asyncio -q

echo.
python -m pytest tests/ -v --tb=short
cd ..
goto end

:invalid
echo  [!] Invalid choice. Please run the script again.

:end
echo.
pause
