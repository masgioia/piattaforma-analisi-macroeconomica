import streamlit as st
import os
import requests
import json
import pandas as pd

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

misure = {
    "PIL": "analisi_macroeconomica.pil_totale_usd",
    "Inflazione": "analisi_macroeconomica.inflazione_media_semplice",
    "Popolazione": "analisi_macroeconomica.popolazione_totale"
}

query = {
    "measures": [
        misure[indicatore]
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

    st.subheader(f"{indicatore} per Paese e anno")

    df = pd.DataFrame(dati["data"])

    colonne = {
        "analisi_macroeconomica.year": "Anno",
        "analisi_macroeconomica.paesi_country_name_it": "Paese",
        "analisi_macroeconomica.pil_totale_usd": "PIL (USD)",
        "analisi_macroeconomica.inflazione_media_semplice": "Inflazione (%)",
        "analisi_macroeconomica.popolazione_totale": "Popolazione"
        }

    df = df.rename(columns=colonne)

    colonne_numeriche = [
    "PIL (USD)",
    "Inflazione (%)",
    "Popolazione"
    ]

    for colonna in colonne_numeriche:
        if colonna in df.columns:
            df[colonna] = pd.to_numeric(df[colonna])

    formati = {
    "PIL (USD)": "{:,.0f}",
    "Inflazione (%)": "{:.2f}%",
    "Popolazione": "{:,.0f}"
    }

    colonna_valore = {
        "PIL": "PIL (USD)",
        "Inflazione": "Inflazione (%)",
        "Popolazione": "Popolazione"
    }

    st.dataframe(
        df.style.format({
            colonna_valore[indicatore]: formati[colonna_valore[indicatore]]
        })
    )

except requests.exceptions.RequestException as errore:
    st.error(f"Errore nella richiesta a Cube Cloud: {errore}")


st.divider()

st.subheader("Fonte e metodologia")

st.markdown("""
**Fonte dei dati:** [Banca Mondiale (World Bank)](https://data.worldbank.org/),
database *World Development Indicators (WDI)*.

**Indicatori utilizzati:**
- PIL (USD correnti): `NY.GDP.MKTP.CD`
- Inflazione annua (%): `FP.CPI.TOTL.ZG`
- Popolazione: `SP.POP.TOTL`

**Periodo di riferimento:** 2020–2024.

**Licenza:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

La Banca Mondiale non approva né avalla questa applicazione o le elaborazioni presentate.
""")





