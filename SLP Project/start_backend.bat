@echo off
REM Windows batch script to start the backend server

echo ========================================
echo Starting Backend API Server
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

REM Add FFmpeg to PATH if it exists (for current session)
if exist "C:\ffmpeg\bin\ffmpeg.exe" (
    set PATH=%PATH%;C:\ffmpeg\bin
    echo FFmpeg found and added to PATH
    echo.
) else if exist "C:\ffmpeg\ffmpeg-8.0-essentials_build\bin\ffmpeg.exe" (
    set PATH=%PATH%;C:\ffmpeg\ffmpeg-8.0-essentials_build\bin
    echo FFmpeg found and added to PATH
    echo.
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Navigate to backend directory
cd backend

echo Starting FastAPI server on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.

REM Start backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

pause

