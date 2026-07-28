"""
app.py - Main Streamlit Application for Personal Fitness & Yoga Tracker

This is the primary user interface module powered by Streamlit. It orchestrates navigation 
across 11 specialized pages, connects business modules (database, BMI, fitness, yoga, 
water, AI recommendations, charts, and reporting), and applies modern visual styling.

Pages:
1. 🏠 Home
2. 👤 User Registration
3. ⚖ BMI Calculator
4. 🏃 Daily Fitness Activity
5. 🧘 Yoga Practice
6. 💧 Water Intake
7. 🤖 AI Yoga Recommendation
8. 📈 Progress Dashboard
9. 📊 Weekly Report
10. 📄 Download Report
11. ℹ About

Demonstrates:
- Streamlit layout configuration (wide layout, columns, tabs, metrics, containers)
- Session state management
- Interactive charts and downloadable reports
- Communicative English user messaging
"""

import os
import sqlite3
import pandas as pd
import streamlit as st
from datetime import date, datetime

# Import Custom Business Logic Modules
from database import DatabaseManager
from bmi import BMICalculator
from fitness import FitnessTracker
from yoga import YogaLibrary
from water import WaterTracker
from ai_recommendation import AIYogaRecommender
from charts import (
    build_calories_trend_chart,
    build_water_intake_chart,
    build_activity_distribution_pie,
    build_matplotlib_sleep_summary
)
from report import generate_weekly_pdf_report, export_user_data_to_csv
from utils import (
    format_date_str,
    validate_email,
    validate_phone,
    get_communicative_greeting,
    get_health_affirmation,
    calculate_health_score
)

# Set Page Config
st.set_page_config(
    page_title="Personal Fitness & Yoga Tracker",
    page_icon="🧘",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern Design Aesthetics
st.markdown("""
    <style>
    /* Global Styling */
    .main {
        background: linear-gradient(135deg, #F8FAFC 0%, #F1F5F9 100%);
    }
    
    /* Header Container */
    .app-header {
        background: linear-gradient(90deg, #0F766E 0%, #0D9488 100%);
        color: white;
        padding: 1.5rem 2rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(15, 118, 110, 0.2);
        margin-bottom: 2rem;
    }
    .app-header h1 {
        margin: 0;
        font-weight: 700;
        font-size: 2.2rem;
        color: #FFFFFF;
    }
    .app-header p {
        margin: 0.3rem 0 0 0;
        font-size: 1.05rem;
        color: #CCFBF1;
    }
    
    /* Metric Cards */
    div[data-testid="metric-container"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        transition: transform 0.2s ease;
    }
    div[data-testid="metric-container"]:hover {
        transform: translateY(-2px);
        border-color: #0D9488;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0F172A;
        color: #F8FAFC;
    }
    section[data-testid="stSidebar"] .stRadio label {
        color: #E2E8F0 !important;
        font-size: 1rem;
    }
    
    /* Custom Alert Card */
    .info-card {
        background-color: #FFFFFF;
        border-left: 5px solid #0D9488;
        padding: 1.2rem;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        margin-bottom: 1.2rem;
    }
    </style>
""", unsafe_allow_html=True)


# Initialize Database Manager
@st.cache_resource
def get_db():
    db_path = os.path.join(os.path.dirname(__file__), "fitness.db")
    return DatabaseManager(db_path=db_path)

db = get_db()
fitness_tracker = FitnessTracker(db)
water_tracker = WaterTracker(db)
yoga_lib = YogaLibrary(db)
ai_recommender = AIYogaRecommender()


# Helper function to select active user
def get_active_user():
    users = db.get_all_users()
    if not users:
        return None
    user_names = [f"{u['id']} - {u['full_name']}" for u in users]
    selected = st.sidebar.selectbox("👤 Select Active Profile", user_names)
    user_id = int(selected.split(" - ")[0])
    return db.get_user_by_id(user_id)


# Main App Layout
def main():
    # Header Banner
    st.markdown("""
        <div class="app-header">
            <h1>🧘 PERSONAL FITNESS & YOGA TRACKER</h1>
            <p>Empowering Healthy Lifestyles through Intelligent Fitness, Hydration, and Mindful Yoga Guidance</p>
        </div>
    """, unsafe_allow_html=True)

    # Sidebar Navigation
    st.sidebar.image("https://img.icons8.com/color/96/yoga.png", width=70)
    st.sidebar.title("Navigation Menu")
    
    page = st.sidebar.radio(
        "Select Page",
        [
            "🏠 Home",
            "👤 User Registration",
            "⚖ BMI Calculator",
            "🏃 Daily Fitness Activity",
            "🧘 Yoga Practice",
            "💧 Water Intake",
            "🤖 AI Yoga Recommendation",
            "📈 Progress Dashboard",
            "📊 Weekly Report",
            "📄 Download Report",
            "ℹ About"
        ]
    )

    st.sidebar.markdown("---")
    active_user = get_active_user()
    if active_user:
        st.sidebar.success(f"Active User: **{active_user['full_name']}**")
        st.sidebar.caption(f"Goal: {active_user['fitness_goal']}")
    else:
        st.sidebar.warning("No user profiles found. Please register a profile!")

    # Route Pages
    if page == "🏠 Home":
        render_home(active_user)
    elif page == "👤 User Registration":
        render_user_registration()
    elif page == "⚖ BMI Calculator":
        render_bmi_calculator(active_user)
    elif page == "🏃 Daily Fitness Activity":
        render_fitness_activity(active_user)
    elif page == "🧘 Yoga Practice":
        render_yoga_practice(active_user)
    elif page == "💧 Water Intake":
        render_water_intake(active_user)
    elif page == "🤖 AI Yoga Recommendation":
        render_ai_recommendation(active_user)
    elif page == "📈 Progress Dashboard":
        render_dashboard(active_user)
    elif page == "📊 Weekly Report":
        render_weekly_report(active_user)
    elif page == "📄 Download Report":
        render_download_report(active_user)
    elif page == "ℹ About":
        render_about()


# ==========================================
# PAGE 1: HOME
# ==========================================
def render_home(active_user):
    user_name = active_user['full_name'] if active_user else "Wellness Enthusiast"
    st.subheader(get_communicative_greeting(user_name))
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
            <div class="info-card">
                <h3>🏃 Physical Fitness</h3>
                <p>Track workouts, walking, running, cycling, calories burned, and sleep quality with clear trends.</p>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
            <div class="info-card">
                <h3>🧘 Mindful Yoga</h3>
                <p>Explore beginner to advanced yoga routines, pose benefits, instructions, and goal recommendations.</p>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
            <div class="info-card">
                <h3>💧 Daily Hydration</h3>
                <p>Monitor daily water intake goals with progress bars and automated hydration reminders.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🌟 Key Health & Wellness Features")
    t1, t2, t3 = st.tabs(["🎯 Goal Tracking", "🤖 AI Recommendations", "📊 Analytical Reports"])
    with t1:
        st.write("Set personal targets for weight loss, stress management, back pain relief, or overall flexibility.")
    with t2:
        st.write("Receive customized yoga asana recommendations tailored dynamically to your physical state and goals.")
    with t3:
        st.write("Generate downloadable PDF reports and CSV datasets summarizing your weekly fitness achievements.")


# ==========================================
# PAGE 2: USER REGISTRATION
# ==========================================
def render_user_registration():
    st.subheader("👤 User Profile Registration & Management")
    
    t1, t2, t3 = st.tabs(["➕ Add New User", "📋 View All Users", "🔍 Search & Manage Users"])
    
    with t1:
        st.write("Enter member details to create a new profile.")
        with st.form("reg_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                name = st.text_input("Full Name *", placeholder="e.g. Alex Morgan")
                age = st.number_input("Age *", min_value=10, max_value=120, value=25)
                gender = st.selectbox("Gender *", ["Female", "Male", "Non-binary", "Prefer not to say"])
                height = st.number_input("Height (cm) *", min_value=50.0, max_value=250.0, value=170.0)
            with c2:
                weight = st.number_input("Weight (kg) *", min_value=20.0, max_value=300.0, value=65.0)
                email = st.text_input("Email Address *", placeholder="alex@example.com")
                phone = st.text_input("Phone Number *", placeholder="+15550192834")
                goal = st.selectbox("Fitness Goal *", ["Weight Loss", "Stress Relief", "Flexibility", "Back Pain Relief", "General Fitness"])
            
            submitted = st.form_submit_button("Register Profile")
            if submitted:
                if not name.strip():
                    st.error("Please enter a valid full name.")
                elif not validate_email(email):
                    st.error("Please enter a valid email address.")
                elif not validate_phone(phone):
                    st.error("Please enter a valid phone number.")
                else:
                    new_id = db.add_user(name, age, gender, height, weight, email, phone, goal)
                    if new_id:
                        st.success(get_health_affirmation("registration"))
                        st.balloons()
                    else:
                        st.error("Registration failed. The email address might already be registered.")

    with t2:
        users = db.get_all_users()
        if users:
            df = pd.DataFrame(users)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No registered users yet.")

    with t3:
        search_term = st.text_input("Search Users by Name or Email")
        if search_term:
            results = db.search_users(search_term)
            if results:
                st.dataframe(pd.DataFrame(results), use_container_width=True)
            else:
                st.warning("No matching profiles found.")


# ==========================================
# PAGE 3: BMI CALCULATOR
# ==========================================
def render_bmi_calculator(active_user):
    st.subheader("⚖ Body Mass Index (BMI) Calculator")
    
    if active_user:
        st.caption(f"Currently calculating metrics for profile: **{active_user['full_name']}**")
    else:
        st.info("💡 You are using the guest calculator. Register or select a profile to save your metrics.")
        
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### Input Body Metrics")
        default_h = float(active_user['height_cm']) if active_user else 170.0
        default_w = float(active_user['weight_kg']) if active_user else 65.0
        
        height_input = st.number_input("Height (in cm) *", min_value=50.0, max_value=250.0, value=default_h, step=0.5)
        weight_input = st.number_input("Weight (in kg) *", min_value=20.0, max_value=300.0, value=default_w, step=0.5)
        
        save_to_profile = False
        if active_user:
            save_to_profile = st.button("💾 Save & Update Profile Metrics in Database", type="primary")

    with col2:
        # Always evaluate and display real-time BMI score
        bmi_res = BMICalculator.evaluate_user(weight_input, height_input)
        
        # Display Result Card
        st.markdown(f"""
            <div style="background-color:#FFFFFF; border-left:6px solid {bmi_res['color_code']}; padding:1.2rem; border-radius:10px; box-shadow: 0 4px 12px rgba(0,0,0,0.06);">
                <h3 style="margin:0; color:#1E293B;">BMI Score: <span style="color:{bmi_res['color_code']}; font-size:2rem;">{bmi_res['score']}</span></h3>
                <p style="margin:0.5rem 0 0 0; font-size:1.2rem; font-weight:bold; color:{bmi_res['color_code']};">
                    Category: {bmi_res['category']}
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.write("")
        st.info(f"🗣 **Communicative Health Note:** {bmi_res['affirmation']}")
        
        st.markdown("#### 💡 Tailored Health & Nutritional Suggestions")
        for sug in bmi_res['suggestions']:
            st.markdown(f"- {sug}")

        # Save to database if button clicked
        if save_to_profile and active_user:
            updated = db.update_user(
                user_id=active_user['id'],
                full_name=active_user['full_name'],
                age=active_user['age'],
                gender=active_user['gender'],
                height_cm=height_input,
                weight_kg=weight_input,
                phone=active_user['phone'],
                fitness_goal=active_user['fitness_goal']
            )
            if updated:
                st.success("✅ Profile height & weight successfully updated in the SQLite database!")
                st.rerun()


# ==========================================
# PAGE 4: DAILY FITNESS ACTIVITY
# ==========================================
def render_fitness_activity(active_user):
    st.subheader("🏃 Daily Fitness Activity & Workout Log")
    
    if not active_user:
        st.warning("Please select or register a profile first.")
        return

    c1, c2 = st.columns([1, 1])
    
    with c1:
        st.markdown("#### Log New Activity")
        with st.form("act_form"):
            log_date = st.date_input("Date", value=date.today())
            act_type = st.selectbox("Activity Type", ["Walking", "Running", "Cycling", "Workout"])
            duration = st.number_input("Duration (minutes)", min_value=1.0, max_value=300.0, value=30.0)
            distance = st.number_input("Distance (km, if applicable)", min_value=0.0, max_value=100.0, value=3.0 if act_type != "Workout" else 0.0)
            
            est_calories = FitnessTracker.estimate_calories(act_type, duration, active_user['weight_kg'])
            st.caption(f"Estimated Calories Burned: **{est_calories} kcal**")
            
            sleep = st.number_input("Sleep Duration Last Night (hours)", min_value=0.0, max_value=24.0, value=7.5)
            notes = st.text_area("Notes / Remarks", placeholder="e.g. Felt energetic, light morning stretch.")
            
            save_act = st.form_submit_button("Record Activity")
            if save_act:
                success = fitness_tracker.log_activity(
                    user_id=active_user['id'],
                    date_str=format_date_str(log_date),
                    activity_type=act_type,
                    duration_mins=duration,
                    distance_km=distance,
                    calories=est_calories,
                    sleep_hours=sleep,
                    notes=notes
                )
                if success:
                    st.success(get_health_affirmation("workout_logged"))

    with c2:
        st.markdown(f"#### Activity Logs for {active_user['full_name']}")
        logs = db.get_activities_by_user(active_user['id'])
        if logs:
            df = pd.DataFrame(logs)
            st.dataframe(df[['date', 'activity_type', 'duration_minutes', 'distance_km', 'calories_burned', 'sleep_hours', 'notes']], use_container_width=True)
            
            summary = fitness_tracker.get_user_summary(active_user['id'])
            st.markdown(f"**Total Workouts:** {summary['total_activities']} | **Total Calories:** {summary['total_calories']} kcal | **Avg Sleep:** {summary['avg_sleep_hours']} hrs")
        else:
            st.info("No activities logged yet for this profile.")


# ==========================================
# PAGE 5: YOGA PRACTICE
# ==========================================
def render_yoga_practice(active_user):
    st.subheader("🧘 Yoga Practice Library & Pose Catalog")
    
    diff_filter = st.radio("Filter Difficulty", ["All", "Beginner", "Intermediate", "Advanced"], horizontal=True)
    poses = YogaLibrary.get_poses_by_difficulty(diff_filter)
    
    st.markdown("---")
    for pose in poses:
        with st.expander(f"📌 **{pose['name']}** ({pose['difficulty']}) - {pose['duration']}"):
            st.markdown(f"**Category:** {pose['category']}")
            st.markdown(f"**Benefits:** {pose['benefits']}")
            st.markdown("**Instructions:**")
            for step in pose['instructions']:
                st.markdown(f"- {step}")
                
            if active_user:
                if st.button(f"Log Practice: {pose['name']}", key=pose['name']):
                    db.log_yoga_session(
                        user_id=active_user['id'],
                        date_str=format_date_str(),
                        pose_name=pose['name'],
                        difficulty=pose['difficulty'],
                        duration_minutes=20
                    )
                    st.success(get_health_affirmation("yoga_completed"))


# ==========================================
# PAGE 6: WATER INTAKE
# ==========================================
def render_water_intake(active_user):
    st.subheader("💧 Daily Water Intake & Hydration Tracker")
    
    if not active_user:
        st.warning("Please select or register a user profile.")
        return

    c1, c2 = st.columns([1, 1])
    
    with c1:
        st.markdown("#### Log Water Consumption")
        w_date = st.date_input("Date", value=date.today())
        water_ml = st.number_input("Water Added (ml)", min_value=50, max_value=5000, value=250, step=50)
        daily_goal = st.number_input("Daily Hydration Goal (ml)", min_value=1000, max_value=6000, value=2500, step=100)
        
        if st.button("Add Water Entry", type="primary"):
            water_tracker.log_water(active_user['id'], format_date_str(w_date), water_ml, daily_goal)
            st.success("Water intake recorded!")

    with c2:
        status = water_tracker.get_user_hydration_status(active_user['id'], format_date_str(date.today()))
        st.markdown("#### Today's Hydration Progress")
        
        st.metric(
            label="Total Consumed Today",
            value=f"{status['consumed_ml']} ml",
            delta=f"{status['percentage']}% of {status['goal_ml']} ml Goal"
        )
        
        st.progress(status['percentage'] / 100.0)
        st.info(status['message'])


# ==========================================
# PAGE 7: AI YOGA RECOMMENDATION
# ==========================================
def render_ai_recommendation(active_user):
    st.subheader("🤖 AI-Powered Personalized Yoga Recommendation")
    
    goal = st.selectbox(
        "Select Your Health & Fitness Goal",
        ["Weight Loss", "Stress Relief", "Flexibility", "Back Pain Relief", "General Fitness"]
    )
    
    user_age = active_user['age'] if active_user else 25
    level = st.select_slider("Fitness Level", options=["Beginner", "Intermediate", "Advanced"])
    
    if st.button("Generate AI Recommendation", type="primary"):
        with st.spinner("Analyzing parameters and creating personalized routine..."):
            res = ai_recommender.recommend(goal=goal, age=user_age, fitness_level=level)
            
            st.markdown(f"**Engine Source:** `{res['source']}`")
            st.markdown(res['recommendation_text'])


# ==========================================
# PAGE 8: PROGRESS DASHBOARD
# ==========================================
def render_dashboard(active_user):
    st.subheader("📈 Interactive Health & Fitness Dashboard")
    
    if not active_user:
        st.warning("Please select an active profile.")
        return

    # Compute high-level metrics
    activities = db.get_activities_by_user(active_user['id'])
    act_df = pd.DataFrame(activities) if activities else pd.DataFrame()
    
    water_logs = db.get_water_intake_by_user(active_user['id'])
    water_df = pd.DataFrame(water_logs) if water_logs else pd.DataFrame()

    bmi_res = BMICalculator.evaluate_user(active_user['weight_kg'], active_user['height_cm'])
    
    # Calculate health score
    water_pct = (water_df['water_ml'].iloc[0] / water_df['daily_goal_ml'].iloc[0] * 100) if not water_df.empty else 0.0
    tot_ex = sum(a['duration_minutes'] for a in activities) if activities else 0
    h_score = calculate_health_score(bmi_res['category'], water_pct, int(tot_ex))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("BMI Score", f"{bmi_res['score']}", delta=bmi_res['category'])
    m2.metric("Total Calories", f"{sum(a['calories_burned'] for a in activities) if activities else 0:.0f} kcal")
    m3.metric("Activities Logged", f"{len(activities)}")
    m4.metric("Overall Health Score", f"{h_score} / 100")

    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(build_calories_trend_chart(act_df), use_container_width=True)
    with col2:
        st.plotly_chart(build_water_intake_chart(water_df), use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(build_activity_distribution_pie(act_df), use_container_width=True)
    with col4:
        fig_sleep = build_matplotlib_sleep_summary(act_df)
        st.pyplot(fig_sleep)


# ==========================================
# PAGE 9: WEEKLY REPORT
# ==========================================
def render_weekly_report(active_user):
    st.subheader("📊 Weekly Performance & Health Summary Report")
    
    if not active_user:
        st.warning("Please select a profile to view report.")
        return

    activities = db.get_activities_by_user(active_user['id'])
    water_logs = db.get_water_intake_by_user(active_user['id'])
    yoga_logs = db.get_yoga_logs_by_user(active_user['id'])
    
    st.markdown(f"### Member: **{active_user['full_name']}**")
    st.write(f"Goal: {active_user['fitness_goal']} | Age: {active_user['age']} | Height: {active_user['height_cm']} cm | Weight: {active_user['weight_kg']} kg")

    st.markdown("#### 🏃 Recent Workout History")
    if activities:
        st.dataframe(pd.DataFrame(activities), use_container_width=True)
    else:
        st.info("No workouts logged yet.")

    st.markdown("#### 💧 Recent Hydration History")
    if water_logs:
        st.dataframe(pd.DataFrame(water_logs), use_container_width=True)
    else:
        st.info("No hydration records logged yet.")


# ==========================================
# PAGE 10: DOWNLOAD REPORT
# ==========================================
def render_download_report(active_user):
    st.subheader("📄 Download Weekly PDF & CSV Reports")
    
    if not active_user:
        st.warning("Please select a profile to generate reports.")
        return

    activities = db.get_activities_by_user(active_user['id'])
    water_logs = db.get_water_intake_by_user(active_user['id'])
    yoga_logs = db.get_yoga_logs_by_user(active_user['id'])

    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🔴 PDF Report Generation")
        st.write("Generate a formatted PDF summary document containing metric tables and health suggestions.")
        if st.button("Build PDF Report"):
            pdf_path = os.path.join(os.path.dirname(__file__), "..", "output", "weekly_report.pdf")
            generate_weekly_pdf_report(active_user, activities, water_logs, yoga_logs, output_path=pdf_path)
            
            with open(pdf_path, "rb") as f:
                st.download_button(
                    label="📥 Download weekly_report.pdf",
                    data=f,
                    file_name="weekly_report.pdf",
                    mime="application/pdf"
                )

    with col2:
        st.markdown("#### 🟢 CSV Data Export")
        st.write("Export your fitness activity dataset to a CSV file for offline spreadsheet analysis.")
        if activities:
            df = pd.DataFrame(activities)
            csv_bytes = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download activity_data.csv",
                data=csv_bytes,
                file_name=f"activity_{active_user['full_name'].replace(' ', '_')}.csv",
                mime="text/csv"
            )
        else:
            st.info("No activity data to export.")


# ==========================================
# PAGE 11: ABOUT
# ==========================================
def render_about():
    st.subheader("ℹ About Personal Fitness & Yoga Tracker")
    
    st.markdown("""
        ### 🎓 College Mini-Project Overview
        This mini-project demonstrates the cross-disciplinary integration of **Introduction to Programming**, 
        **Health & Wellness**, and **Communicative English**.
        
        #### 💻 Technical Stack & Programming Highlights
        - **Python 3.x**: OOP Architecture, Exception Handling, Data Structures (Lists, Tuples, Dicts).
        - **Streamlit**: Interactive Responsive Web UI, Custom CSS, Multi-page Routing, Metrics.
        - **SQLite3**: Relational Database, Parameterized Queries, CRUD Operations.
        - **Pandas & Plotly / Matplotlib**: Analytical Processing and Interactive Data Visualizations.
        - **ReportLab**: Automated PDF Generation Engine.
        
        #### 🌿 Health & Wellness Integration
        - Body Mass Index (BMI) WHO Classification & Custom Nutrition Tips.
        - Physical Exercise MET Calorie Burn Calculations & Sleep Tracking.
        - Beginner, Intermediate, and Advanced Yoga Routines.
        - Goal-Driven AI Yoga Recommendations & Daily Hydration Target Tracking.
        
        #### 🗣 Communicative English Integration
        - Polite, empathetic user notification messages.
        - Professional academic documentation and structured report presentation.
    """)


if __name__ == "__main__":
    main()
