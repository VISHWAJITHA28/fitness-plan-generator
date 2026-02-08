@echo off
echo 🏋️ Starting Fitness Plan Generator...
echo.

echo 📦 Installing backend dependencies...
cd backend
pip install -r requirements.txt
cd ..

echo.
echo ✅ Dependencies installed!
echo.
echo 🚀 Starting Flask backend on http://localhost:5000
echo 🌐 Open frontend/index.html in your browser to use the app
echo.
echo Press Ctrl+C to stop the server
echo.

cd backend
python app.py
