import streamlit as st
import pandas as pd

st.title("Esempio con Streamlit")

numero = st.slider("Seleziona un valore", min_value=1, max_value=100, value=25)
df = pd.DataFrame({"valore": [numero, numero * 2, numero * 3]})

st.write("Risultato calcolato:", numero * 2)
st.line_chart(df)
