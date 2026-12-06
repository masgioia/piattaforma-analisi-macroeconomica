### Architettura e gestione dei dati

Il progetto utilizza **PostgreSQL su Neon** come database e **Cube Cloud** per la progettazione del modello semantico (Semantic Layer).

I dati provengono dalla **World Bank API** e riguardano Italia, Germania, Francia e Spagna, con frequenza annuale dal 2020 al 2024. Gli indicatori considerati sono PIL a prezzi correnti, inflazione e popolazione.

Il database adotta una struttura relazionale normalizzata, composta da due tabelle dimensionali (`paesi` e `indicatori`) e una tabella dei fatti (`osservazioni`), collegate tramite chiavi primarie e chiavi esterne.

L'acquisizione e la trasformazione dei dati sono realizzate in Python su Google Colab, con caricamento su PostgreSQL tramite `psycopg`. La gestione delle credenziali avviene attraverso i Secrets di Colab.
