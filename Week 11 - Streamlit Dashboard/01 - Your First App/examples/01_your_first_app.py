"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run:  streamlit run 01_your_first_app.py
"""

import streamlit as st

# --- 1. st.title, st.header, st.write - the basics ------------------

st.title("Ops Console")
st.header("Welcome")
st.write("This app monitors real repository data.")

st.title("Widgets - text input, Button, slider usage")
st.write("This app demonstrates some basic Streamlit widgets.")
st.write("You can enter your name, click a button, and move a slider.")

# --- 2. Markdown works too ------------------------------------------

st.markdown("**Bold**, *italic*, and `code` all work here.")


# --- 3. st.write is the swiss-army display tool ----------------------
# It handles text, numbers, dicts, lists - almost anything - without you
# needing to pick a specific function.

st.write("It handles text, numbers,")
st.write({"repos": 5, "flagged": 2})
st.write([1, 2, 3])

#slider
value = st.slider("Slider", 0, 100,10,5)
st.write("Choose your value: ", value)


# --- 4. Every st.something() call draws one element, top to bottom -------
# Your script runs like a normal Python file, start to finish - each line
# that calls streamlit adds one more thing to the page, in order.

st.write("This line...")
st.write("...comes after the one above, on the page, exactly like the code.")


# --- 5. Same idea, three fields ---------------------------------------------
# Same st.write() page, three audiences who never need to run any Python.

st.write("A dashboard someone can open without running any Python themselves.")  # AI / Data Science
st.write("An incident console a non-technical colleague can actually use.")       # Cyber Security
st.write("A status page anyone on the team can check, not just you.")             # IT



import streamlit as st
name = st.text_input("Enter Your name:")
if "count" not in st.session_state:
    st.session_state.count = 0
if st.button("Add number"):
    st.session_state.count +=1

st.write(" Your name:", name)
st.write("Counter:", st.session_state.count)

# --- TRY IT ------------------------------------------------------------------
# 1. Run this file with `streamlit run 01_your_first_app.py` and watch it
#    open in your browser.
# 2. Add your own st.title() and two st.write() calls below the existing ones.
# 3. Change some text and save the file - Streamlit offers to rerun. Try it.