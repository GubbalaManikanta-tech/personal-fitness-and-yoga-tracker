# Viva Voce Examination Questions & Answers

This document provides a comprehensive preparation guide featuring 25 detailed Viva Voce questions and answers spanning **Introduction to Programming**, **SQLite Database Management**, **Streamlit Web Architecture**, **Health & Wellness Models**, and **Communicative English**.

---

## Section 1: Introduction to Programming & Python OOP

### Q1: What is Object-Oriented Programming (OOP), and how is it used in this project?
**Answer**: Object-Oriented Programming is a software paradigm organized around objects containing data (attributes) and code (methods). In this project, OOP is used to structure business logic into modular classes such as `DatabaseManager` (database access), `BMICalculator` (BMI formulas), `FitnessTracker` (activity analytics), `YogaLibrary` (pose taxonomies), `WaterTracker` (hydration tracking), and `AIYogaRecommender` (recommendations).

### Q2: How does `database.py` prevent SQL Injection attacks?
**Answer**: SQL Injection is prevented by using **parameterized queries** (using `?` placeholders) in all SQLite execution statements (e.g., `cursor.execute("SELECT * FROM users WHERE email = ?", (email,))`). This ensures that user inputs are safely escaped and treated strictly as data literals rather than executable SQL code.

### Q3: What is the purpose of `@st.cache_resource` in `app.py`?
**Answer**: `@st.cache_resource` is a Streamlit caching decorator used to cache global, non-serializable objects like database connections. It ensures that `DatabaseManager` is instantiated only once across rerun cycles, saving compute resources and avoiding redundant file connections.

### Q4: How is exception handling implemented in `DatabaseManager`?
**Answer**: Database methods use `try-except-finally` blocks catching `sqlite3.Error`. The `try` block executes the SQL operation, the `except` block logs error details without crashing the application, and the `finally` block ensures the database connection is safely closed (`if conn: conn.close()`).

### Q5: Explain the MET formula used in `fitness.py` for calorie estimation.
**Answer**: MET stands for Metabolic Equivalent of Task. The formula used is:
$$\text{Calories Burned} = \text{MET} \times \text{Weight (kg)} \times \left(\frac{\text{Duration (minutes)}}{60}\right)$$
Different activities have assigned MET values (Walking = 3.8, Running = 9.8, Cycling = 7.5, Workout = 6.0).

---

## Section 2: Streamlit & Data Visualization

### Q6: What Streamlit layout components are utilized to create a responsive UI?
**Answer**: Wide layout (`st.set_page_config(layout="wide")`), sidebar navigation (`st.sidebar.radio`), grid columns (`st.columns`), metric cards (`st.metric`), tabbed containers (`st.tabs`), expandable panels (`st.expander`), progress bars (`st.progress`), and custom HTML/CSS cards (`st.markdown`).

### Q7: What is the difference between Plotly and Matplotlib charts in `charts.py`?
**Answer**: Plotly generates interactive HTML/JavaScript charts supporting tooltips, zooming, and panning rendered via `st.plotly_chart()`. Matplotlib generates static image plots rendered via `st.pyplot()`.

---

## Section 3: Health & Wellness Integration

### Q8: What are the WHO BMI category thresholds implemented in `bmi.py`?
**Answer**:
- Underweight: $< 18.5$
- Normal Weight: $18.5 - 24.9$
- Overweight: $25.0 - 29.9$
- Obese: $\ge 30.0$

### Q9: How does the AI recommendation engine select yoga poses?
**Answer**: `AIYogaRecommender` first checks if an OpenAI API key is present to generate a dynamic GPT routine. If unavailable, it invokes a deterministic rule-based expert engine that filters `YogaLibrary` poses matching the user's specific health goal (e.g., Weight Loss, Stress Relief, Back Pain, Flexibility) and difficulty level.

---

## Section 4: Communicative English & Report Generation

### Q10: How does Communicative English influence the application UI?
**Answer**: Every user notification, button label, and health status message is phrased using encouraging, empathetic, and professional language (e.g., *"Your BMI is within the healthy range. Excellent effort maintaining balanced health!"*), avoiding punitive or discouraging phrasing.

### Q11: How is `weekly_report.pdf` generated programmatically?
**Answer**: Using the **ReportLab** library in `report.py`. It constructs a `SimpleDocTemplate` populated with custom `ParagraphStyle` flowables, `HRFlowable` dividers, and styled `Table` flowables summarizing user metrics.
