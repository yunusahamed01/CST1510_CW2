
"""
pages/1_Data.py - View, search and sort all datasets.
"""

import streamlit as st
import pandas as pd
from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")

# Create three visible tabs
earthquake_tab, movies_tab, student_tab = st.tabs([
    "Earthquake",
    "Movies",
    "Student Study Performance"
])


# ---------------- EARTHQUAKE DATA ----------------

with earthquake_tab:

    conn = connect_database()

    try:
        df = get_all_records(conn)
        total_records = count_records(conn)
    except Exception:
        st.info("Run python load_data.py to load the earthquake data.")
        conn.close()
        st.stop()

    left, right = st.columns([1, 2])

    search_column = left.selectbox(
        "Search in column",
        get_columns(conn),
        key="earthquake_search"
    )

    search_text = right.text_input(
        "Contains",
        key="earthquake_text"
    )

    if search_text:
        df = search_records(conn, search_column, search_text)

    conn.close()

    if not df.empty:

        sort_column = st.selectbox(
            "Sort by",
            df.columns,
            key="earthquake_sort"
        )

        largest_first = st.checkbox(
            "Largest first",
            value=True,
            key="earthquake_order"
        )

        df = df.sort_values(
            sort_column,
            ascending=not largest_first
        )

        st.caption(f"Showing {len(df)} of {total_records} rows")
        st.dataframe(df, hide_index=True)

    else:
        st.warning("No matching records found.")


# ---------------- MOVIES DATA ----------------

with movies_tab:

    st.subheader("Movies Data")

    file_path = Path(__file__).resolve().parent.parent / "DATA" / "Movies_Sample.csv"
    df = pd.read_csv(file_path)

    left, right = st.columns([1, 2])

    search_column = left.selectbox(
        "Search in column",
        df.columns,
        key="movies_search"
    )

    search_text = right.text_input(
        "Contains",
        key="movies_text"
    )

    if search_text:
        df = df[
            df[search_column].astype(str).str.contains(
                search_text, case=False, na=False
            )
        ]

    if not df.empty:

        sort_column = st.selectbox(
            "Sort by",
            df.columns,
            key="movies_sort"
        )

        largest_first = st.checkbox(
            "Largest first",
            value=True,
            key="movies_order"
        )

        df = df.sort_values(
            sort_column,
            ascending=not largest_first
        )

        st.caption(f"Showing {len(df)} of 60 rows")
        st.dataframe(df, hide_index=True)

    else:
        st.warning("No matching movies found.")


# ---------------- STUDENT DATA ----------------

with student_tab:

    st.subheader("Student Study Performance Data")

    file_path = Path(__file__).resolve().parent.parent / "DATA" / "Student_Study_Performance.csv"
    df = pd.read_csv(file_path)

    left, right = st.columns([1, 2])

    search_column = left.selectbox(
        "Search in column",
        df.columns,
        key="student_search"
    )

    search_text = right.text_input(
        "Contains",
        key="student_text"
    )

    if search_text:
        df = df[
            df[search_column].astype(str).str.contains(
                search_text, case=False, na=False
            )
        ]

    if not df.empty:

        sort_column = st.selectbox(
            "Sort by",
            df.columns,
            key="student_sort"
        )

        largest_first = st.checkbox(
            "Largest first",
            value=True,
            key="student_order"
        )

        df = df.sort_values(
            sort_column,
            ascending=not largest_first
        )

        st.caption(f"Showing {len(df)} of 130 rows")
        st.dataframe(df, hide_index=True)

    else:
        st.warning("No matching students found.")
