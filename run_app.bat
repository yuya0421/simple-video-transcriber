@echo off
cd /d "%~dp0"
echo Starting Transcribe Tool...
python gui_app.py
if %errorlevel% neq 0 (
    echo.
    echo Error occurred. Press key to exit.
    pause >nul
)
