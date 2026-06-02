import streamlit as st
import pandas as pd
from pathlib import Path

st.title("Mini-Dashboard: Verkaufszahlen")

@st.cache_data
def lade_daten():
    dateipfad = Path(__file__).parent / "verkaeufe.csv"
    return pd.read_csv(dateipfad)

df = lade_daten()

produktwahl = st.selectbox("Produkt auswählen", df["Produkt"].unique())

gefiltert = df[df["Produkt"] == produktwahl]

col1, col2 = st.columns(2)
col1.metric("Durchschnitt Umsatz", f"{gefiltert['Umsatz'].mean():.2f}")
col2.metric("Maximaler Umsatz", f"{gefiltert['Umsatz'].max():.2f}")

st.dataframe(gefiltert)