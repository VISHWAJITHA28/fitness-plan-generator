from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

# Add CORS headers manually
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

# Database setup
DB_PATH = os.path.join(os.path.dirname(__file__), 'fitness.db')

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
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
    """)
    
    # Meals table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meals (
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
    """)
    
    # Weight log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weight_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            weight REAL NOT NULL,
            date TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    
    # Workouts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            exercise_name TEXT NOT NULL,
            duration_minutes INTEGER,
            calories_burned INTEGER,
            workout_date TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Workout Recommendation Logic
def recommend_workout(age, condition, goal):
    """Generate personalized workout recommendations"""
    workouts = []
    
    if condition and condition.lower() in ["arthritis", "joint pain"]:
        workouts = [
            {"name": "Swimming", "duration": 30, "calories": 200, "intensity": "Low"},
            {"name": "Yoga", "duration": 45, "calories": 150, "intensity": "Low"},
            {"name": "Water Aerobics", "duration": 30, "calories": 180, "intensity": "Low"},
            {"name": "Pilates", "duration": 40, "calories": 170, "intensity": "Low"},
            {"name": "Tai Chi", "duration": 30, "calories": 120, "intensity": "Low"}
        ]
    elif condition and condition.lower() in ["asthma", "breathing issues"]:
        workouts = [
            {"name": "Walking", "duration": 30, "calories": 150, "intensity": "Low"},
            {"name": "Swimming", "duration": 25, "calories": 180, "intensity": "Low"},
            {"name": "Cycling (Light)", "duration": 30, "calories": 200, "intensity": "Low"},
            {"name": "Yoga", "duration": 40, "calories": 140, "intensity": "Low"},
            {"name": "Stretching", "duration": 20, "calories": 80, "intensity": "Low"}
        ]
    elif condition and condition.lower() in ["diabetes", "blood sugar"]:
        workouts = [
            {"name": "Brisk Walking", "duration": 40, "calories": 200, "intensity": "Medium"},
            {"name": "Cycling", "duration": 30, "calories": 250, "intensity": "Medium"},
            {"name": "Strength Training", "duration": 30, "calories": 220, "intensity": "Medium"},
            {"name": "Swimming", "duration": 30, "calories": 230, "intensity": "Medium"},
            {"name": "Dancing", "duration": 30, "calories": 210, "intensity": "Medium"}
        ]
    elif goal and "lose weight" in goal.lower():
        workouts = [
            {"name": "HIIT Training", "duration": 30, "calories": 400, "intensity": "High"},
            {"name": "Running", "duration": 30, "calories": 350, "intensity": "High"},
            {"name": "Jump Rope", "duration": 20, "calories": 300, "intensity": "High"},
            {"name": "Cycling", "duration": 45, "calories": 380, "intensity": "Medium"},
            {"name": "Swimming", "duration": 40, "calories": 320, "intensity": "Medium"}
        ]
    elif goal and "muscle" in goal.lower():
        workouts = [
            {"name": "Weight Training", "duration": 60, "calories": 280, "intensity": "High"},
            {"name": "Bench Press", "duration": 45, "calories": 250, "intensity": "High"},
            {"name": "Squats", "duration": 40, "calories": 260, "intensity": "High"},
            {"name": "Deadlifts", "duration": 40, "calories": 270, "intensity": "High"},
            {"name": "Pull-ups", "duration": 30, "calories": 200, "intensity": "High"}
        ]
    else:
        workouts = [
            {"name": "Jogging", "duration": 30, "calories": 250, "intensity": "Medium"},
            {"name": "Bodyweight Exercises", "duration": 30, "calories": 200, "intensity": "Medium"},
            {"name": "Cycling", "duration": 30, "calories": 240, "intensity": "Medium"},
            {"name": "Swimming", "duration": 30, "calories": 260, "intensity": "Medium"},
            {"name": "Yoga", "duration": 45, "calories": 150, "intensity": "Low"}
        ]
    
    return workouts

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "Fitness API is running"})

@app.route('/api/user/create', methods=['POST'])
def create_user():
    """Create a new user profile"""
    data = request.json
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO users (username, age, gender, height, weight, goal, condition)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get('username'),
            data.get('age'),
            data.get('gender'),
            data.get('height'),
            data.get('weight'),
            data.get('goal'),
            data.get('condition', '')
        ))
        
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        
        return jsonify({
            "success": True,
            "user_id": user_id,
            "message": "User profile created successfully"
        })
    except sqlite3.IntegrityError:
        return jsonify({
            "success": False,
            "message": "Username already exists"
        }), 400
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route('/api/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user profile"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return jsonify({
            "id": user[0],
            "username": user[1],
            "age": user[2],
            "gender": user[3],
            "height": user[4],
            "weight": user[5],
            "goal": user[6],
            "condition": user[7],
            "created_at": user[8]
        })
    else:
        return jsonify({"error": "User not found"}), 404

@app.route('/api/recommendations', methods=['POST'])
def get_recommendations():
    """Get personalized workout recommendations"""
    data = request.json
    
    age = data.get('age', 25)
    condition = data.get('condition', '')
    goal = data.get('goal', 'Maintain Fitness')
    
    workout_plan = recommend_workout(age, condition, goal)
    
    return jsonify({
        "success": True,
        "workout_plan": workout_plan,
        "message": "Personalized workout plan generated!"
    })

@app.route('/api/meal/log', methods=['POST'])
def log_meal():
    """Log a meal"""
    data = request.json
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO meals (user_id, food, calories, protein, carbs, fats, meal_type)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get('user_id', 1),
            data['food'],
            data.get('calories', 0),
            data.get('protein', 0),
            data.get('carbs', 0),
            data.get('fats', 0),
            data.get('meal_type', 'Snack')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            "success": True,
            "message": "Meal logged successfully!"
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route('/api/meal/history/<int:user_id>', methods=['GET'])
def get_meals(user_id):
    """Get meal history for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT id, food, calories, protein, carbs, fats, meal_type, logged_at
        FROM meals 
        WHERE user_id = ?
        ORDER BY logged_at DESC
        LIMIT 50
    """, (user_id,))
    
    meals = cursor.fetchall()
    conn.close()
    
    meals_list = []
    for meal in meals:
        meals_list.append({
            "id": meal[0],
            "food": meal[1],
            "calories": meal[2],
            "protein": meal[3],
            "carbs": meal[4],
            "fats": meal[5],
            "meal_type": meal[6],
            "logged_at": meal[7]
        })
    
    return jsonify({
        "success": True,
        "meals": meals_list
    })

@app.route('/api/meal/stats/<int:user_id>', methods=['GET'])
def get_meal_stats(user_id):
    """Get nutrition statistics"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            SUM(calories) as total_calories,
            SUM(protein) as total_protein,
            SUM(carbs) as total_carbs,
            SUM(fats) as total_fats,
            COUNT(*) as meal_count
        FROM meals 
        WHERE user_id = ? AND DATE(logged_at) = DATE('now')
    """, (user_id,))
    
    stats = cursor.fetchone()
    conn.close()
    
    return jsonify({
        "success": True,
        "today": {
            "calories": stats[0] or 0,
            "protein": stats[1] or 0,
            "carbs": stats[2] or 0,
            "fats": stats[3] or 0,
            "meals": stats[4] or 0
        }
    })

@app.route('/api/weight/log', methods=['POST'])
def log_weight():
    """Log weight entry"""
    data = request.json
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO weight_log (user_id, weight, date)
            VALUES (?, ?, ?)
        """, (
            data.get('user_id', 1),
            data['weight'],
            data.get('date', datetime.now().strftime("%Y-%m-%d"))
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            "success": True,
            "message": "Weight logged successfully!"
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route('/api/weight/history/<int:user_id>', methods=['GET'])
def get_weight_history(user_id):
    """Get weight history"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT date, weight 
        FROM weight_log 
        WHERE user_id = ?
        ORDER BY date DESC
        LIMIT 30
    """, (user_id,))
    
    data = cursor.fetchall()
    conn.close()
    
    weight_data = []
    for entry in data:
        weight_data.append({
            "date": entry[0],
            "weight": entry[1]
        })
    
    return jsonify({
        "success": True,
        "weight_data": weight_data
    })

@app.route('/api/workout/log', methods=['POST'])
def log_workout():
    """Log a workout"""
    data = request.json
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO workouts (user_id, exercise_name, duration_minutes, calories_burned, workout_date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            data.get('user_id', 1),
            data['exercise_name'],
            data.get('duration_minutes', 0),
            data.get('calories_burned', 0),
            data.get('workout_date', datetime.now().strftime("%Y-%m-%d"))
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            "success": True,
            "message": "Workout logged successfully!"
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route('/api/workout/history/<int:user_id>', methods=['GET'])
def get_workout_history(user_id):
    """Get workout history"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT exercise_name, duration_minutes, calories_burned, workout_date
        FROM workouts 
        WHERE user_id = ?
        ORDER BY workout_date DESC
        LIMIT 20
    """, (user_id,))
    
    workouts = cursor.fetchall()
    conn.close()
    
    workout_list = []
    for workout in workouts:
        workout_list.append({
            "exercise": workout[0],
            "duration": workout[1],
            "calories": workout[2],
            "date": workout[3]
        })
    
    return jsonify({
        "success": True,
        "workouts": workout_list
    })

@app.route('/api/dashboard/<int:user_id>', methods=['GET'])
def get_dashboard(user_id):
    """Get dashboard data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get today's meal stats
    cursor.execute("""
        SELECT 
            SUM(calories) as total_calories,
            SUM(protein) as total_protein,
            COUNT(*) as meal_count
        FROM meals 
        WHERE user_id = ? AND DATE(logged_at) = DATE('now')
    """, (user_id,))
    meal_stats = cursor.fetchone()
    
    # Get this week's workout stats
    cursor.execute("""
        SELECT 
            COUNT(*) as workout_count,
            SUM(duration_minutes) as total_duration,
            SUM(calories_burned) as total_calories
        FROM workouts 
        WHERE user_id = ? AND DATE(workout_date) >= DATE('now', '-7 days')
    """, (user_id,))
    workout_stats = cursor.fetchone()
    
    # Get latest weight
    cursor.execute("""
        SELECT weight 
        FROM weight_log 
        WHERE user_id = ?
        ORDER BY date DESC
        LIMIT 1
    """, (user_id,))
    latest_weight = cursor.fetchone()
    
    conn.close()
    
    return jsonify({
        "success": True,
        "today_calories": meal_stats[0] or 0,
        "today_protein": meal_stats[1] or 0,
        "today_meals": meal_stats[2] or 0,
        "week_workouts": workout_stats[0] or 0,
        "week_duration": workout_stats[1] or 0,
        "week_calories_burned": workout_stats[2] or 0,
        "current_weight": latest_weight[0] if latest_weight else None
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
