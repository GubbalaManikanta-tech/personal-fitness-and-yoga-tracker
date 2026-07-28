# Technical Summary

This technical summary provides an in-depth breakdown of the software architecture, design patterns, module interactions, and computational performance of the **Personal Fitness & Yoga Tracker**.

---

## 1. Modular Code Base Overview

The codebase is organized cleanly inside `Project_Template/code/` following strict object-oriented design patterns:

| Module File | Class / Primary Constructs | Core Responsibilities |
| :--- | :--- | :--- |
| `app.py` | Main Controller | Streamlit layout configuration, 11-page routing, session state, custom CSS injection. |
| `database.py` | `DatabaseManager` | Encapsulates SQLite connection handling, table creation, and parameterized SQL queries. |
| `bmi.py` | `BMICalculator` | Static methods for BMI score calculation, WHO categorization, and health suggestions. |
| `fitness.py` | `FitnessTracker` | Exercise logging, MET calorie burn calculations, sleep tracking, and summary statistics. |
| `yoga.py` | `YogaLibrary` | Pose catalog taxonomy (Beginner, Intermediate, Advanced), filtering, and session logging. |
| `water.py` | `WaterTracker` | Daily hydration logging, target completion percentage, and status alerts. |
| `ai_recommendation.py` | `AIYogaRecommender` | Hybrid recommendation engine (OpenAI API + expert rule-based engine fallback). |
| `report.py` | PDF & CSV Exporters | Programmatic ReportLab PDF compilation (`weekly_report.pdf`) and Pandas CSV export. |
| `charts.py` | Visualization Tools | Plotly Express / Graph Objects line, bar, pie charts, and Matplotlib sleep plots. |
| `utils.py` | Utility Helpers | Regex email/phone validation, date formatting, and communicative English phrase builders. |

---

## 2. Software Design Patterns Demonstrated

1. **Singleton-like Database Caching**: Streamlit's `@st.cache_resource` decorator caches the `DatabaseManager` instance across re-runs to avoid redundant database connections.
2. **Facade Pattern**: Business logic modules (`FitnessTracker`, `WaterTracker`, `YogaLibrary`) act as simplified facades over complex database SQL queries.
3. **Strategy / Fallback Pattern**: `AIYogaRecommender` dynamically attempts API execution and gracefully falls back to deterministic rule-based logic when offline or if API keys are absent.
4. **Model-View-Controller (MVC)**:
   - *Model*: SQLite database tables & Python data classes.
   - *View*: Streamlit layout widgets, cards, tabs, and Plotly charts.
   - *Controller*: Page routing logic inside `app.py`.
