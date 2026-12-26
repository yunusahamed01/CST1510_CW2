
"""
pages/2_Dashboard.py - Three different dashboards.
"""

import streamlit as st
import pandas as pd
from pathlib import Path

from app_model.db import connect_database
from app_model.records import get_all_records

st.set_page_config(page_title="Dashboard", layout="wide")
from app_model.session import require_login
require_login()

st.title("Dashboard")
st.write("Choose a dashboard to explore the data.")

# Dashboard selection
if "selected_dashboard" not in st.session_state:
    st.session_state["selected_dashboard"] = "Earthquake"

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🌍 Earthquake")
    st.write("Explore earthquake records, magnitude and depth.")
    if st.button("Open Earthquake", use_container_width=True):
        st.session_state["selected_dashboard"] = "Earthquake"

with col2:
    st.subheader("🎬 Movies")
    st.write("Explore movie ratings, genres and release years.")
    if st.button("Open Movies", use_container_width=True):
        st.session_state["selected_dashboard"] = "Movies"

with col3:
    st.subheader("🎓 Students")
    st.write("Explore study hours, attendance and exam scores.")
    if st.button("Open Students", use_container_width=True):
        st.session_state["selected_dashboard"] = "Students"


st.divider()

# Load selected dataset
selected = st.session_state["selected_dashboard"]

if selected == "Earthquake":

    st.header("Earthquake Dashboard")

    conn = connect_database()
    df = get_all_records(conn)
    conn.close()

    if df.empty:
        st.info("The earthquake database is empty.")
        st.stop()

    text_columns = list(df.select_dtypes(exclude="number").columns)
    number_columns = [
        c for c in df.select_dtypes("number").columns
        if c != "row_id"
    ]

    category = st.sidebar.selectbox("Group by", text_columns)
    value = st.sidebar.selectbox("Measure", number_columns)

    choices = sorted(df[category].dropna().unique())

    chosen = st.sidebar.multiselect(
        f"Show these {category} values",
        choices,
        default=choices
    )

    df = df[df[category].isin(chosen)].dropna(subset=[value])

    if df.empty:
        st.warning("No rows match these filters.")
        st.stop()

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Records", len(df))
    c2.metric(f"Average {value}", round(df[value].mean(), 2))
    c3.metric(f"Highest {value}", df[value].max())

    left, right = st.columns(2)

    left.subheader(f"Records per {category}")
    left.bar_chart(df[category].value_counts())

    right.subheader(f"Average {value} per {category}")
    right.bar_chart(df.groupby(category)[value].mean())

    st.subheader(f"{value} Trend")
    st.line_chart(df[value].reset_index(drop=True))


elif selected == "Movies":

    st.header("Movies Dashboard")

    file_path = Path(__file__).resolve().parent.parent / "DATA" / "Movies_Sample.csv"
    df = pd.read_csv(file_path)

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Movies", len(df))
    c2.metric("Average Rating", round(df["Rating"].mean(), 2))
    c3.metric("Highest Rating", df["Rating"].max())

    st.subheader("Average Rating by Genre")
    st.bar_chart(df.groupby("Genre")["Rating"].mean())

    st.subheader("Movies Released Each Year")
    st.bar_chart(df["Release_Year"].value_counts().sort_index())

    st.subheader("Movie Ratings")
    st.line_chart(df["Rating"].reset_index(drop=True))


else:

    st.header("Student Study Performance Dashboard")

    file_path = Path(__file__).resolve().parent.parent / "DATA" / "Student_Study_Performance.csv"
    df = pd.read_csv(file_path)

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Students", len(df))
    c2.metric("Average Study Hours", round(df["Study_Hours"].mean(), 2))
    c3.metric("Average Exam Score", round(df["Exam_Score"].mean(), 2))

    df["Study_Hours_Group"] = pd.cut(
        df["Study_Hours"],
        bins=[0, 2, 4, 6, 8],
        labels=["0-2 Hours", "2-4 Hours", "4-6 Hours", "6-8 Hours"],
        include_lowest=True
    )

    st.subheader("Average Exam Score by Study Hours")
    st.bar_chart(
        df.groupby("Study_Hours_Group", observed=False)["Exam_Score"].mean()
    )

    st.subheader("Attendance vs Exam Score")
    st.scatter_chart(
        df,
        x="Attendance_Percentage",
        y="Exam_Score"
    )

    st.subheader("Study Hours vs Exam Score")
    st.scatter_chart(
        df,
        x="Study_Hours",
        y="Exam_Score"
    )
