@echo off
echo ========================================
echo   WeatherCraft AI - One Click Start
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.8+
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check virtual environment
python -c "import sys; sys.exit(0 if sys.prefix == sys.base_prefix else 1)" >nul 2>&1
if not errorlevel 1 (
    echo [WARNING] Running in global Python environment
    echo [TIP] If you encounter dependency conflicts, consider using a venv:
    echo   python -m venv venv
    echo   venv\Scripts\activate
    echo   pip install -r requirements.txt
    echo.
)

REM Check and install dependencies
echo [1/3] Checking dependencies...
pip show python-dotenv >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
) else (
    echo [INFO] Dependencies already installed
)

REM Check .env file
echo [2/3] Checking config...
if not exist .env (
    echo [WARNING] .env file not found!
    echo Please run: copy .env.example .env
    echo Then edit .env and fill in your API Key
    pause
    exit /b 1
)
echo [INFO] Config file found

REM Start app
echo [3/3] Starting WeatherCraft...
echo.
python app.py
pause

