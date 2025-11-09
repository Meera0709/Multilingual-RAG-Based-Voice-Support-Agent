#!/bin/bash
# Linux/Mac script to start the frontend

echo "========================================"
echo "Starting Frontend (Streamlit)"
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

# Navigate to frontend directory
cd frontend

echo "Starting Streamlit on http://localhost:8501"
echo "The app will open in your browser automatically"
echo "Press Ctrl+C to stop the server"
echo ""

# Start frontend
streamlit run app.py --server.port 8501

