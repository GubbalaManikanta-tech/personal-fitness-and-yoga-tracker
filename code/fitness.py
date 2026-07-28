"""
fitness.py - Fitness Tracker Module for Personal Fitness & Yoga Tracker

This module provides the FitnessTracker class to log physical exercises (Walking, 
Running, Cycling, Workout), calculate MET-based calorie expenditures, track sleep hours,
and aggregate fitness analytics.

Demonstrates:
- Object-Oriented Programming (OOP)
- Data dictionary structures & MET calculation constants
- Aggregation methods for analytics summaries
"""

from typing import Dict, List, Any
from database import DatabaseManager


class FitnessTracker:
    """
    Manages exercise logging, MET calorie estimation, and physical activity records.
    """

    # Metabolic Equivalent of Task (MET) values for activities
    MET_VALUES = {
        "Walking": 3.8,     # Moderate pace (~4.5 km/h)
        "Running": 9.8,     # Moderate pace (~9 km/h)
        "Cycling": 7.5,     # Moderate effort (~16 km/h)
        "Workout": 6.0      # Strength / Gym conditioning
    }

    def __init__(self, db_manager: DatabaseManager):
        """
        Initialize FitnessTracker with DatabaseManager instance.
        """
        self.db = db_manager

    @classmethod
    def estimate_calories(cls, activity_type: str, duration_mins: float, weight_kg: float = 70.0) -> float:
        """
        Estimates calories burned using standard MET formula:
        Calories = MET * Weight (kg) * Duration (hours)
        """
        met = cls.MET_VALUES.get(activity_type, 4.0)
        duration_hours = duration_mins / 60.0
        calories = met * weight_kg * duration_hours
        return round(calories, 1)

    def log_activity(self, user_id: int, date_str: str, activity_type: str, 
                     duration_mins: float, distance_km: float, calories: float, 
                     sleep_hours: float = 7.0, notes: str = "") -> bool:
        """
        Logs a user workout or physical activity into the database.
        """
        return self.db.add_activity(
            user_id=user_id,
            date_str=date_str,
            activity_type=activity_type,
            duration_mins=duration_mins,
            distance_km=distance_km,
            calories=calories,
            sleep_hours=sleep_hours,
            notes=notes
        )

    def get_user_summary(self, user_id: int) -> Dict[str, Any]:
        """
        Calculates aggregate statistics for a user's fitness history including
        total workouts, total calories, total distance, average sleep, and breakdown by activity type.
        """
        records = self.db.get_activities_by_user(user_id)
        
        if not records:
            return {
                "total_activities": 0,
                "total_calories": 0.0,
                "total_distance_km": 0.0,
                "total_duration_mins": 0.0,
                "avg_sleep_hours": 0.0,
                "activity_breakdown": {}
            }

        total_activities = len(records)
        total_calories = sum(r['calories_burned'] for r in records)
        total_distance = sum(r['distance_km'] for r in records)
        total_duration = sum(r['duration_minutes'] for r in records)
        avg_sleep = sum(r['sleep_hours'] for r in records) / total_activities if total_activities > 0 else 0.0

        breakdown = {}
        for r in records:
            atype = r['activity_type']
            breakdown[atype] = breakdown.get(atype, 0) + 1

        return {
            "total_activities": total_activities,
            "total_calories": round(total_calories, 1),
            "total_distance_km": round(total_distance, 1),
            "total_duration_mins": round(total_duration, 1),
            "avg_sleep_hours": round(avg_sleep, 1),
            "activity_breakdown": breakdown
        }
