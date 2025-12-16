#!/bin/bash
# VisionAR Quick Start Script for macOS/Linux
# This script activates the virtual environment and starts the Flask server

echo "========================================"
echo "VisionAR - Quick Start"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -f "venv/bin/activate" ]; then
    echo "Virtual environment not found!"
    echo "Please run: python3 -m venv venv"
    echo "Then run: source venv/bin/activate"
    echo "Then run: pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
python -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Flask not found! Installing requirements..."
    pip install -r requirements.txt
fi

# Start the application
echo ""
echo "Starting VisionAR..."
echo ""
python app.py

# Deactivate on exit
deactivate
