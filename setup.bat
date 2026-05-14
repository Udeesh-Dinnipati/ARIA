@echo off
REM ============================================================
REM ARIA Installation Script for Windows
REM Automated setup for ARIA Virtual Assistant
REM ============================================================

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║                                                        ║
echo ║     ARIA - Augmented Response ^& Intelligent           ║
echo ║           Automation Setup Script                      ║
echo ║                                                        ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python not found!
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Found %PYTHON_VERSION%
echo.

REM Create virtual environment
echo [2/5] Creating virtual environment...
if not exist "aria_env" (
    python -m venv aria_env
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)
echo.

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call aria_env\Scripts\activate.bat
if errorlevel 1 (
    echo ✗ Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment activated
echo.

REM Upgrade pip
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1
echo ✓ Pip upgraded
echo.

REM Install dependencies
echo [5/5] Installing dependencies...
echo Installing packages from requirements.txt...
pip install -r requirements.txt

if errorlevel 1 (
    echo ✗ Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ All dependencies installed successfully
echo.

REM Create necessary directories
if not exist "screenshots" mkdir screenshots
if not exist "logs" mkdir logs
if not exist "assets" mkdir assets
echo ✓ Directories created/verified
echo.

REM Test imports
echo [Verification] Testing Python imports...
python -c "import speech_recognition; print('  ✓ SpeechRecognition')" 2>nul || echo "  ✗ SpeechRecognition failed"
python -c "import pyttsx3; print('  ✓ pyttsx3')" 2>nul || echo "  ✗ pyttsx3 failed"
python -c "import pyautogui; print('  ✓ pyautogui')" 2>nul || echo "  ✗ pyautogui failed"
python -c "import psutil; print('  ✓ psutil')" 2>nul || echo "  ✗ psutil failed"
echo.

REM Display completion message
echo ╔════════════════════════════════════════════════════════╗
echo ║           Installation Complete! 🎉                    ║
echo ╚════════════════════════════════════════════════════════╝
echo.

echo To run ARIA, use one of these commands:
echo.
echo   Voice Mode (with microphone):
echo   python main.py
echo.
echo   Manual Input Mode (no microphone needed):
echo   python main.py --manual
echo.
echo   Help:
echo   python main.py --help
echo.

REM Optional: Ask user if they want to run ARIA now
setlocal enabledelayedexpansion
set /p "run_now=Would you like to run ARIA now? (y/n): "
if /i "!run_now!"=="y" (
    echo.
    echo Starting ARIA in manual mode...
    echo.
    python main.py --manual
) else (
    echo.
    echo Setup complete! Run ARIA anytime with: python main.py
    echo.
    pause
)

endlocal
