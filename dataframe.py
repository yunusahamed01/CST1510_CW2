import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "Device": ["Router", "Switch", "Access Point"],
    "Status": ["Online", "Online", "Offline"],
})

st.dataframe(df)
st.table(df.head(2))
st.metric("Devices online", 11, delta=-1)

st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")

options = ["all"] + sorted(df["type"].unique())
chosen = st.selectbox("Type", options)

filtered = df if chosen == "all" else df[df["type"] == chosen]
st.dataframe(filtered)