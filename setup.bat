@echo off
echo ===================================================
echo   PC Automation Control - Setup and Launcher
echo ===================================================

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH.
    pause
    exit /b
)

:: Create Virtual Environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

:: Activate Virtual Environment and Install Dependencies
echo Installing requirements...
call venv\Scripts\activate
pip install -r requirements.txt

:: Run the Application
echo Launching Application...
python main.py

pause
