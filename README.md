# Piattaforma di analisi macroeconomica

Applicazione web per consultare gli indicatori macroeconomici di Italia, Germania, Francia e Spagna nel periodo 2020–2024.

**[Apri la dashboard](https://piattaforma-macroeconomica.streamlit.app)**

### Architettura e gestione dei dati

Il progetto utilizza **PostgreSQL su Neon** come database e **Cube Cloud** per la progettazione e l'esposizione del modello semantico (*Semantic Layer*).

I dati provengono dalla **World Bank API** e riguardano Italia, Germania, Francia e Spagna, con frequenza annuale dal 2020 al 2024. Gli indicatori considerati sono PIL a prezzi correnti, inflazione e popolazione.

Il database adotta una struttura relazionale normalizzata, composta da due tabelle dimensionali (`paesi` e `indicatori`) e una tabella dei fatti (`osservazioni`), collegate tramite chiavi primarie e chiavi esterne.

L'acquisizione, la trasformazione e il caricamento dei dati sono realizzati in Python su Google Colab, utilizzando Pandas e `psycopg`. La gestione delle credenziali avviene attraverso sistemi di gestione dei Secrets.

Il modello semantico è sviluppato con Cube Cloud e comprende dimensioni, misure, relazioni e viste dedicate all'analisi dei dati. L'accesso alle metriche e alle dimensioni avviene attraverso le API REST di Cube.

### Applicazione web

L'applicazione web è sviluppata in **Python con Streamlit** e consente di consultare gli indicatori economici attraverso il Semantic Layer di Cube Cloud.

L'interfaccia presenta i dati in una tabella interattiva e offre filtri per Paese, indicatore e intervallo temporale.

L'applicazione è pubblicata su **Streamlit Community Cloud** ed è accessibile pubblicamente tramite browser.
