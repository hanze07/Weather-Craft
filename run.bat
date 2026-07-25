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
echo [1/4] Checking dependencies...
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

REM Fix huggingface-hub compatibility
echo [2/4] Checking huggingface-hub version...
python -c "import huggingface_hub; from packaging import version; exit(0 if version.parse(huggingface_hub.__version__) >= version.parse('0.28.0') else 1)" >nul 2>&1
if not errorlevel 1 (
    echo [WARNING] huggingface-hub >= 0.28.0 detected, downgrading to 0.27.1...
    pip install "huggingface-hub==0.27.1"
    if errorlevel 1 (
        echo [INFO] Downgrade failed, trying to upgrade gradio instead...
        pip install --upgrade gradio
    )
) else (
    echo [INFO] huggingface-hub version is compatible
)

REM Check .env file
echo [3/4] Checking config...
if not exist .env (
    echo [WARNING] .env file not found!
    echo Please run: copy .env.example .env
    echo Then edit .env and fill in your API Key
    pause
    exit /b 1
)
echo [INFO] Config file found

REM Start app
echo [4/4] Starting WeatherCraft...
echo.
python app.py
pause
