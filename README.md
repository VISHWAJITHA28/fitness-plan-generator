# 💪 Fitness Plan Generator

A complete, modern fitness tracking application with personalized workout plans, meal tracking, and progress monitoring.

## ✨ Features

- **Personalized Workout Plans** - Get customized workout recommendations based on age, health conditions, and fitness goals
- **Meal Tracking** - Log meals with detailed nutrition information (calories, protein, carbs, fats)
- **Weight Tracking** - Monitor your weight progress over time
- **Interactive Dashboard** - View your daily and weekly fitness statistics at a glance
- **Modern UI** - Beautiful, responsive design that works on all devices

## 🚀 Quick Start

### Backend Setup

1. Install Python dependencies:
```bash
cd backend
pip install -r requirements.txt
```

2. Start the Flask server:
```bash
python app.py
```

The API will run on `http://localhost:5000`

### Frontend Setup

1. Open the frontend:
```bash
cd frontend
```

2. Open `index.html` in your web browser, or use a simple HTTP server:
```bash
# Using Python
python -m http.server 8000

# Then visit http://localhost:8000
```

## 📱 How to Use

### 1. Set Your Profile
- Enter your age, gender, height, and weight in the sidebar
- Select your fitness goal (Lose Weight, Gain Muscle, Maintain Fitness)
- Add any health conditions if applicable
- Click "Generate Workout Plan"

### 2. View Dashboard
- See your daily calorie and protein intake
- Track weekly workout statistics
- Monitor your current weight

### 3. Log Workouts
- Navigate to the "Workouts" tab
- Click on any recommended workout to log it
- Track duration and calories burned

### 4. Track Nutrition
- Go to the "Nutrition" tab
- Log meals with nutrition details
- View your meal history and nutrient breakdown

### 5. Monitor Progress
- Visit the "Progress" tab
- Log your weight regularly
- View weight history over time

## 🛠️ Technology Stack

**Backend:**
- Flask (Python web framework)
- SQLite (Database)
- Flask-CORS (Cross-origin resource sharing)

**Frontend:**
- React (UI library)
- Chart.js (Data visualization)
- Modern CSS with gradients and animations

## 📊 API Endpoints

### Health
- `GET /api/health` - Check API status

### User
- `POST /api/user/create` - Create user profile
- `GET /api/user/<user_id>` - Get user profile

### Workouts
- `POST /api/recommendations` - Get workout recommendations
- `POST /api/workout/log` - Log a workout
- `GET /api/workout/history/<user_id>` - Get workout history

### Meals
- `POST /api/meal/log` - Log a meal
- `GET /api/meal/history/<user_id>` - Get meal history
- `GET /api/meal/stats/<user_id>` - Get nutrition statistics

### Weight
- `POST /api/weight/log` - Log weight
- `GET /api/weight/history/<user_id>` - Get weight history

### Dashboard
- `GET /api/dashboard/<user_id>` - Get dashboard statistics

## 🎯 Workout Recommendations

The app provides personalized workouts based on:

### Health Conditions
- **Arthritis/Joint Pain**: Low-impact exercises (Swimming, Yoga, Tai Chi)
- **Asthma**: Breathing-friendly workouts (Walking, Light Cycling)
- **Diabetes**: Blood sugar management exercises (Brisk Walking, Strength Training)

### Fitness Goals
- **Lose Weight**: High-calorie burning (HIIT, Running, Jump Rope)
- **Gain Muscle**: Strength-focused (Weight Training, Compound Movements)
- **Maintain Fitness**: Balanced routine (Jogging, Swimming, Yoga)

## 🔒 Database Schema

### Users Table
- id, username, age, gender, height, weight, goal, condition, created_at

### Meals Table
- id, user_id, food, calories, protein, carbs, fats, meal_type, logged_at

### Weight Log Table
- id, user_id, weight, date

### Workouts Table
- id, user_id, exercise_name, duration_minutes, calories_burned, workout_date

## 🎨 UI Features

- **Gradient Backgrounds** - Modern purple gradient design
- **Interactive Cards** - Hover effects and smooth transitions
- **Responsive Grid** - Adapts to all screen sizes
- **Real-time Updates** - Instant feedback on all actions
- **Color-coded Intensity** - Visual indicators for workout difficulty
- **Statistics Dashboard** - Quick overview of your fitness journey

## 🔧 Customization

You can customize:
- Color scheme in the CSS
- Workout recommendations in `app.py`
- Dashboard metrics
- Nutrition tracking fields

## 📝 Notes

- Default user ID is set to 1
- All times are stored in local timezone
- The database is created automatically on first run
- Meal types: Breakfast, Lunch, Dinner, Snack
- Workout intensities: Low, Medium, High

## 🤝 Contributing

Feel free to fork this project and add your own features!

## 📄 License

Open source - use as you wish!

---

**Enjoy your fitness journey! 💪🏃‍♂️🥗**
