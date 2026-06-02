import streamlit as st

st.title("Meine erste Streamlit-App")

name = st.text_input("Wie heißt du?")
alter = st.slider("Wie alt bist du?", 10, 100, 18)

# Streamlit führt das Skript bei jeder Änderung eines Widgets neu aus.
# Deshalb wird die Ausgabe nach jeder Eingabe oder Slider-Bewegung aktualisiert.
if name:
    if alter >= 18:
        st.success(f"Hallo {name}, du bist volljährig.")
    else:
        st.warning(f"Hallo {name}, du bist noch nicht volljährig.")
else:
    st.info("Bitte gib zuerst deinen Namen ein.")
