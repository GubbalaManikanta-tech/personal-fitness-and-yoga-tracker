"""
charts.py - Data Visualization Module for Personal Fitness & Yoga Tracker

This module provides reusable charting utilities using Plotly Express / Graph Objects 
and Matplotlib to visualize calories burned, hydration progress, sleep distribution, 
and exercise breakdowns.

Demonstrates:
- Data visualization best practices
- Integration with Pandas DataFrames
- Custom styling, colors, and layout configurations
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
from typing import List, Dict, Any, Tuple


def build_calories_trend_chart(activities_df: pd.DataFrame) -> go.Figure:
    """
    Builds an interactive Plotly line chart illustrating daily calories burned over time.
    """
    if activities_df.empty:
        fig = go.Figure()
        fig.add_annotation(text="No activity data available yet.", showarrow=False, font=dict(size=16))
        return fig

    # Group by date and sum calories
    daily_calories = activities_df.groupby("date")["calories_burned"].sum().reset_index()
    daily_calories["date"] = pd.to_datetime(daily_calories["date"])
    daily_calories = daily_calories.sort_values("date")

    fig = px.line(
        daily_calories,
        x="date",
        y="calories_burned",
        markers=True,
        title="🔥 Daily Calories Burned Trend",
        labels={"date": "Date", "calories_burned": "Calories (kcal)"},
        color_discrete_sequence=["#EF4444"]
    )
    fig.update_layout(
        template="plotly_white",
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="Date",
        yaxis_title="Calories Burned (kcal)"
    )
    return fig


def build_water_intake_chart(water_df: pd.DataFrame) -> go.Figure:
    """
    Builds an interactive Plotly bar chart displaying water intake vs target goal.
    """
    if water_df.empty:
        fig = go.Figure()
        fig.add_annotation(text="No water intake data logged yet.", showarrow=False, font=dict(size=16))
        return fig

    water_df["date"] = pd.to_datetime(water_df["date"])
    water_df = water_df.sort_values("date")

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=water_df["date"].dt.strftime("%Y-%m-%d"),
        y=water_df["water_ml"],
        name="Logged Intake (ml)",
        marker_color="#3B82F6"
    ))
    fig.add_trace(go.Scatter(
        x=water_df["date"].dt.strftime("%Y-%m-%d"),
        y=water_df["daily_goal_ml"],
        name="Daily Target (ml)",
        mode="lines+markers",
        line=dict(color="#10B981", width=3, dash="dash")
    ))
    fig.update_layout(
        title="💧 Daily Water Intake vs Target",
        template="plotly_white",
        xaxis_title="Date",
        yaxis_title="Volume (ml)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig


def build_activity_distribution_pie(activities_df: pd.DataFrame) -> go.Figure:
    """
    Builds a Plotly donut pie chart depicting proportion of activity types (Walking, Running, etc.).
    """
    if activities_df.empty:
        fig = go.Figure()
        fig.add_annotation(text="No activities logged.", showarrow=False, font=dict(size=16))
        return fig

    breakdown = activities_df["activity_type"].value_counts().reset_index()
    breakdown.columns = ["activity_type", "count"]

    fig = px.pie(
        breakdown,
        values="count",
        names="activity_type",
        title="🏃 Workout Type Breakdown",
        hole=0.4,
        color_discrete_sequence=["#0F766E", "#3B82F6", "#F59E0B", "#8B5CF6"]
    )
    fig.update_layout(
        template="plotly_white",
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig


def build_matplotlib_sleep_summary(activities_df: pd.DataFrame) -> plt.Figure:
    """
    Builds a Matplotlib bar chart showing sleep hours recorded across recent dates.
    Demonstrates Matplotlib usage alongside Plotly.
    """
    fig, ax = plt.subplots(figsize=(6, 3.5))

    if activities_df.empty or "sleep_hours" not in activities_df.columns:
        ax.text(0.5, 0.5, "No Sleep Data Recorded", ha='center', va='center', fontsize=12)
        ax.axis('off')
        return fig

    df_sleep = activities_df[["date", "sleep_hours"]].drop_duplicates(subset=["date"]).sort_values("date").tail(7)
    
    bars = ax.bar(df_sleep["date"], df_sleep["sleep_hours"], color="#8B5CF6", width=0.5, edgecolor="#5B21B6")
    ax.axhline(7.0, color="#10B981", linestyle="--", linewidth=1.5, label="Recommended (7 hrs)")

    ax.set_title("😴 Nightly Sleep Tracker (Last 7 Days)", fontsize=11, fontweight='bold', pad=10)
    ax.set_xlabel("Date", fontsize=9)
    ax.set_ylabel("Sleep Duration (Hours)", fontsize=9)
    ax.set_ylim(0, 12)
    plt.xticks(rotation=30, ha='right', fontsize=8)
    plt.yticks(fontsize=8)
    ax.legend(loc="upper right", fontsize=8)
    ax.grid(axis='y', linestyle=':', alpha=0.6)
    plt.tight_layout()

    return fig
