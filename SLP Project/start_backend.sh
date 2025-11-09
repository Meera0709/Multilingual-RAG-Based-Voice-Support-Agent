#!/bin/bash
# Linux/Mac script to start the backend server

echo "========================================"
echo "Starting Backend API Server"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found!"
    echo "Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Navigate to backend directory
cd backend

echo "Starting FastAPI server on http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo ""

# Start backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

