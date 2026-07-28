"""
ai_recommendation.py - AI Yoga Recommendation Engine for Personal Fitness & Yoga Tracker

This module provides the AIYogaRecommender class which generates intelligent, goal-based 
yoga routines and lifestyle advice. Supports the OpenAI API when an API key is provided, 
and seamlessly falls back to an expert rule-based recommendation engine.

Demonstrates:
- Object-Oriented Programming (OOP)
- External API integration with exception handling
- Fallback expert system algorithms
- Communicative English advisory tone
"""

import os
from typing import Dict, List, Any, Optional
from yoga import YogaLibrary


class AIYogaRecommender:
    """
    Generates intelligent personalized yoga practice recommendations based on individual health goals.
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize recommender with optional OpenAI API key.
        Checks environment variables if key is not passed explicitly.
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = None
        
        if self.api_key:
            try:
                import openai
                self.client = openai.OpenAI(api_key=self.api_key)
            except Exception as e:
                print(f"[AI Warning] Could not initialize OpenAI client: {e}. Using expert fallback engine.")

    def recommend(self, goal: str, age: int = 25, fitness_level: str = "Beginner") -> Dict[str, Any]:
        """
        Generates personalized yoga recommendations based on user goal, age, and fitness level.
        Attempts OpenAI generation first; falls back to rule-based expert logic if unavailable.
        """
        if self.client:
            try:
                return self._generate_openai_recommendation(goal, age, fitness_level)
            except Exception as e:
                print(f"[AI Fallback] OpenAI call failed ({e}). Reverting to rule-based engine.")
                return self._generate_rule_based_recommendation(goal, age, fitness_level)
        else:
            return self._generate_rule_based_recommendation(goal, age, fitness_level)

    def _generate_openai_recommendation(self, goal: str, age: int, fitness_level: str) -> Dict[str, Any]:
        """
        Uses OpenAI Chat Completions API to generate tailored yoga routines.
        """
        prompt = (
            f"Act as a certified Yoga Specialist and Wellness Coach. Create a structured 15-minute daily "
            f"yoga routine for a {age}-year-old user with fitness level '{fitness_level}' whose main goal is '{goal}'. "
            f"List 3 specific poses with instructions, breathing techniques (Pranayama), and a positive encouragement message."
        )

        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an empathetic, professional yoga & wellness advisor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )

        content = response.choices[0].message.content
        return {
            "source": "OpenAI GPT API",
            "goal": goal,
            "fitness_level": fitness_level,
            "recommendation_text": content,
            "suggested_poses": self._select_goal_poses(goal, fitness_level)
        }

    def _generate_rule_based_recommendation(self, goal: str, age: int, fitness_level: str) -> Dict[str, Any]:
        """
        Simulated AI / Rule-based expert recommendation engine.
        Calculates optimal poses, breathing exercises, and lifestyle tips based on user parameters.
        """
        poses = self._select_goal_poses(goal, fitness_level)
        
        goal_rules = {
            "Weight Loss": {
                "pranayama": "Kapalabhati (Skull-Shining Breath) - 3 sets of 30 rapid exhales to stimulate metabolic rate.",
                "routine_name": "Dynamic Metabolic Flow Routine",
                "lifestyle_tip": "Drink a warm glass of lemon water 20 minutes before practice to activate digestion.",
                "encouragement": "Consistency is key! Active daily movement elevates energy and burns calories sustainably."
            },
            "Stress Relief": {
                "pranayama": "Anulom Vilom (Alternate Noodle/Nostril Breathing) - 5 minutes of rhythmic calming breath.",
                "routine_name": "Deep Relaxation & Serenity Routine",
                "lifestyle_tip": "Practice in a quiet space with ambient music or soft lighting before bedtime.",
                "encouragement": "Allow yourself this quiet time to release tension and restore mental harmony."
            },
            "Flexibility": {
                "pranayama": "Dirga Pranayama (Three-Part Deep Abdominal Breathing) - 10 slow deep cycles.",
                "routine_name": "Full-Body Mobility & Lengthening Routine",
                "lifestyle_tip": "Hold each pose gently without forcing stretches past your comfortable threshold.",
                "encouragement": "Flexibility grows with patience. Celebrate every small increase in your range of motion!"
            },
            "Back Pain Relief": {
                "pranayama": "Bhramari Pranayama (Humming Bee Breath) - 5 soothing cycles to release tension.",
                "routine_name": "Spinal Alignment & Decompression Routine",
                "lifestyle_tip": "Maintain good spinal posture while sitting at desks and avoid heavy sudden twisting.",
                "encouragement": "Gentle daily movements strengthen your core and nourish your spine."
            }
        }

        default_rule = {
            "pranayama": "Deep Diaphragmatic Breathing - 5 minutes of focused inhalation and exhalation.",
            "routine_name": "Holistic Daily Wellness Routine",
            "lifestyle_tip": "Combine regular yoga with balanced nutrition and proper hydration.",
            "encouragement": "Embarking on a daily fitness path is the greatest gift to your well-being!"
        }

        selected_rule = goal_rules.get(goal, default_rule)

        recommendation_text = (
            f"### 🧘 {selected_rule['routine_name']}\n\n"
            f"**Tailored for Goal:** {goal} | **Level:** {fitness_level} | **Target Age:** {age}\n\n"
            f"#### 💨 Recommended Breathing Technique (Pranayama)\n"
            f"{selected_rule['pranayama']}\n\n"
            f"#### 🌿 Recommended Asana Sequence\n"
        )

        for idx, pose in enumerate(poses, 1):
            recommendation_text += (
                f"{idx}. **{pose['name']}** ({pose['difficulty']})\n"
                f"   - *Duration:* {pose['duration']}\n"
                f"   - *Key Benefit:* {pose['benefits']}\n"
            )

        recommendation_text += (
            f"\n#### 💡 Lifestyle Recommendation\n"
            f"{selected_rule['lifestyle_tip']}\n\n"
            f"#### ✨ Encouragement\n"
            f"*{selected_rule['encouragement']}*"
        )

        return {
            "source": "Rule-Based AI Recommendation Engine",
            "goal": goal,
            "fitness_level": fitness_level,
            "recommendation_text": recommendation_text,
            "suggested_poses": poses
        }

    def _select_goal_poses(self, goal: str, fitness_level: str) -> List[Dict[str, Any]]:
        """
        Helper method to select and filter relevant poses from YogaLibrary.
        """
        all_poses = YogaLibrary.get_all_poses()
        
        # Filter by goal first
        matching = [p for p in all_poses if goal in p['target_goal']]
        
        # Filter by difficulty level if available
        level_matching = [p for p in matching if p['difficulty'].lower() == fitness_level.lower()]
        
        if level_matching:
            return level_matching[:3]
        elif matching:
            return matching[:3]
        else:
            return all_poses[:3]
