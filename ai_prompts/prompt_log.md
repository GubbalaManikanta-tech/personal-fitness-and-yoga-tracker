# AI Prompt Log & Engineering Strategies

This log details the generative AI prompts, operational purpose, and prompt engineering strategies employed during the design, development, and recommendation engine integration of the **Personal Fitness & Yoga Tracker**.

---

## 1. System Prompt Architecture

### Prompt 1: AI Yoga Recommendation System Prompt
- **Target Component**: `ai_recommendation.py` (`_generate_openai_recommendation`)
- **System Role**:
  ```text
  You are an empathetic, certified Yoga Specialist and Wellness Coach with expertise in physical therapy and stress management.
  ```
- **User Prompt Structure**:
  ```text
  Act as a certified Yoga Specialist and Wellness Coach. Create a structured 15-minute daily 
  yoga routine for a {age}-year-old user with fitness level '{fitness_level}' whose main goal is '{goal}'. 
  List 3 specific poses with instructions, breathing techniques (Pranayama), and a positive encouragement message.
  ```
- **Prompt Engineering Strategy**:
  - **Persona Adoption**: Establishing domain expertise ensures clinical accuracy and encouraging tone.
  - **Variable Injection**: Dynamic string interpolation (`{age}`, `{fitness_level}`, `{goal}`) Tailors routines to specific physical criteria.
  - **Structured Constraint**: Requesting exactly 3 poses, explicit duration (15 mins), pranayama, and an encouragement message maintains uniform UI display formatting.

---

## 2. Development Prompt History

### Prompt 2: Database Schema & CRUD Design
- **Purpose**: Architecting SQLite relational tables and OOP DatabaseManager class.
- **Prompt**:
  ```text
  Design a Python SQLite3 DatabaseManager class using OOP principles that creates tables for users, fitness activities, water intake, and yoga logs. Implement parameterized queries for insert, update, delete, search, and fetch operations with full try-except-finally error handling.
  ```
- **Strategy**: Role-prompting as a Senior Database Administrator to ensure protection against SQL injection and graceful error recovery.

### Prompt 3: Streamlit UI Design & Aesthetics
- **Purpose**: Creating modern, glassmorphic Streamlit layout with responsive columns and metrics.
- **Prompt**:
  ```text
  Create a Streamlit app with wide layout, sidebar navigation across 11 pages, custom CSS for glassmorphic cards, colored metrics, interactive Plotly charts, and tab layouts.
  ```
- **Strategy**: Specific design criteria detailing UI library tokens, custom CSS selectors, and color hex codes (`#0F766E`, `#10B981`, `#3B82F6`) to ensure a polished look.

---

## 3. Evaluation & Optimization Iterations

| Iteration | Focused Component | Prompt Strategy | Observed Outcome |
| :--- | :--- | :--- | :--- |
| **v1.0** | Basic Recommendation | Direct query without persona | Generic pose lists without breathing context |
| **v2.0** | AI Recommender | Persona + Constrained Output Format | Rich, structured routines with Pranayama & tips |
| **v3.0** | Fallback Engine | Deterministic Rule-Based Algorithm | Instant 100% offline availability if API key is absent |
