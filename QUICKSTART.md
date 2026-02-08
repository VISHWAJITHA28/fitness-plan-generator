# 🚀 Quick Start Guide

## Installation (One-Time Setup)

### Option 1: Automated (Recommended)

**On Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**On Windows:**
```cmd
start.bat
```

### Option 2: Manual Setup

1. **Install Backend:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Start Backend:**
   ```bash
   python app.py
   ```
   Backend runs at: `http://localhost:5000`

3. **Open Frontend:**
   - Simply open `frontend/index.html` in your web browser
   - Or use: `python -m http.server 8000` in frontend folder

## ✅ Verify Installation

Run the test suite:
```bash
cd backend
python test_backend.py
```

You should see all green checkmarks ✅

## 🎯 Using the App

### Step 1: Set Your Profile
1. Fill in your details in the left sidebar:
   - Age, Gender, Height, Weight
   - Fitness Goal (Lose Weight, Gain Muscle, etc.)
   - Health Conditions (optional)
2. Click "Generate Workout Plan"

### Step 2: View Your Dashboard
- Click the "📊 Dashboard" tab
- See your daily and weekly stats
- Monitor calories, protein, and workouts

### Step 3: Track Workouts
1. Click "🏋️ Workouts" tab
2. Click on any workout card to log it
3. Your stats update automatically!

### Step 4: Log Your Meals
1. Click "🍎 Nutrition" tab
2. Fill in the meal form:
   - Food name
   - Meal type (Breakfast/Lunch/Dinner/Snack)
   - Calories and macros
3. Click "Log Meal"
4. View your recent meals below

### Step 5: Track Your Progress
1. Click "📈 Progress" tab
2. Enter your current weight
3. Click "Log Weight"
4. View weight history over time

## 🎨 Features at a Glance

✨ **Smart Recommendations**
- Personalized workouts based on your profile
- Adapted for health conditions
- Goal-oriented plans

📊 **Real-time Dashboard**
- Today's nutrition stats
- Weekly workout summary
- Current weight tracking

🏃 **Easy Workout Logging**
- Click any workout to log it
- Automatic calorie calculation
- Duration tracking

🍽️ **Nutrition Tracking**
- Log all meals and snacks
- Track macros (protein, carbs, fats)
- View meal history

📈 **Progress Monitoring**
- Weight tracking over time
- Historical data view
- Date-stamped entries

## 🔧 Troubleshooting

### Backend won't start?
- Make sure Python 3 is installed: `python3 --version`
- Check if port 5000 is available
- Run the test script: `python test_backend.py`

### Frontend not connecting?
- Ensure backend is running on port 5000
- Check browser console for errors (F12)
- Make sure you opened index.html (not just viewing file)

### Database errors?
- Delete `fitness.db` and restart
- Database recreates automatically
- Check file permissions

### API errors?
- Verify backend is running: visit `http://localhost:5000/api/health`
- Should return: `{"status": "healthy", "message": "Fitness API is running"}`

## 💡 Tips for Best Results

1. **Log consistently** - Track meals and workouts daily for accurate stats
2. **Set realistic goals** - Start with achievable targets
3. **Use health conditions** - Get safer workout recommendations
4. **Check dashboard daily** - Stay motivated with progress visualization
5. **Update weight weekly** - Track your progress over time

## 📱 Browser Compatibility

✅ **Fully Supported:**
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)

⚠️ **Partial Support:**
- Internet Explorer (may have issues)
- Older browsers (missing features)

## 🆘 Getting Help

1. Check `README.md` for detailed documentation
2. Review `PROJECT_STRUCTURE.md` for technical details
3. Run `python test_backend.py` to diagnose issues
4. Check browser console (F12) for frontend errors
5. Review Flask logs in terminal for backend errors

## 🎉 You're Ready!

Start your fitness journey today:
1. ✅ Backend running on port 5000
2. ✅ Frontend open in browser
3. ✅ Profile configured
4. ✅ First workout logged

**Happy exercising! 💪🏃‍♂️🥗**
