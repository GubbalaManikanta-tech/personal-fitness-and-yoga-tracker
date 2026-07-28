# Methodology & System Architecture

This document details the software development lifecycle, architectural framework, database ER schema, and algorithmic models implemented in the **Personal Fitness & Yoga Tracker**.

---

## 1. System Architecture Framework

The application utilizes a modular three-tier architecture:

```
+-------------------------------------------------------------------+
|                        PRESENTATION LAYER                         |
|  Streamlit Framework (app.py), Custom CSS, Plotly & Matplotlib    |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                       BUSINESS LOGIC LAYER                        |
|  - BMICalculator (bmi.py)        - WaterTracker (water.py)        |
|  - FitnessTracker (fitness.py)  - AIYogaRecommender (ai_rec.py)   |
|  - YogaLibrary (yoga.py)        - ReportGenerator (report.py)     |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                         DATA ACCESS LAYER                         |
|  DatabaseManager (database.py) <---> SQLite Database (fitness.db) |
+-------------------------------------------------------------------+
```

---

## 2. Database Design & Entity-Relationship (ER) Schema

The SQLite database (`fitness.db`) maintains four core relational tables:

1. **`users` Table**:
   - `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
   - `full_name` (TEXT), `age` (INTEGER), `gender` (TEXT)
   - `height_cm` (REAL), `weight_kg` (REAL)
   - `email` (TEXT UNIQUE), `phone` (TEXT), `fitness_goal` (TEXT)
   - `created_at` (TIMESTAMP)

2. **`fitness_activity` Table**:
   - `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
   - `user_id` (INTEGER, FOREIGN KEY referencing `users(id)`)
   - `date` (TEXT), `activity_type` (TEXT), `duration_minutes` (REAL)
   - `distance_km` (REAL), `calories_burned` (REAL), `sleep_hours` (REAL), `notes` (TEXT)

3. **`water_intake` Table**:
   - `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
   - `user_id` (INTEGER, FOREIGN KEY referencing `users(id)`)
   - `date` (TEXT), `water_ml` (INTEGER), `daily_goal_ml` (INTEGER), `goal_achieved` (INTEGER)

4. **`yoga_logs` Table**:
   - `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
   - `user_id` (INTEGER, FOREIGN KEY referencing `users(id)`)
   - `date` (TEXT), `pose_name` (TEXT), `difficulty` (TEXT), `duration_minutes` (INTEGER), `notes` (TEXT)

---

## 3. Mathematical & Algorithmic Models

### A. Body Mass Index (BMI) Formula
$$\text{BMI} = \frac{\text{Weight (kg)}}{\left(\frac{\text{Height (cm)}}{100}\right)^2}$$

### B. MET Calorie Burn Expenditure Model
$$\text{Calories Burned} = \text{MET} \times \text{Weight (kg)} \times \left(\frac{\text{Duration (minutes)}}{60}\right)$$
- *MET Coefficients*: Walking = 3.8, Running = 9.8, Cycling = 7.5, Workout = 6.0.

### C. Aggregate Health Score Calculation
$$\text{Health Score} = S_{\text{BMI}} + S_{\text{Water}} + S_{\text{Exercise}}$$
- $S_{\text{BMI}}$: Normal Weight = 30 pts; Under/Overweight = 20 pts; Obese = 10 pts.
- $S_{\text{Water}}$: $\min\left(35, \frac{\text{Consumed Water (ml)}}{\text{Goal Water (ml)}} \times 35\right)$.
- $S_{\text{Exercise}}$: $\min\left(35, \frac{\text{Daily Exercise Mins}}{45} \times 35\right)$.
