
"""
pages/4_Ask_AI.py - Week 12: chat with an AI about your data.
"""

import os

import pandas as pd
import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()


def find_api_key():
    """Look in an environment variable first, then in secrets.toml."""
    key = os.environ.get("AI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:
        return None


st.title("Ask AI about your data")
st.caption(f"Provider: {AI_PROVIDER}")

api_key = find_api_key()

if not api_key:
    st.info(
        "This page needs an API key.\n\n"
        "1. Get a free key at console.groq.com (or use an OpenAI key).\n"
        "2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.\n"
        "3. Paste your key in it, then restart the app."
    )
    st.stop()


# Choose which dataset the AI should use.
selected_dataset = st.selectbox(
    "Choose a dataset",
    [
        "Earthquake",
        "Movies",
        "Student Study Performance"
    ]
)


# Load the selected dataset.
if selected_dataset == "Earthquake":
    conn = connect_database()
    df = get_all_records(conn)
    conn.close()

elif selected_dataset == "Movies":
    df = pd.read_csv("DATA/Movies_Sample.csv")

else:
    df = pd.read_csv("DATA/Student_Study_Performance.csv")


if df.empty:
    st.info("This dataset is empty.")
    st.stop()


st.write(f"Currently selected: **{selected_dataset}**")
st.write(f"Number of records: **{len(df)}**")


# Keep a separate chat for each dataset.
chat_key = "chat_" + selected_dataset

if chat_key not in st.session_state:
    st.session_state[chat_key] = []


# Display previous messages.
for message in st.session_state[chat_key]:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# Ask a question.
question = st.chat_input(
    "Ask a question about this dataset",
    key="question_" + selected_dataset
)

if question:
    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Thinking..."):
        answer = ask_ai(
            question,
            df,
            api_key,
            st.session_state[chat_key]
        )

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state[chat_key] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]


# Clear the selected dataset's chat.
if st.session_state[chat_key] and st.button("Clear chat"):
    st.session_state[chat_key] = []
    st.rerun()
