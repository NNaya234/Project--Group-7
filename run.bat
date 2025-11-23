@echo off
REM Inventory Management System - Windows Run Script
REM This script starts the Streamlit application

setlocal enabledelayedexpansion

echo.
echo ====================================
echo  Inventory Management System
echo ====================================
echo.

REM Check if virtual environment exists
if exist ".venv\Scripts\python.exe" (
    echo [INFO] Virtual environment found.
    set PYTHON_EXE=.venv\Scripts\python.exe
    set STREAMLIT_EXE=.venv\Scripts\streamlit.exe
) else (
    echo [ERROR] Virtual environment not found.
    echo [INFO] Creating virtual environment...
    python -m venv .venv
    set PYTHON_EXE=.venv\Scripts\python.exe
    set STREAMLIT_EXE=.venv\Scripts\streamlit.exe
    
    echo [INFO] Installing dependencies...
    !PYTHON_EXE! -m pip install --only-binary :all: streamlit pandas pytest pytest-cov
)

REM Check if Streamlit is installed
!PYTHON_EXE! -c "import streamlit" >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Streamlit not found. Installing dependencies...
    !PYTHON_EXE! -m pip install --only-binary :all: streamlit pandas pytest pytest-cov
)

echo [INFO] Starting Inventory Management System...
echo [INFO] Opening http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the app without email prompt
set STREAMLIT_SERVER_HEADLESS=true
set STREAMLIT_CLIENT_SHOWERRORDETAILS=false
!STREAMLIT_EXE! run app.py --logger.level=error

pause
