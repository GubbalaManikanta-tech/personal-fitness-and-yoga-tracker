# Problem Statement: Personal Fitness & Yoga Tracker

## 1. Problem Description
Modern lifestyles are increasingly sedentary, leading to a rise in lifestyle-related health concerns such as obesity, elevated stress levels, muscular imbalances, and inadequate hydration. Many individuals struggle to maintain consistency in physical activity, hydration, and mental well-being due to a lack of integrated, user-friendly tracking systems.

Most existing health applications are fragmented—offering fitness tracking without holistic yoga guidance, or calorie monitoring without communicative health advice. Furthermore, beginners often lack access to tailored fitness and yoga guidance that adapts to their specific health goals (e.g., weight loss, stress relief, back pain relief).

The **Personal Fitness & Yoga Tracker** is designed to address this challenge by providing an integrated, beginner-friendly desktop web platform. It seamlessly merges physical exercise logging, body mass index (BMI) monitoring, structured yoga practices, daily hydration tracking, and rule-based/AI-driven personalized recommendations into a single cohesive system.

---

## 2. Objectives
The primary objectives of this project are structured across three academic domains:

### A. Health & Wellness Objectives
1. **Holistic Health Monitoring**: Track physical parameters including BMI, daily workout routines, water intake, and sleep duration.
2. **Targeted Yoga Practices**: Provide structured yoga asana routines categorized by difficulty levels (Beginner, Intermediate, Advanced) with explicit instructions, duration, and target benefits.
3. **Personalized AI Guidance**: Deliver customized yoga and lifestyle recommendations based on specific individual wellness goals (e.g., Weight Loss, Stress Relief, Flexibility, Back Pain Management).
4. **Lifestyle Education**: Empower users with actionable advice regarding stress management, balanced nutrition, and hydration habits.

### B. Introduction to Programming Objectives
1. **Object-Oriented Programming (OOP)**: Implement clean Python classes and encapsulated business logic across modular packages (`BMICalculator`, `FitnessTracker`, `YogaLibrary`, `WaterTracker`, `AIYogaRecommender`, `DatabaseManager`).
2. **Database Integration**: Build an automated SQLite backend using parameterized SQL queries to perform full CRUD (Create, Read, Update, Delete) operations.
3. **Data Analysis & Visualization**: Leverage `pandas`, `matplotlib`, and `plotly` to perform data aggregation, generate metric trends, and render responsive visual dashboards.
4. **Robust Software Engineering**: Demonstrate Python best practices including PEP-8 compliance, comprehensive exception handling (`try-except-finally`), file handling, JSON data structures, and modular file organization.

### C. Communicative English Objectives
1. **Professional Interface Tone**: Formulate empathetic, clear, and encouraging notification messages and system alerts (e.g., *"Your BMI is within a healthy range. Keep up the excellent work!"*).
2. **Structured Academic Documentation**: Author comprehensive technical summaries, ethics reflections, abstract, introduction, methodology, and viva preparation documentation using standard academic writing conventions.
3. **Clear Functional Terminology**: Ensure all interactive UI labels, buttons, cards, tooltips, and report summaries maintain professional vocabulary and grammar.

---

## 3. Expected Outcomes
1. **Functional Interactive Web App**: A fully operational Streamlit web application with wide layout, interactive sidebar navigation, multi-tab layout, and metrics summaries.
2. **Automated Data Persistence**: A persistent SQLite database (`fitness.db`) storing user registrations, daily activity logs, water intake records, and yoga sessions.
3. **Comprehensive Health Reports**: Programmatic generation of downloadable PDF health summaries (`weekly_report.pdf`) and CSV exports for offline review.
4. **Academic Documentation Suite**: Complete college mini-project documentation adhering to all syllabus criteria and evaluation rubrics.

---

## 4. Technology Used

| Component | Technology / Library | Purpose |
| :--- | :--- | :--- |
| **Frontend UI** | Streamlit | Web application framework for interactive UI |
| **Programming Language** | Python 3.x | Core application logic and data processing |
| **Database** | SQLite3 | Local tabular data storage |
| **Data Analytics** | Pandas | Data processing, aggregation, and CSV handling |
| **Data Visualization** | Plotly & Matplotlib | Interactive and static visual charts |
| **Report Generation** | ReportLab | Programmatic PDF report creation |
| **AI Integration** | OpenAI API (with Fallback Engine) | Goal-based intelligent yoga recommendations |
| **Environment/Utilities** | JSON, OS, Datetime | File operations, system paths, date parsing |
