@echo off
echo ========================================
echo  Strafe Listener - Dependency Checker
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not installed!
    echo pip should come with Python. Try reinstalling Python.
    pause
    exit /b 1
)

echo [OK] pip is installed
pip --version
echo.

REM Install/update the keyboard library
echo Installing/updating keyboard library...
pip install --upgrade keyboard==0.13.5
if errorlevel 1 (
    echo [ERROR] Failed to install keyboard library!
    echo You may need to run this as administrator.
    pause
    exit /b 1
)

echo.
echo ========================================
echo  All dependencies are ready!
echo ========================================
echo.
pause

