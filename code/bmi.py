"""
bmi.py - Body Mass Index (BMI) Module for Personal Fitness & Yoga Tracker

This module provides the BMICalculator class to calculate body mass index (BMI),
determine health categories based on WHO criteria, assign visual color indicators,
and generate tailored nutrition & lifestyle suggestions.

Demonstrates:
- Object-Oriented Programming (OOP)
- Numerical formulas & conditional statements
- Communicative English response generation
"""

from typing import Dict, Tuple, Any


class BMICalculator:
    """
    Calculates and evaluates Body Mass Index (BMI) metrics and health advice.
    """

    @staticmethod
    def calculate_bmi(weight_kg: float, height_cm: float) -> float:
        """
        Calculates BMI score given weight in kilograms and height in centimeters.
        Formula: weight (kg) / [height (m)]^2
        """
        if height_cm <= 0:
            raise ValueError("Height must be greater than 0 cm.")
        if weight_kg <= 0:
            raise ValueError("Weight must be greater than 0 kg.")

        height_m = height_cm / 100.0
        bmi_score = weight_kg / (height_m ** 2)
        return round(bmi_score, 2)

    @staticmethod
    def get_category_and_info(bmi_score: float) -> Dict[str, Any]:
        """
        Evaluates BMI score against World Health Organization (WHO) categories,
        returning category label, color code, status flag, and tailored health suggestions.
        """
        if bmi_score < 18.5:
            category = "Underweight"
            color_code = "#3B82F6"  # Blue
            badge_type = "info"
            suggestions = [
                "Increase daily caloric intake with nutrient-dense foods (nuts, whole grains, avocados, dairy).",
                "Engage in strength and muscle-building exercises 3 to 4 times a week.",
                "Consult with a certified nutritionist to design a structured meal plan.",
                "Ensure consistent sleep (7-8 hours) to support muscle recovery."
            ]
            english_affirmation = "Your BMI indicates you are Underweight. Focus on balanced nourishment!"
        elif 18.5 <= bmi_score < 24.9:
            category = "Normal Weight"
            color_code = "#10B981"  # Green
            badge_type = "success"
            suggestions = [
                "Congratulations! Continue maintaining your active and balanced lifestyle.",
                "Perform 150 minutes of moderate aerobic exercise or yoga weekly.",
                "Stay well-hydrated with at least 2.5 liters of water daily.",
                "Maintain a diverse diet rich in colorful vegetables, lean proteins, and fiber."
            ]
            english_affirmation = "Your BMI is Normal. Outstanding job maintaining optimal physical health!"
        elif 25.0 <= bmi_score < 29.9:
            category = "Overweight"
            color_code = "#F59E0B"  # Amber/Yellow
            badge_type = "warning"
            suggestions = [
                "Adopt a slight calorie deficit through portion control and mindful eating.",
                "Incorporate daily cardio workouts (brisk walking, running, cycling) for 30-45 minutes.",
                "Practice regular yoga poses like Surya Namaskar to boost metabolism.",
                "Limit refined sugars, processed snacks, and sweetened beverages."
            ]
            english_affirmation = "Your BMI indicates you are Overweight. Small daily healthy choices create big results!"
        else:
            category = "Obese"
            color_code = "#EF4444"  # Red
            badge_type = "error"
            suggestions = [
                "Consult a qualified healthcare physician or wellness expert for personalized guidance.",
                "Start with low-impact exercises such as swimming, walking, or gentle yoga.",
                "Prioritize whole, unprocessed foods and keep a daily food and activity journal.",
                "Set realistic, incremental weight management goals (e.g. 0.5 kg per week)."
            ]
            english_affirmation = "Your BMI indicates Obesity. Take gentle, consistent steps toward your health goals."

        return {
            "score": bmi_score,
            "category": category,
            "color_code": color_code,
            "badge_type": badge_type,
            "suggestions": suggestions,
            "affirmation": english_affirmation
        }

    @classmethod
    def evaluate_user(cls, weight_kg: float, height_cm: float) -> Dict[str, Any]:
        """
        High-level wrapper to calculate BMI and return full diagnostic dictionary.
        """
        bmi_score = cls.calculate_bmi(weight_kg, height_cm)
        return cls.get_category_and_info(bmi_score)
