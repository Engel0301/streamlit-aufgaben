import streamlit as st

st.title("Aufgabe 2 - Zähler-App")

# Falscher Ansatz ohne Session State:
# count = 0
# if st.button("Hochzählen"):
#     count += 1
# st.write("Zähler:", count)

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Hochzählen"):
    st.session_state.count += 1

if st.button("Reset"):
    st.session_state.count = 0

st.write("Zähler:", st.session_state.count)