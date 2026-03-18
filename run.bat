@echo off
title Stripchat Video Downloader v2.0
color 0B
python "%~dp0stripchat_dl.py"
if %errorlevel% neq 0 (
    echo.
    echo  [ERROR] Something went wrong. Make sure you ran install.bat first.
    pause
)
