"""
yoga.py - Yoga Practice Module for Personal Fitness & Yoga Tracker

This module provides the YogaLibrary class encapsulating a structured dictionary of 
yoga poses categorized by difficulty levels (Beginner, Intermediate, Advanced), complete 
with pose names, therapeutic benefits, step-by-step instructions, duration, and logging support.

Demonstrates:
- Object-Oriented Programming (OOP)
- Complex nested dictionaries & list data structures
- Search and filtering algorithms
"""

from typing import Dict, List, Any, Optional
from database import DatabaseManager


class YogaLibrary:
    """
    Provides curated yoga pose routines, instructions, benefits, and session logging capabilities.
    """

    POSES_DATA = [
        # BEGINNER POSES
        {
            "name": "Tadasana (Mountain Pose)",
            "difficulty": "Beginner",
            "category": "Standing",
            "duration": "1-3 Minutes",
            "target_goal": ["General Fitness", "Flexibility", "Stress Relief"],
            "benefits": "Improves posture, strengthens thighs, knees, and ankles, firms abdomen and buttocks.",
            "instructions": [
                "Stand with your feet together, weight distributed evenly across both feet.",
                "Inhale and stretch your arms up, keeping them parallel or joining palms.",
                "Engage your core, relax your shoulders away from ears, and gaze straight ahead.",
                "Hold for 5-10 deep abdominal breaths."
            ]
        },
        {
            "name": "Vrikshasana (Tree Pose)",
            "difficulty": "Beginner",
            "category": "Balance",
            "duration": "2-3 Minutes",
            "target_goal": ["Flexibility", "Stress Relief", "General Fitness"],
            "benefits": "Enhances physical balance, strengthens legs and ankles, opens hips and thighs.",
            "instructions": [
                "Stand tall in Tadasana and shift your weight slightly onto your left foot.",
                "Place the sole of your right foot on your inner left thigh (avoid the knee joint).",
                "Bring palms together at your chest in Anjali Mudra (Prayer position).",
                "Focus your focus on a stationary point ahead for balance. Repeat on the other side."
            ]
        },
        {
            "name": "Bhujangasana (Cobra Pose)",
            "difficulty": "Beginner",
            "category": "Prone Backbend",
            "duration": "1-2 Minutes",
            "target_goal": ["Back Pain Relief", "Flexibility", "Stress Relief"],
            "benefits": "Strengthens the spine, stretches chest, shoulders, and abdomen, relieves lower back stiffness.",
            "instructions": [
                "Lie on your stomach with forehead resting on the floor and feet together.",
                "Place your palms under your shoulders, elbows close to your torso.",
                "Inhale deeply and lift your chest off the floor using back muscles.",
                "Keep shoulders relaxed and hold comfortably for 15-30 seconds."
            ]
        },
        {
            "name": "Child's Pose (Balasana)",
            "difficulty": "Beginner",
            "category": "Restorative",
            "duration": "3-5 Minutes",
            "target_goal": ["Stress Relief", "Back Pain Relief"],
            "benefits": "Gently stretches lower back, hips, thighs, and knees; calms the mind and relieves tension.",
            "instructions": [
                "Kneel on the mat with big toes touching and knees wide apart.",
                "Exhale and lower your torso down between your thighs.",
                "Extend arms forward on the floor or rest them alongside your body.",
                "Rest your forehead on the mat and breathe deeply."
            ]
        },

        # INTERMEDIATE POSES
        {
            "name": "Adho Mukha Svanasana (Downward-Facing Dog)",
            "difficulty": "Intermediate",
            "category": "Inversion",
            "duration": "2-4 Minutes",
            "target_goal": ["Weight Loss", "Flexibility", "Back Pain Relief"],
            "benefits": "Energizes the body, stretches hamstrings and calves, strengthens arms and core.",
            "instructions": [
                "Start on hands and knees with wrists under shoulders and knees under hips.",
                "Tuck toes and lift knees off mat, raising hips toward the ceiling to form an inverted V shape.",
                "Press hands firmly into mat, broaden shoulders, and push heels gently toward the floor.",
                "Hold for 5-8 deep breaths."
            ]
        },
        {
            "name": "Virabhadrasana II (Warrior II)",
            "difficulty": "Intermediate",
            "category": "Standing / Strength",
            "duration": "2-3 Minutes",
            "target_goal": ["Weight Loss", "Flexibility", "General Fitness"],
            "benefits": "Strengthens legs and ankles, opens chest and shoulders, builds stamina and concentration.",
            "instructions": [
                "Stand with feet wide apart (about 3-4 feet). Turn right foot out 90 degrees and left foot slightly in.",
                "Raise arms parallel to floor, palms facing down.",
                "Bend right knee over right ankle, keeping thigh parallel to floor.",
                "Turn head and gaze over right fingertips. Hold for 30-60 seconds."
            ]
        },
        {
            "name": "Setu Bandhasana (Bridge Pose)",
            "difficulty": "Intermediate",
            "category": "Supine Backbend",
            "duration": "2-3 Minutes",
            "target_goal": ["Back Pain Relief", "Stress Relief", "Flexibility"],
            "benefits": "Stretches chest, neck, and spine; relieves back stress, stimulates thyroid glands.",
            "instructions": [
                "Lie on your back, knees bent, feet hip-width apart flat on the mat.",
                "Arms alongside body with palms down.",
                "Press feet into floor, inhale, and lift hips toward ceiling.",
                "Clasp hands under back and press shoulders firmly down. Hold for 30-60 seconds."
            ]
        },

        # ADVANCED POSES
        {
            "name": "Sirsasana (Headstand)",
            "difficulty": "Advanced",
            "category": "Inversion",
            "duration": "1-3 Minutes",
            "target_goal": ["Flexibility", "Stress Relief", "General Fitness"],
            "benefits": "Calms brain, reduces stress, strengthens shoulders, core, and arms, improves circulation.",
            "instructions": [
                "Interlock fingers and place forearms on mat, elbows shoulder-width apart.",
                "Place crown of head on floor inside interlocked hands.",
                "Lift hips, walk feet close to head, then slowly lift legs straight up perpendicular to floor.",
                "Engage core firmly. Only practice near a wall or under instructor supervision."
            ]
        },
        {
            "name": "Bakasana (Crow Pose)",
            "difficulty": "Advanced",
            "category": "Arm Balance",
            "duration": "1-2 Minutes",
            "target_goal": ["Weight Loss", "Flexibility"],
            "benefits": "Builds exceptional upper body strength, tone abdominal muscles, improves focus and balance.",
            "instructions": [
                "Squat down with feet together and palms flat on mat shoulder-width apart.",
                "Bend elbows slightly, place knees on back of upper triceps.",
                "Shift weight forward onto hands, lift feet off floor, and balance.",
                "Gaze slightly forward and hold for 15-30 seconds."
            ]
        }
    ]

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        self.db = db_manager

    @classmethod
    def get_all_poses(cls) -> List[Dict[str, Any]]:
        """
        Returns full list of available yoga poses.
        """
        return cls.POSES_DATA

    @classmethod
    def get_poses_by_difficulty(cls, difficulty: str) -> List[Dict[str, Any]]:
        """
        Filters poses by difficulty tier (Beginner, Intermediate, Advanced).
        """
        if difficulty == "All":
            return cls.POSES_DATA
        return [p for p in cls.POSES_DATA if p['difficulty'].lower() == difficulty.lower()]

    @classmethod
    def get_poses_by_goal(cls, goal: str) -> List[Dict[str, Any]]:
        """
        Filters poses relevant to a specific user fitness or health goal.
        """
        return [p for p in cls.POSES_DATA if goal in p['target_goal']]

    def log_practice(self, user_id: int, date_str: str, pose_name: str, 
                     difficulty: str, duration_mins: int, notes: str = "") -> bool:
        """
        Logs a yoga practice session into the database.
        """
        if self.db:
            return self.db.log_yoga_session(
                user_id=user_id,
                date_str=date_str,
                pose_name=pose_name,
                difficulty=difficulty,
                duration_mins=duration_mins,
                notes=notes
            )
        return False
