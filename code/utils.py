"""
utils.py - Utility Module for Personal Fitness & Yoga Tracker

This module provides essential helper functions, formatting utilities, validation tools,
and communicative English phrasing engines used across the application.

Demonstrates:
- Functions with docstrings & type hinting
- Datetime processing
- Communicative English integration (polite, professional UI messaging)
- Input validation (email, phone, numerical parameters)
"""

import re
from datetime import datetime, date


def format_date_str(date_obj=None) -> str:
    """
    Formats a datetime or date object into a clean YYYY-MM-DD string.
    If no object is provided, returns current date string.
    """
    if date_obj is None:
        date_obj = date.today()
    if isinstance(date_obj, (datetime, date)):
        return date_obj.strftime("%Y-%m-%d")
    return str(date_obj)


def validate_email(email: str) -> bool:
    """
    Validates email format using regex matching.
    """
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(pattern, email.strip()))


def validate_phone(phone: str) -> bool:
    """
    Validates phone number allowing optional leading + and digits.
    """
    pattern = r"^\+?[0-9]{7,15}$"
    return bool(re.match(pattern, phone.strip().replace(" ", "")))


def get_communicative_greeting(name: str = "User") -> str:
    """
    Generates a professional, encouraging communicative English greeting based on time of day.
    """
    current_hour = datetime.now().hour
    if current_hour < 12:
        time_greeting = "Good Morning"
    elif current_hour < 17:
        time_greeting = "Good Afternoon"
    else:
        time_greeting = "Good Evening"

    return f"{time_greeting}, {name}! Welcome to your Personal Fitness & Yoga Tracker."


def get_health_affirmation(metric_type: str, score: float = 0.0) -> str:
    """
    Returns polite, uplifting health status affirmations adhering to Communicative English standards.
    """
    affirmations = {
        "registration": "Registration Successful! We are delighted to assist you on your wellness journey.",
        "bmi_normal": "Your BMI is within the healthy range. Excellent effort maintaining balanced health!",
        "bmi_underweight": "Your BMI indicates you are underweight. Consider nutrient-rich foods and strength exercises.",
        "bmi_overweight": "Your BMI indicates you are overweight. Consistent daily activity and hydration will help!",
        "bmi_obese": "Your BMI indicates obesity. We recommend consulting a health professional and beginning low-impact exercises.",
        "water_goal_met": "Congratulations! You have met your daily hydration goal. Keep yourself hydrated!",
        "water_goal_pending": "Stay hydrated! You are making steady progress toward your daily water goal.",
        "workout_logged": "Workout session recorded successfully! Great dedication to your daily physical activity.",
        "yoga_completed": "Namaste! Yoga practice session completed. Rest and feel the inner peace."
    }
    return affirmations.get(metric_type, "Stay active, stay positive, and embrace a healthy lifestyle!")


def calculate_health_score(bmi_category: str, water_pct: float, exercise_mins: int) -> int:
    """
    Calculates an aggregate daily Health Score (0-100) based on BMI, hydration, and activity level.
    Demonstrates weighted arithmetic logic and conditional scoring.
    """
    score = 0
    
    # BMI scoring (max 30 points)
    if bmi_category == "Normal Weight":
        score += 30
    elif bmi_category in ["Underweight", "Overweight"]:
        score += 20
    else:
        score += 10
        
    # Water scoring (max 35 points)
    water_score = min(35, int((water_pct / 100.0) * 35))
    score += water_score
    
    # Exercise scoring (max 35 points based on 45 mins daily benchmark)
    exercise_score = min(35, int((exercise_mins / 45.0) * 35))
    score += exercise_score
    
    return min(100, score)
