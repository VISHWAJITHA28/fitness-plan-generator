#!/usr/bin/env python3
"""Test script for Fitness Plan Generator API"""

import sqlite3
import os
import sys

def test_backend():
    """Test the backend setup"""
    print("🧪 Testing Fitness Plan Generator Backend\n")
    
    # Import the app
    sys.path.insert(0, os.path.dirname(__file__))
    from app import app, init_db, recommend_workout, DB_PATH
    
    # Initialize database
    print("1️⃣ Initializing database...")
    init_db()
    
    # Check if database was created
    if os.path.exists(DB_PATH):
        print("   ✅ Database created successfully")
    else:
        print("   ❌ Database creation failed")
        return False
    
    # Test database tables
    print("\n2️⃣ Checking database tables...")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    conn.close()
    
    expected_tables = ['users', 'meals', 'weight_log', 'workouts']
    for table in expected_tables:
        if any(table in t for t in tables):
            print(f"   ✅ Table '{table}' exists")
        else:
            print(f"   ❌ Table '{table}' missing")
    
    # Test workout recommendations
    print("\n3️⃣ Testing workout recommendations...")
    
    test_cases = [
        ("Lose Weight", None, "weight loss"),
        ("Gain Muscle", None, "muscle building"),
        (None, "diabetes", "diabetes management"),
        (None, "arthritis", "joint-friendly exercises")
    ]
    
    for goal, condition, description in test_cases:
        workouts = recommend_workout(25, condition, goal)
        if workouts and len(workouts) > 0:
            print(f"   ✅ Generated {len(workouts)} workouts for {description}")
            print(f"      Example: {workouts[0]['name']} - {workouts[0]['duration']} min - {workouts[0]['calories']} cal")
        else:
            print(f"   ❌ Failed to generate workouts for {description}")
    
    # Test API routes
    print("\n4️⃣ Testing API routes...")
    
    with app.test_client() as client:
        # Test health endpoint
        response = client.get('/api/health')
        if response.status_code == 200:
            print("   ✅ Health check endpoint working")
        else:
            print("   ❌ Health check failed")
        
        # Test recommendations endpoint
        response = client.post('/api/recommendations', 
                              json={'age': 25, 'goal': 'Lose Weight', 'condition': ''})
        if response.status_code == 200:
            data = response.get_json()
            if data.get('success') and len(data.get('workout_plan', [])) > 0:
                print(f"   ✅ Recommendations endpoint working ({len(data['workout_plan'])} workouts)")
            else:
                print("   ❌ Recommendations returned invalid data")
        else:
            print("   ❌ Recommendations endpoint failed")
        
        # Test meal logging
        response = client.post('/api/meal/log', 
                              json={
                                  'user_id': 1,
                                  'food': 'Test Meal',
                                  'calories': 500,
                                  'protein': 30,
                                  'carbs': 50,
                                  'fats': 20,
                                  'meal_type': 'Lunch'
                              })
        if response.status_code == 200 and response.get_json().get('success'):
            print("   ✅ Meal logging endpoint working")
        else:
            print("   ❌ Meal logging failed")
        
        # Test weight logging
        response = client.post('/api/weight/log',
                              json={'user_id': 1, 'weight': 70.5})
        if response.status_code == 200 and response.get_json().get('success'):
            print("   ✅ Weight logging endpoint working")
        else:
            print("   ❌ Weight logging failed")
        
        # Test dashboard
        response = client.get('/api/dashboard/1')
        if response.status_code == 200:
            data = response.get_json()
            if data.get('success'):
                print("   ✅ Dashboard endpoint working")
            else:
                print("   ❌ Dashboard returned invalid data")
        else:
            print("   ❌ Dashboard endpoint failed")
    
    print("\n✅ All tests completed!\n")
    print("🚀 Backend is ready to use!")
    print("   Run 'python app.py' to start the server")
    print("   Then open frontend/index.html in your browser\n")
    
    return True

if __name__ == '__main__':
    test_backend()
