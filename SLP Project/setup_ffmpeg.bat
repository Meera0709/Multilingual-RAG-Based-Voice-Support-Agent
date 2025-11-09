@echo off
REM Add FFmpeg to PATH for current session only (no admin needed)

echo ========================================
echo Setting up FFmpeg
echo ========================================
echo.

REM Check if FFmpeg directory exists
if exist "C:\ffmpeg\bin\ffmpeg.exe" (
    echo FFmpeg found at C:\ffmpeg\bin
    set FFMPEG_PATH=C:\ffmpeg\bin
    goto :found
)

if exist "C:\ffmpeg\ffmpeg-8.0-essentials_build\bin\ffmpeg.exe" (
    echo FFmpeg found at C:\ffmpeg\ffmpeg-8.0-essentials_build\bin
    set FFMPEG_PATH=C:\ffmpeg\ffmpeg-8.0-essentials_build\bin
    goto :found
)

REM FFmpeg not found
echo ❌ FFmpeg not found
echo.
echo Please:
echo 1. Download from: https://www.gyan.dev/ffmpeg/builds/
echo 2. Extract to C:\ffmpeg
echo 3. Run this script again
goto :end

:found
REM Add to PATH for this session
set PATH=%PATH%;%FFMPEG_PATH%

REM Test FFmpeg
echo.
echo Testing FFmpeg...
ffmpeg -version

if %errorlevel% equ 0 (
    echo.
    echo ✅ FFmpeg is working!
    echo.
    echo Now run:
    echo   start_backend.bat
) else (
    echo.
    echo ❌ FFmpeg test failed
)

:end
echo.
pause
