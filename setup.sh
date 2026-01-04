#!/bin/bash

# Setup script for visualizeCSV project

set -e  # Exit on error

echo "🚀 Setting up visualizeCSV project..."
echo ""

# Check if python3-venv is available
if ! python3 -m venv --help > /dev/null 2>&1; then
    echo "❌ Error: python3-venv is not available."
    echo ""
    echo "Please install it using:"
    echo "  sudo apt install python3-venv"
    echo ""
    exit 1
fi

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To activate the virtual environment in the future, run:"
echo "  source venv/bin/activate"
echo ""
echo "Then you can run the visualization tool:"
echo "  python visualize_csv.py example_data.csv"
echo ""

