#!/bin/bash

echo "🏋️ Starting Fitness Plan Generator..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3 first."
    exit 1
fi

# Install backend dependencies
echo "📦 Installing backend dependencies..."
cd backend
pip3 install -r requirements.txt --break-system-packages 2>/dev/null || pip3 install -r requirements.txt
cd ..

echo ""
echo "✅ Dependencies installed!"
echo ""
echo "🚀 Starting Flask backend on http://localhost:5000"
echo "🌐 Open frontend/index.html in your browser to use the app"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the Flask backend
cd backend
python3 app.py
