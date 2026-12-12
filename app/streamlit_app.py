import streamlit as st
import os
import requests
import json

CUBE_API_URL = "https://youngest-sole.aws-eu-central-1.cubecloudapp.dev/cubejs-api/v1"
CUBE_API_TOKEN = os.environ.get("CUBE_API_TOKEN")

st.set_page_config(
    page_title="Piattaforma di analisi macroeconomica",
    page_icon="📊",
    layout="wide"
)

st.title("Piattaforma di analisi macroeconomica")

st.write(
    "Esplora gli indicatori macroeconomici di Italia, Germania, "
    "Francia e Spagna."
)

st.info("Dashboard in fase di sviluppo.")

st.sidebar.header("Filtri")

paese = st.sidebar.selectbox(
    "Seleziona un Paese",
    ["Italia", "Germania", "Francia", "Spagna"]
)

st.write(f"Paese selezionato: {paese}")

anno_iniziale = st.sidebar.selectbox(
    "Anno iniziale",
    [2020, 2021, 2022, 2023, 2024],
    index=0
)

anno_finale = st.sidebar.selectbox(
    "Anno finale",
    [2020, 2021, 2022, 2023, 2024],
    index=4
)

indicatore = st.sidebar.selectbox(
    "Seleziona un indicatore",
    ["PIL", "Inflazione", "Popolazione"]
)

st.write(f"Indicatore selezionato: {indicatore}")

query = {
    "measures": [
        "analisi_macroeconomica.pil_totale_usd"
    ],
    "dimensions": [
        "analisi_macroeconomica.year",
        "analisi_macroeconomica.paesi_country_name_it"
    ],
    "filters": [
        {
            "member": "analisi_macroeconomica.paesi_country_name_it",
            "operator": "equals",
            "values": [paese]
        },
        {
            "member": "analisi_macroeconomica.year",
            "operator": "gte",
            "values": [anno_iniziale]
        },
        {
            "member": "analisi_macroeconomica.year",
            "operator": "lte",
            "values": [anno_finale]
        }     
    ],
    "limit": 100
}

try:
    risposta = requests.get(
        f"{CUBE_API_URL}/load",
        headers={"Authorization": CUBE_API_TOKEN},
        params={"query": json.dumps(query)},
        timeout=30
    )

    risposta.raise_for_status()
    dati = risposta.json()

    st.subheader("PIL per Paese e anno")
    st.dataframe(dati["data"])

except requests.exceptions.RequestException as errore:
    st.error(f"Errore nella richiesta a Cube Cloud: {errore}")

