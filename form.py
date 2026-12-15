import streamlit as st
st.title("User Registration Form")

with st.form("registration_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Register")

if submitted:
    st.success(f"User {username} registered successfully!")
if "registered" not in st.session_state:
    st.session_state.registered = False

