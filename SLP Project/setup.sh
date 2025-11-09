#!/bin/bash
# Linux/Mac setup script for Multilingual AI Customer Support System

echo "========================================"
echo "Multilingual AI Customer Support Setup"
echo "========================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "[1/5] Checking Python installation..."
python3 --version

echo ""
echo "[2/5] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists, skipping creation"
else
    python3 -m venv venv
    echo "Virtual environment created successfully"
fi

echo ""
echo "[3/5] Activating virtual environment..."
source venv/bin/activate

echo ""
echo "[4/5] Upgrading pip..."
pip install --upgrade pip

echo ""
echo "[5/5] Installing required packages..."
echo "This may take several minutes, please be patient..."
pip install -r requirements.txt

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Review env_template.txt and create .env file if needed (optional)"
echo "2. Run ./start_backend.sh in one terminal"
echo "3. Run ./start_frontend.sh in another terminal"
echo "4. Open http://localhost:8501 in your browser"
echo ""
echo "For more information, see README.md"
echo ""

# Make scripts executable
chmod +x start_backend.sh
chmod +x start_frontend.sh

