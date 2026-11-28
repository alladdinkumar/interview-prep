@echo off
rem Interview prep planner: one click. Pulls from GitHub, serves http://127.0.0.1:8766,
rem opens it in the browser, and pushes your ticks after each save.
rem If the planner is already running, it just opens the page.
title Interview Prep Planner
cd /d "%~dp0"

curl -s -o nul --max-time 2 http://127.0.0.1:8766/api/schedule
if %errorlevel%==0 (
    start "" http://127.0.0.1:8766/
    exit /b
)

where python >nul 2>nul
if errorlevel 1 (
    echo Python was not found. Install Python 3 from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Starting the planner. Keep this window open while you study; close it to stop.
python webapp\server.py
pause
