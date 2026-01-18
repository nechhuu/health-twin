#!/bin/bash

echo "Starting Trauma Digital Twin..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo ""
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""

# Check for .env file
if [ ! -f ".env" ]; then
    echo "WARNING: .env file not found!"
    echo "Please create a .env file with your API keys."
    echo "See .env.example for reference."
    echo ""
    exit 1
fi

# Start the application
echo "Starting server at http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo ""
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
