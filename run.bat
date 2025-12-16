@echo off
REM VisionAR Quick Start Script for Windows
REM This script activates the virtual environment and starts the Flask server

echo ========================================
echo VisionAR - Quick Start
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found!
    echo Please run: python -m venv venv
    echo Then run: venv\Scripts\activate
    echo Then run: pip install -r requirements.txt
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo Flask not found! Installing requirements...
    pip install -r requirements.txt
)

REM Start the application
echo.
echo Starting VisionAR...
echo.
python app.py

REM Deactivate on exit
deactivate
