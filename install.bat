@echo off
title Stripchat Downloader — Installer
color 0A

echo.
echo  =====================================================
echo    Stripchat Video Downloader v2.0 — Setup
echo  =====================================================
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  [ERROR] Python not found. Download from https://www.python.org/
    echo  During install, tick "Add Python to PATH".
    pause & exit /b 1
)
echo  [OK] Python found.

echo.
echo  Installing / upgrading yt-dlp ...
pip install --upgrade yt-dlp
if %errorlevel% neq 0 ( echo  [ERROR] pip failed. & pause & exit /b 1 )

echo.
ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 (
    echo  [WARNING] ffmpeg not found.
    echo  Run this in a new CMD window:
    echo     winget install --id Gyan.FFmpeg
    echo  Then re-run install.bat to confirm.
) else (
    echo  [OK] ffmpeg found.
)

echo.
echo  =====================================================
echo    Done!  Double-click run.bat to start the tool.
echo  =====================================================
echo.
pause
