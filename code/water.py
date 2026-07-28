"""
water.py - Water Intake Tracker Module for Personal Fitness & Yoga Tracker

This module provides the WaterTracker class to record daily hydration, calculate goal 
completion percentages, render progress metrics, and log data via DatabaseManager.

Demonstrates:
- Object-Oriented Programming (OOP)
- Math calculation & percentage normalization
- Communicative English progress alerts
"""

from typing import Dict, Any, List
from database import DatabaseManager


class WaterTracker:
    """
    Manages daily water consumption, progress tracking, and hydration advice.
    """

    DEFAULT_DAILY_GOAL_ML = 2500  # 2.5 Liters

    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def log_water(self, user_id: int, date_str: str, water_ml: int, daily_goal_ml: int = DEFAULT_DAILY_GOAL_ML) -> bool:
        """
        Logs water intake for a user on a given date.
        """
        return self.db.log_water_intake(
            user_id=user_id,
            date_str=date_str,
            water_ml=water_ml,
            daily_goal_ml=daily_goal_ml
        )

    def get_user_hydration_status(self, user_id: int, date_str: str, daily_goal_ml: int = DEFAULT_DAILY_GOAL_ML) -> Dict[str, Any]:
        """
        Retrieves hydration progress for a specific user and date.
        Computes total ml consumed, percentage achieved, remaining ml, and feedback.
        """
        logs = self.db.get_water_intake_by_user(user_id)
        today_logs = [l for l in logs if l['date'] == date_str]

        if today_logs:
            consumed_ml = today_logs[0]['water_ml']
            goal_ml = today_logs[0]['daily_goal_ml']
        else:
            consumed_ml = 0
            goal_ml = daily_goal_ml

        remaining_ml = max(0, goal_ml - consumed_ml)
        percentage = round(min(100.0, (consumed_ml / goal_ml) * 100.0), 1) if goal_ml > 0 else 0.0
        goal_achieved = consumed_ml >= goal_ml

        if goal_achieved:
            message = "Excellent! You have achieved your daily water intake goal! Stay refreshed."
            status_color = "#10B981"  # Green
        elif percentage >= 50:
            message = f"Good effort! You are at {percentage}% of your daily target. Keep drinking!"
            status_color = "#3B82F6"  # Blue
        else:
            message = f"Hydration alert: You need {remaining_ml} ml more to reach your goal today."
            status_color = "#F59E0B"  # Amber

        return {
            "date": date_str,
            "consumed_ml": consumed_ml,
            "goal_ml": goal_ml,
            "remaining_ml": remaining_ml,
            "percentage": percentage,
            "goal_achieved": goal_achieved,
            "message": message,
            "status_color": status_color
        }

    def get_history(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Returns full water intake log history for a user.
        """
        return self.db.get_water_intake_by_user(user_id)
