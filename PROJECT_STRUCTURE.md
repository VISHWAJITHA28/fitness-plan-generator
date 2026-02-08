# 🏋️ Fitness Plan Generator - Project Structure

## 📁 Directory Structure

```
fitness_app/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── requirements.txt    # Python dependencies
│   ├── test_backend.py     # Backend test suite
│   └── fitness.db          # SQLite database (auto-created)
│
├── frontend/
│   └── index.html          # Single-page React application
│
├── README.md               # Project documentation
├── .gitignore             # Git ignore rules
├── start.sh               # Linux/Mac startup script
└── start.bat              # Windows startup script
```

## 🎯 File Descriptions

### Backend Files

**app.py** (Main Backend Application)
- Flask REST API with 15+ endpoints
- SQLite database integration
- Personalized workout recommendation engine
- CRUD operations for meals, workouts, and weight tracking
- Dashboard statistics aggregation
- CORS support for frontend integration

**requirements.txt**
- Flask 3.0+ - Web framework
- All dependencies automatically installed via pip

**test_backend.py**
- Automated test suite
- Validates database setup
- Tests all API endpoints
- Verifies workout recommendation logic

**fitness.db** (Auto-created)
- SQLite database with 4 tables:
  - users: User profiles and preferences
  - meals: Nutrition tracking
  - weight_log: Weight history
  - workouts: Exercise logging

### Frontend Files

**index.html**
- Complete single-page application
- Built with React 18
- Responsive CSS design
- Interactive dashboard
- Real-time API integration
- Chart.js for visualizations

### Configuration Files

**README.md**
- Complete project documentation
- Installation instructions
- Usage guide
- API documentation
- Feature descriptions

**start.sh / start.bat**
- One-click startup scripts
- Automatic dependency installation
- Cross-platform support

**.gitignore**
- Excludes databases, caches, and IDE files
- Standard Python and Node patterns

## 🔧 How Files Work Together

1. **Backend (app.py)** runs on port 5000 and provides REST API
2. **Frontend (index.html)** makes AJAX calls to the backend
3. **Database (fitness.db)** stores all user data persistently
4. **Startup scripts** make running the app easy with one command

## 📊 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    age INTEGER,
    gender TEXT,
    height REAL,
    weight REAL,
    goal TEXT,
    condition TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Meals Table
```sql
CREATE TABLE meals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    food TEXT NOT NULL,
    calories INTEGER,
    protein REAL,
    carbs REAL,
    fats REAL,
    meal_type TEXT,
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
)
```

### Weight Log Table
```sql
CREATE TABLE weight_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    weight REAL NOT NULL,
    date TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (id)
)
```

### Workouts Table
```sql
CREATE TABLE workouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    exercise_name TEXT NOT NULL,
    duration_minutes INTEGER,
    calories_burned INTEGER,
    workout_date TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (id)
)
```

## 🚀 Quick Start Commands

### Linux/Mac
```bash
chmod +x start.sh
./start.sh
```

### Windows
```cmd
start.bat
```

### Manual Start
```bash
# Terminal 1 - Backend
cd backend
python3 app.py

# Terminal 2 or Browser - Frontend
# Open frontend/index.html in your browser
```

## 📡 API Endpoints Reference

### Core Endpoints
- `GET /api/health` - Health check
- `POST /api/recommendations` - Get workout plan
- `GET /api/dashboard/<user_id>` - Dashboard stats

### User Management
- `POST /api/user/create` - Create profile
- `GET /api/user/<user_id>` - Get profile

### Workout Tracking
- `POST /api/workout/log` - Log workout
- `GET /api/workout/history/<user_id>` - Get history

### Meal Tracking
- `POST /api/meal/log` - Log meal
- `GET /api/meal/history/<user_id>` - Get history
- `GET /api/meal/stats/<user_id>` - Get nutrition stats

### Weight Tracking
- `POST /api/weight/log` - Log weight
- `GET /api/weight/history/<user_id>` - Get history

## 🎨 Frontend Features

### Dashboard Tab
- Today's calorie intake
- Today's protein intake
- Weekly workout count
- Total exercise minutes
- Current weight display

### Workouts Tab
- Personalized workout recommendations
- Click-to-log functionality
- Intensity badges (Low/Medium/High)
- Duration and calorie information

### Nutrition Tab
- Meal logging form
- Recent meals list
- Nutrition breakdown (calories, protein, carbs, fats)
- Meal type categorization

### Progress Tab
- Weight logging
- Weight history display
- Date-stamped entries

## 🔐 Security Notes

- Current version uses user_id = 1 for simplicity
- No authentication implemented (single-user app)
- For multi-user, add authentication middleware
- Database is local SQLite (no cloud sync)

## 🚧 Future Enhancement Ideas

1. User authentication system
2. Exercise video tutorials
3. Meal suggestions based on goals
4. Progress charts and graphs
5. Mobile app version
6. Social features (share progress)
7. Integration with fitness devices
8. AI-powered meal planning
9. Custom workout builder
10. Export data to PDF/Excel

## 📞 Support

- Check README.md for detailed documentation
- Run test_backend.py to verify installation
- All code is well-commented for easy understanding
- Open source - modify as needed!

---

**Built with ❤️ for fitness enthusiasts**
