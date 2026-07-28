"""
report.py - Weekly Report Generation Module for Personal Fitness & Yoga Tracker

This module provides functions to generate downloadable PDF summary reports 
using ReportLab and export historical datasets into CSV format.

Demonstrates:
- ReportLab PDF document layout and flowables
- Table formatting and visual styling
- File operations (CSV writing and binary stream handling)
"""

import os
import pandas as pd
from typing import Dict, List, Any, Optional
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors


def generate_weekly_pdf_report(user_profile: Dict[str, Any], 
                                activities: List[Dict[str, Any]], 
                                water_logs: List[Dict[str, Any]], 
                                yoga_logs: List[Dict[str, Any]], 
                                output_path: str = "weekly_report.pdf") -> str:
    """
    Generates a structured PDF weekly health report for a user using ReportLab.
    """
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        'RepTitle', parent=styles['Heading1'],
        fontName='Helvetica-Bold', fontSize=22, leading=26,
        textColor=colors.HexColor('#0F766E'), alignment=1, spaceAfter=8
    )

    section_style = ParagraphStyle(
        'RepSection', parent=styles['Heading2'],
        fontName='Helvetica-Bold', fontSize=14, leading=18,
        textColor=colors.HexColor('#1E293B'), spaceBefore=14, spaceAfter=8
    )

    body_style = ParagraphStyle(
        'RepBody', parent=styles['Normal'],
        fontName='Helvetica', fontSize=9, leading=13,
        textColor=colors.HexColor('#334155')
    )

    header_cell = ParagraphStyle(
        'HCell', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=9, textColor=colors.white, alignment=1
    )

    elements = []

    # Title & Header
    elements.append(Paragraph("PERSONAL FITNESS & YOGA TRACKER", title_style))
    elements.append(Paragraph("WEEKLY WELLNESS & PROGRESS REPORT", ParagraphStyle('Sub', parent=title_style, fontSize=12, leading=15, textColor=colors.HexColor('#64748B'))))
    elements.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0F766E'), spaceAfter=12))

    # User Profile Info
    user_name = user_profile.get("full_name", "Valued Member")
    age = user_profile.get("age", "N/A")
    gender = user_profile.get("gender", "N/A")
    height = user_profile.get("height_cm", "N/A")
    weight = user_profile.get("weight_kg", "N/A")
    goal = user_profile.get("fitness_goal", "General Wellness")

    profile_text = (
        f"<b>Member Name:</b> {user_name} &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"<b>Age:</b> {age} &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"<b>Gender:</b> {gender}<br/>"
        f"<b>Height:</b> {height} cm &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"<b>Weight:</b> {weight} kg &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"<b>Primary Fitness Goal:</b> {goal}"
    )
    elements.append(Paragraph(profile_text, body_style))
    elements.append(Spacer(1, 10))

    # Summary Statistics
    total_cals = sum(a.get("calories_burned", 0) for a in activities)
    total_dist = sum(a.get("distance_km", 0) for a in activities)
    total_water = sum(w.get("water_ml", 0) for w in water_logs)
    yoga_count = len(yoga_logs)

    stats_data = [
        [
            Paragraph("<b>Metric</b>", header_cell),
            Paragraph("<b>Weekly Cumulative Total</b>", header_cell),
            Paragraph("<b>Daily Average</b>", header_cell)
        ],
        [Paragraph("Calories Burned", body_style), Paragraph(f"{round(total_cals, 1)} kcal", body_style), Paragraph(f"{round(total_cals/7, 1) if activities else 0} kcal/day", body_style)],
        [Paragraph("Distance Covered", body_style), Paragraph(f"{round(total_dist, 1)} km", body_style), Paragraph(f"{round(total_dist/7, 1) if activities else 0} km/day", body_style)],
        [Paragraph("Water Consumed", body_style), Paragraph(f"{total_water} ml ({round(total_water/1000, 2)} L)", body_style), Paragraph(f"{round(total_water/7, 0) if water_logs else 0} ml/day", body_style)],
        [Paragraph("Yoga Sessions Logged", body_style), Paragraph(f"{yoga_count} sessions", body_style), Paragraph(f"{round(yoga_count/7, 1)} sessions/day", body_style)]
    ]

    t_stats = Table(stats_data, colWidths=[180, 180, 180])
    t_stats.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0F766E')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))

    elements.append(Paragraph("📊 Summary Performance Overview", section_style))
    elements.append(t_stats)
    elements.append(Spacer(1, 10))

    # Activity Table
    elements.append(Paragraph("🏃 Workout & Activity History", section_style))
    act_data = [[Paragraph("<b>Date</b>", header_cell), Paragraph("<b>Activity</b>", header_cell), Paragraph("<b>Duration</b>", header_cell), Paragraph("<b>Calories</b>", header_cell)]]
    
    if activities:
        for a in activities[:7]:
            act_data.append([
                Paragraph(str(a.get("date", "")), body_style),
                Paragraph(str(a.get("activity_type", "")), body_style),
                Paragraph(f"{a.get('duration_minutes', 0)} mins", body_style),
                Paragraph(f"{a.get('calories_burned', 0)} kcal", body_style)
            ])
    else:
        act_data.append([Paragraph("No activities recorded", body_style), Paragraph("-", body_style), Paragraph("-", body_style), Paragraph("-", body_style)])

    t_act = Table(act_data, colWidths=[120, 140, 140, 140])
    t_act.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3B82F6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    elements.append(t_act)
    elements.append(Spacer(1, 10))

    # Communicative Summary & Conclusion
    elements.append(Paragraph("🌿 Health & Wellness Advice", section_style))
    advice_text = (
        "<b>Communicative Health Advice:</b> Outstanding dedication! Maintaining regular physical activity, "
        "mindful yoga sessions, and adequate hydration contributes significantly to long-term vitality, stress reduction, "
        "and metabolic health. Continue tracking your progress daily to stay aligned with your fitness goals!"
    )
    elements.append(Paragraph(advice_text, body_style))

    doc.build(elements)
    return output_path


def export_user_data_to_csv(data: List[Dict[str, Any]], filename: str) -> str:
    """
    Exports a list of dictionary records to a CSV file using Pandas.
    """
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    return filename
