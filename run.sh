#!/bin/bash

# Inventory Management System - macOS/Linux Run Script
# This script starts the Streamlit application

echo ""
echo "===================================="
echo " Inventory Management System"
echo "===================================="
echo ""

# Check if virtual environment exists
if [ -f ".venv/bin/python" ]; then
    echo "[INFO] Virtual environment found."
    PYTHON_EXE=".venv/bin/python"
    STREAMLIT_EXE=".venv/bin/streamlit"
else
    echo "[INFO] Creating virtual environment..."
    python3 -m venv .venv
    PYTHON_EXE=".venv/bin/python"
    STREAMLIT_EXE=".venv/bin/streamlit"
    
    echo "[INFO] Installing dependencies..."
    $PYTHON_EXE -m pip install --only-binary :all: streamlit pandas pytest pytest-cov
fi

# Check if Streamlit is installed
$PYTHON_EXE -c "import streamlit" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "[WARNING] Streamlit not found. Installing dependencies..."
    $PYTHON_EXE -m pip install --only-binary :all: streamlit pandas pytest pytest-cov
fi

echo "[INFO] Starting Inventory Management System..."
echo "[INFO] Opening http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the app without email prompt
export STREAMLIT_SERVER_HEADLESS=true
export STREAMLIT_CLIENT_SHOWERRORDETAILS=false
$STREAMLIT_EXE run app.py --logger.level=error
