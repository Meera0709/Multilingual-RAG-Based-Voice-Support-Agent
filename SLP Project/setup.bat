@echo off
REM Windows setup script for Multilingual AI Customer Support System

echo ========================================
echo Multilingual AI Customer Support Setup
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Checking Python installation...
python --version

echo.
echo [2/5] Creating virtual environment...
if exist "venv\" (
    echo Virtual environment already exists, skipping creation
) else (
    python -m venv venv
    echo Virtual environment created successfully
)

echo.
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip

echo.
echo [5/5] Installing required packages...
echo This may take several minutes, please be patient...
pip install -r requirements.txt

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Review env_template.txt and create .env file if needed (optional)
echo 2. Run start_backend.bat in one terminal
echo 3. Run start_frontend.bat in another terminal
echo 4. Open http://localhost:8501 in your browser
echo.
echo For more information, see README.md
echo.

pause

