"""
database.py - Database Management Module for Personal Fitness & Yoga Tracker

This module provides the DatabaseManager class which encapsulates all SQLite database 
operations including table creation, CRUD (Create, Read, Update, Delete) operations, 
search queries, and connection handling.

Demonstrates:
- Object-Oriented Programming (OOP Class design)
- SQLite database interactions
- Parameterized SQL queries (preventing SQL injection)
- Exception handling (try-except-finally)
- Complete CRUD capabilities for all application data models
"""

import os
import sqlite3
from typing import List, Dict, Tuple, Optional, Any


class DatabaseManager:
    """
    Manages SQLite database connections and operations for the Personal Fitness & Yoga Tracker.
    """

    def __init__(self, db_path: str = "fitness.db"):
        """
        Initialize DatabaseManager with database file path and trigger table setup.
        """
        self.db_path = db_path
        self.create_tables()

    def get_connection(self) -> sqlite3.Connection:
        """
        Establishes and returns a database connection with dictionary-like row access.
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def create_tables(self) -> None:
        """
        Creates all required relational database tables if they do not already exist.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()

            # User Registration Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    gender TEXT NOT NULL,
                    height_cm REAL NOT NULL,
                    weight_kg REAL NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT NOT NULL,
                    fitness_goal TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Fitness Activity Log Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS fitness_activity (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    date TEXT NOT NULL,
                    activity_type TEXT NOT NULL,
                    duration_minutes REAL NOT NULL,
                    distance_km REAL DEFAULT 0.0,
                    calories_burned REAL NOT NULL,
                    sleep_hours REAL DEFAULT 7.0,
                    notes TEXT,
                    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                )
            """)

            # Daily Water Intake Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS water_intake (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    date TEXT NOT NULL,
                    water_ml INTEGER NOT NULL,
                    daily_goal_ml INTEGER DEFAULT 2500,
                    goal_achieved INTEGER DEFAULT 0,
                    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                )
            """)

            # Yoga Practice Log Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS yoga_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    date TEXT NOT NULL,
                    pose_name TEXT NOT NULL,
                    difficulty TEXT NOT NULL,
                    duration_minutes INTEGER NOT NULL,
                    notes TEXT,
                    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                )
            """)

            conn.commit()
        except sqlite3.Error as e:
            print(f"[Database Error] Table creation failed: {e}")
        finally:
            if conn:
                conn.close()

    # ==========================================
    # USER OPERATIONS (CREATE, READ, UPDATE, DELETE, SEARCH)
    # ==========================================

    def add_user(self, full_name: str, age: int, gender: str, height_cm: float, 
                 weight_kg: float, email: str, phone: str, fitness_goal: str) -> Optional[int]:
        """
        Inserts a new user record into the database. Returns new user_id on success.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO users (full_name, age, gender, height_cm, weight_kg, email, phone, fitness_goal)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (full_name, age, gender, height_cm, weight_kg, email, phone, fitness_goal))
            conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"[Database Error] Add user failed: {e}")
            return None
        finally:
            if conn:
                conn.close()

    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Retrieves a user profile by ID.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.Error as e:
            print(f"[Database Error] Fetch user failed: {e}")
            return None
        finally:
            if conn:
                conn.close()

    def get_all_users(self) -> List[Dict[str, Any]]:
        """
        Retrieves all registered user profiles.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users ORDER BY id DESC")
            rows = cursor.fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as e:
            print(f"[Database Error] Get all users failed: {e}")
            return []
        finally:
            if conn:
                conn.close()

    def update_user(self, user_id: int, full_name: str, age: int, gender: str, 
                    height_cm: float, weight_kg: float, phone: str, fitness_goal: str) -> bool:
        """
        Updates profile details for an existing user.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE users 
                SET full_name = ?, age = ?, gender = ?, height_cm = ?, weight_kg = ?, phone = ?, fitness_goal = ?
                WHERE id = ?
            """, (full_name, age, gender, height_cm, weight_kg, phone, fitness_goal, user_id))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"[Database Error] Update user failed: {e}")
            return False
        finally:
            if conn:
                conn.close()

    def delete_user(self, user_id: int) -> bool:
        """
        Deletes a user and their associated records.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"[Database Error] Delete user failed: {e}")
            return False
        finally:
            if conn:
                conn.close()

    def search_users(self, keyword: str) -> List[Dict[str, Any]]:
        """
        Searches users by name or email matching the keyword.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            query = f"%{keyword}%"
            cursor.execute("SELECT * FROM users WHERE full_name LIKE ? OR email LIKE ?", (query, query))
            rows = cursor.fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as e:
            print(f"[Database Error] Search users failed: {e}")
            return []
        finally:
            if conn:
                conn.close()

    # ==========================================
    # FITNESS ACTIVITY OPERATIONS
    # ==========================================

    def add_activity(self, user_id: int, date_str: str, activity_type: str, 
                     duration_mins: float, distance_km: float, calories: float, 
                     sleep_hours: float = 7.0, notes: str = "") -> bool:
        """
        Inserts a fitness activity log entry.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO fitness_activity 
                (user_id, date, activity_type, duration_minutes, distance_km, calories_burned, sleep_hours, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (user_id, date_str, activity_type, duration_mins, distance_km, calories, sleep_hours, notes))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"[Database Error] Add activity failed: {e}")
            return False
        finally:
            if conn:
                conn.close()

    def get_activities_by_user(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Retrieves all activity records for a user.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM fitness_activity WHERE user_id = ? ORDER BY date DESC", (user_id,))
            rows = cursor.fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as e:
            print(f"[Database Error] Fetch activities failed: {e}")
            return []
        finally:
            if conn:
                conn.close()

    def delete_activity(self, activity_id: int) -> bool:
        """
        Deletes an activity entry by ID.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM fitness_activity WHERE id = ?", (activity_id,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"[Database Error] Delete activity failed: {e}")
            return False
        finally:
            if conn:
                conn.close()

    # ==========================================
    # WATER INTAKE OPERATIONS
    # ==========================================

    def log_water_intake(self, user_id: int, date_str: str, water_ml: int, daily_goal_ml: int = 2500) -> bool:
        """
        Logs water intake for a specific date or updates existing record for that day.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check existing entry
            cursor.execute("SELECT id, water_ml FROM water_intake WHERE user_id = ? AND date = ?", (user_id, date_str))
            existing = cursor.fetchone()
            
            if existing:
                new_total = existing['water_ml'] + water_ml
                achieved = 1 if new_total >= daily_goal_ml else 0
                cursor.execute("""
                    UPDATE water_intake 
                    SET water_ml = ?, daily_goal_ml = ?, goal_achieved = ? 
                    WHERE id = ?
                """, (new_total, daily_goal_ml, achieved, existing['id']))
            else:
                achieved = 1 if water_ml >= daily_goal_ml else 0
                cursor.execute("""
                    INSERT INTO water_intake (user_id, date, water_ml, daily_goal_ml, goal_achieved)
                    VALUES (?, ?, ?, ?, ?)
                """, (user_id, date_str, water_ml, daily_goal_ml, achieved))
                
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"[Database Error] Log water failed: {e}")
            return False
        finally:
            if conn:
                conn.close()

    def get_water_intake_by_user(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Retrieves water intake records for a given user.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM water_intake WHERE user_id = ? ORDER BY date DESC", (user_id,))
            rows = cursor.fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as e:
            print(f"[Database Error] Fetch water logs failed: {e}")
            return []
        finally:
            if conn:
                conn.close()

    # ==========================================
    # YOGA LOG OPERATIONS
    # ==========================================

    def log_yoga_session(self, user_id: int, date_str: str, pose_name: str, 
                         difficulty: str, duration_mins: int, notes: str = "") -> bool:
        """
        Logs a yoga session practice record.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO yoga_logs (user_id, date, pose_name, difficulty, duration_minutes, notes)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (user_id, date_str, pose_name, difficulty, duration_mins, notes))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"[Database Error] Log yoga failed: {e}")
            return False
        finally:
            if conn:
                conn.close()

    def get_yoga_logs_by_user(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Retrieves all logged yoga practice sessions for a user.
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM yoga_logs WHERE user_id = ? ORDER BY date DESC", (user_id,))
            rows = cursor.fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as e:
            print(f"[Database Error] Fetch yoga logs failed: {e}")
            return []
        finally:
            if conn:
                conn.close()
