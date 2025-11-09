@echo off
REM Windows batch script to start the frontend

echo ========================================
echo Starting Frontend (Streamlit)
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Navigate to frontend directory
cd frontend

echo Starting Streamlit on http://localhost:8501
echo The app will open in your browser automatically
echo Press Ctrl+C to stop the server
echo.

REM Start frontend
streamlit run app.py --server.port 8501

pause

