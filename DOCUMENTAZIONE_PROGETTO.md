# Documentazione del progetto

## Piattaforma di analisi macroeconomica

## 1. Panoramica

Il progetto consiste nella realizzazione di una piattaforma per l'acquisizione, la gestione e la consultazione di indicatori macroeconomici relativi a quattro Paesi europei: Italia, Germania, Francia e Spagna.

L'obiettivo è sviluppare una soluzione che integri diverse tecnologie e competenze:

- acquisizione automatizzata di dati da una fonte pubblica;
- trasformazione e validazione dei dati attraverso Python;
- archiviazione in un database relazionale PostgreSQL;
- progettazione di un modello semantico (*Semantic Layer*) con Cube;
- esposizione di metriche e dimensioni attraverso API REST;
- realizzazione di un'applicazione web interattiva con Streamlit;
- pubblicazione dell'applicazione online.

Il progetto utilizza l'analisi di alcuni indicatori macroeconomici come caso applicativo per sviluppare competenze nella progettazione di modelli semantici, nell'integrazione dei dati e nella realizzazione di soluzioni di Business Intelligence.

## 2. Architettura generale

L'architettura è composta da cinque livelli principali:

1. **Fonte dei dati:** World Bank API.
2. **Acquisizione e trasformazione:** Python e Pandas, eseguiti su Google Colab.
3. **Database:** PostgreSQL ospitato su Neon.
4. **Modello semantico:** Cube Cloud.
5. **Applicazione web:** Python e Streamlit, pubblicata su Streamlit Community Cloud.

Il flusso dei dati realizzato è il seguente:

```text
World Bank API
      |
      v
Python / Pandas
(Google Colab)
      |
      v
PostgreSQL
(Neon)
      |
      v
Cube Cloud
(Semantic Layer)
      |
      v
API REST
      |
      v
Applicazione Python
(Streamlit)
      |
      v
Interfaccia web
```

I diversi componenti sono ospitati su servizi cloud. Non è necessario installare software sul computer dell'utente per eseguire il processo di acquisizione, elaborazione e consultazione dei dati.

## 3. Fonte e caratteristiche dei dati

### 3.1 World Bank API

La fonte dei dati è la **World Bank API**, che consente di accedere gratuitamente agli indicatori statistici pubblicati dalla Banca Mondiale.

È stato utilizzato il dataset *World Development Indicators* (WDI), attraverso l'API pubblica della Banca Mondiale.

La richiesta API è stata configurata per recuperare i dati relativi a quattro Paesi, tre indicatori e cinque anni.

**Paesi inclusi:**

| Paese | Codice |
|---|---|
| Italia | ITA |
| Germania | DEU |
| Francia | FRA |
| Spagna | ESP |

**Indicatori inclusi:**

| Indicatore | Codice World Bank | Unità di misura |
|---|---|---|
| PIL a prezzi correnti | `NY.GDP.MKTP.CD` | Dollari USA |
| Inflazione annua dei prezzi al consumo | `FP.CPI.TOTL.ZG` | Percentuale |
| Popolazione totale | `SP.POP.TOTL` | Abitanti |

**Periodo di riferimento:** 2020–2024.

La frequenza delle osservazioni è annuale.

Il dataset comprende quindi:

- 4 Paesi;
- 3 indicatori;
- 5 anni;
- 60 osservazioni complessive.

### 3.2 Verifica della fonte

Prima di procedere con lo sviluppo è stata verificata la disponibilità dei dati attraverso una richiesta effettiva all'API.

Il test ha restituito:

- codice HTTP 200;
- 60 osservazioni;
- tutti e quattro i Paesi richiesti;
- tutti e tre gli indicatori;
- tutti gli anni dal 2020 al 2024;
- nessun valore mancante.

La verifica preventiva della documentazione, degli endpoint e della struttura dei dati ha consentito di validare la fonte prima di sviluppare il processo ETL.

## 4. Acquisizione e trasformazione dei dati

### 4.1 Ambiente di esecuzione

Il processo ETL (*Extract, Transform, Load*) è sviluppato in Python ed eseguito su Google Colab.

Le principali librerie utilizzate sono:

- **Requests:** per effettuare richieste HTTP all'API della Banca Mondiale;
- **Pandas:** per organizzare, trasformare e verificare i dati;
- **psycopg:** per connettersi a PostgreSQL e caricare le osservazioni.

### 4.2 Estrazione

La fase di estrazione consiste nell'invio di una richiesta HTTP all'endpoint della World Bank API.

La risposta contiene i metadati della richiesta e le osservazioni relative agli indicatori selezionati.

I dati vengono acquisiti in formato JSON e successivamente organizzati in un DataFrame Pandas.

### 4.3 Trasformazione e controlli

La fase di trasformazione comprende l'organizzazione dei dati nella struttura prevista dal database e la verifica della loro qualità.

I controlli effettuati comprendono:

- verifica del numero di osservazioni;
- verifica dei Paesi e degli indicatori restituiti;
- verifica del periodo temporale;
- controllo dei valori mancanti;
- conversione dei tipi di dato;
- predisposizione dei dati per il caricamento nel database.

### 4.4 Caricamento

Il caricamento viene effettuato su PostgreSQL attraverso la libreria `psycopg`.

Le operazioni di inserimento utilizzano parametri e transazioni, evitando di incorporare direttamente i valori dei dati nelle istruzioni SQL.

Le credenziali di accesso sono gestite attraverso i Secrets di Google Colab, senza inserirle nel codice sorgente.

## 5. Database PostgreSQL

### 5.1 Infrastruttura

Il database è ospitato su **Neon**, servizio cloud basato su PostgreSQL.

È stato creato uno schema dedicato denominato:

`rischi_bancari`

Il nome dello schema è un identificativo tecnico mantenuto nella configurazione esistente del database.

La struttura relazionale è composta da tre tabelle:

- `paesi`;
- `indicatori`;
- `osservazioni`.

### 5.2 Modello relazionale

Il database adotta una struttura normalizzata, distinguendo le informazioni descrittive dalle osservazioni numeriche.

**Tabella `paesi`**

Contiene le informazioni anagrafiche dei Paesi.

| Campo | Tipo | Descrizione |
|---|---|---|
| `country_code` | VARCHAR(3) | Codice del Paese, chiave primaria |
| `country_name_original` | VARCHAR(100) | Nome originale |
| `country_name_it` | VARCHAR(100) | Nome in italiano |

**Tabella `indicatori`**

Contiene le informazioni descrittive degli indicatori economici.

| Campo | Tipo | Descrizione |
|---|---|---|
| `indicator_code` | VARCHAR(30) | Codice dell'indicatore, chiave primaria |
| `indicator_name_original` | VARCHAR(255) | Nome originale |
| `indicator_name_it` | VARCHAR(255) | Nome in italiano |
| `unit_of_measure` | VARCHAR(50) | Unità di misura |
| `aggregation_rule` | VARCHAR(30) | Regola di aggregazione prevista |

**Tabella `osservazioni`**

Contiene i valori degli indicatori per ciascun Paese e anno.

| Campo | Tipo | Descrizione |
|---|---|---|
| `country_code` | VARCHAR(3) | Codice del Paese |
| `indicator_code` | VARCHAR(30) | Codice dell'indicatore |
| `year` | SMALLINT | Anno di riferimento |
| `value` | DECIMAL(25,6) | Valore dell'osservazione |

La tabella utilizza una chiave primaria composta da:

`(country_code, indicator_code, year)`

I campi `country_code` e `indicator_code` sono inoltre chiavi esterne verso le rispettive tabelle dimensionali.

### 5.3 Relazioni

Il modello relazionale prevede due relazioni uno-a-molti:

- un Paese può essere associato a molte osservazioni;
- un indicatore può essere associato a molte osservazioni.

La tabella `osservazioni` rappresenta quindi la tabella dei fatti, mentre `paesi` e `indicatori` rappresentano le tabelle dimensionali.

Questa struttura separa i valori numerici dalle informazioni descrittive e permette di estendere il dataset aggiungendo Paesi, indicatori e periodi temporali.

## 6. Modello semantico con Cube Cloud

### 6.1 Obiettivo

Il modello semantico è sviluppato con **Cube Cloud**.

Il Semantic Layer costituisce il livello intermedio tra il database e l'applicazione: definisce il significato delle dimensioni e delle metriche e mette a disposizione un'interfaccia coerente per interrogare i dati.

L'applicazione non deve quindi conoscere direttamente la struttura fisica del database né implementare autonomamente le regole di aggregazione.

### 6.2 Cubes

Sono stati definiti tre Cube:

- `osservazioni`;
- `paesi`;
- `indicatori`.

Il Cube `osservazioni` rappresenta la tabella dei fatti e contiene le dimensioni relative a Paese, indicatore e anno.

I Cube `paesi` e `indicatori` rappresentano le rispettive tabelle dimensionali.

Le relazioni sono definite attraverso le JOIN:

- `osservazioni` → `paesi`;
- `osservazioni` → `indicatori`.

Le relazioni sono di tipo `many_to_one`, perché ciascuna osservazione si riferisce a un solo Paese e a un solo indicatore, mentre ciascun elemento delle tabelle dimensionali può essere associato a molte osservazioni.

### 6.3 Dimensioni

Le dimensioni descrivono le caratteristiche attraverso cui è possibile filtrare, raggruppare e analizzare i dati.

Tra le principali dimensioni esposte dal modello figurano:

- anno;
- codice del Paese;
- nome del Paese in italiano;
- codice dell'indicatore;
- nome dell'indicatore in italiano;
- unità di misura;
- regola di aggregazione.

Le dimensioni descrittive delle tabelle `paesi` e `indicatori` sono rese disponibili attraverso le relazioni definite nel modello.

### 6.4 Misure

Le misure rappresentano i valori numerici calcolati a partire dalle osservazioni.

Sono state definite tre misure principali:

| Misura | Tipo di aggregazione | Descrizione |
|---|---|---|
| `pil_totale_usd` | SUM | Somma del PIL dei Paesi selezionati |
| `popolazione_totale` | SUM | Somma della popolazione dei Paesi selezionati |
| `inflazione_media_semplice` | AVG | Media aritmetica dei tassi di inflazione |

Ogni misura utilizza il campo `value` della tabella `osservazioni` e un filtro sul codice dell'indicatore corrispondente.

Le regole di aggregazione riflettono la natura dei dati:

- il PIL è un flusso economico annuale e può essere sommato tra Paesi nello stesso anno;
- la popolazione è uno stock e può essere sommata tra Paesi nello stesso anno;
- l'inflazione è un tasso percentuale e non deve essere sommata.

La misura dell'inflazione calcola una media aritmetica semplice dei tassi nazionali. Non rappresenta un tasso di inflazione aggregato ponderato sulla base del peso economico dei singoli Paesi.

È importante inoltre distinguere l'aggregazione tra Paesi da quella nel tempo. La presenza della dimensione `year` consente di ottenere risultati riferiti a un anno specifico. Una somma su più anni di PIL o popolazione produce un cumulato che non deve essere interpretato come il valore annuale di un singolo periodo.

### 6.5 View

È stata realizzata una View denominata:

`analisi_macroeconomica`

La View espone in un unico modello logico le dimensioni e le misure necessarie alla consultazione e all'analisi degli indicatori macroeconomici.

Include:

- le dimensioni del Cube `osservazioni`;
- le dimensioni descrittive del Cube `paesi`;
- le dimensioni descrittive del Cube `indicatori`;
- le tre misure economiche definite nel modello.

La View costituisce il punto di accesso principale per le interrogazioni semantiche e per la futura integrazione con l'applicazione.

## 7. Verifica del modello semantico

Prima dell'integrazione con l'applicazione sono stati eseguiti test funzionali attraverso Cube Cloud Workbooks.

I test hanno verificato:

- il calcolo delle tre misure;
- il raggruppamento dei risultati per anno;
- le relazioni tra osservazioni e Paesi;
- le relazioni tra osservazioni e indicatori;
- la possibilità di analizzare i dati per Paese e anno;
- la coerenza tra risultati aggregati e risultati di dettaglio.

Per ciascuna misura, i valori aggregati sono stati confrontati con quelli ottenuti elaborando i dati di dettaglio.

I risultati hanno confermato la correttezza delle aggregazioni implementate e il funzionamento delle relazioni tra i Cube.

## 8. Integrazione tramite API REST

### 8.1 Accesso alle API

Cube Cloud mette a disposizione le API REST per interrogare il modello semantico.

L'applicazione utilizzerà l'endpoint:

`/cubejs-api/v1/load`

L'applicazione Streamlit interroga l'endpoint `/load` specificando le misure e le dimensioni da restituire e i filtri selezionati dall'utente. Le interrogazioni fanno riferimento ai membri esposti dalla View `analisi_macroeconomica`.

### 8.2 Autenticazione

L'accesso alle API richiede un token di autenticazione.

Il token è gestito attraverso un sistema di Secrets e viene utilizzato esclusivamente nell'ambiente server dell'applicazione.

Non viene inserito nel repository GitHub né esposto nel codice eseguito dal browser.

### 8.3 Verifica dell'integrazione

L'integrazione è stata verificata inizialmente attraverso richieste HTTP eseguite in Python su Google Colab e successivamente nell'applicazione Streamlit pubblicata.

Sono stati testati:

- l'endpoint `/meta`, per consultare i membri esposti dal modello semantico;
- l'endpoint `/load`, per interrogare le misure e recuperare i risultati.

Le richieste all'API `/load` recuperano i dati in base alla misura selezionata e ai filtri applicati nell'interfaccia. Sono stati verificati il recupero dei dati e il funzionamento dei filtri per Paese e intervallo temporale.

I risultati restituiti dalle API sono stati confrontati con quelli ottenuti in Cube Cloud Workbooks e sono risultati coerenti.

La risposta JSON è stata inoltre trasformata in un DataFrame Pandas, con conversione dei tipi di dato e rinomina delle colonne per facilitarne l'elaborazione.

## 9. Applicazione web con Streamlit

### 9.1 Obiettivo

L'applicazione web costituisce il livello di presentazione del progetto. È sviluppata in Python con **Streamlit** e consente di consultare gli indicatori macroeconomici attraverso un'interfaccia accessibile da browser.

L'applicazione utilizza Cube Cloud come livello di accesso ai dati e alle metriche, senza interrogare direttamente il database PostgreSQL.

### 9.2 Funzionalità realizzate

L'interfaccia consente all'utente di:

- selezionare uno dei quattro Paesi: Italia, Germania, Francia o Spagna;
- selezionare l'indicatore da consultare: PIL, inflazione o popolazione;
- impostare l'anno iniziale e l'anno finale dell'intervallo temporale;
- visualizzare i risultati in una tabella;
- consultare i valori con intestazioni in italiano e formati numerici coerenti con l'indicatore selezionato.

I dati sono recuperati attraverso le API REST di Cube Cloud. Le regole di calcolo sono centralizzate nel modello semantico e l'applicazione gestisce la selezione dei filtri, la preparazione e la presentazione dei risultati.

### 9.3 Distribuzione e pubblicazione

L'applicazione è pubblicata su **Streamlit Community Cloud**, collegato al repository GitHub del progetto, ed è accessibile pubblicamente tramite browser:

https://piattaforma-macroeconomica.streamlit.app

La piattaforma gestisce l'esecuzione dell'applicazione e la sua disponibilità online. Il token necessario per accedere alle API di Cube Cloud è configurato attraverso il sistema di Secrets di Streamlit Community Cloud e non è incluso nel repository.

L'applicazione può essere consultata senza installare software sul computer dell'utente.

## 10. Repository e gestione del codice

Il codice e la documentazione del progetto sono organizzati in un repository GitHub pubblico:

`masgioia/piattaforma-analisi-macroeconomica`

GitHub viene utilizzato per:

- conservare il codice sorgente;
- mantenere la documentazione;
- gestire le versioni del progetto;
- organizzare lo sviluppo attraverso branch;
- integrare le modifiche attraverso Pull Request;
- predisporre il collegamento al servizio di pubblicazione dell'applicazione.

Il progetto utilizza Git per il controllo delle versioni, con commit descrittivi e integrazione delle modifiche nel branch principale.

Le credenziali e i token di accesso non devono essere salvati nel repository.

## 11. Sicurezza e gestione delle credenziali

La gestione delle credenziali è stata progettata per evitare l'inserimento di password e token nei file sorgente.

Sono utilizzati sistemi di Secrets per conservare le informazioni necessarie ai collegamenti tra i diversi servizi:

- Google Colab Secrets per le credenziali del database e per il token Cube utilizzato durante i test;
- Streamlit Community Cloud Secrets per il token utilizzato dall'applicazione pubblicata;
- configurazione protetta delle credenziali di connessione su Cube Cloud.

Il token Cube viene utilizzato lato server e non deve essere esposto al browser.

Il repository GitHub contiene il codice e la documentazione, non le credenziali necessarie all'esecuzione dei servizi.

## 12. Tecnologie utilizzate

| Tecnologia | Ruolo nel progetto |
|---|---|
| Python | Linguaggio di programmazione |
| Requests | Comunicazione HTTP con le API |
| Pandas | Trasformazione e analisi dei dati |
| psycopg | Connessione e caricamento su PostgreSQL |
| Google Colab | Ambiente cloud per lo sviluppo e l'esecuzione del processo ETL |
| World Bank API | Fonte dei dati macroeconomici |
| PostgreSQL | Database relazionale |
| Neon | Hosting cloud del database |
| Cube Cloud | Progettazione ed esposizione del Semantic Layer |
| API REST | Interfaccia per interrogare il modello semantico |
| Streamlit | Sviluppo dell'applicazione web |
| Streamlit Community Cloud | Hosting dell'applicazione web pubblicata |
| Git | Controllo delle versioni |
| GitHub | Repository e gestione dello sviluppo |

## 13. Obiettivi e competenze sviluppate

Il progetto ha realizzato una pipeline completa che parte da una fonte di dati pubblica e arriva a un'applicazione web accessibile online.

Le attività già realizzate comprendono:

- acquisizione di dati attraverso API esterne;
- elaborazione e validazione con Python;
- progettazione di un database relazionale;
- definizione di chiavi primarie, chiavi esterne e relazioni;
- progettazione di un Semantic Layer con Cube;
- definizione di dimensioni, misure e regole di aggregazione;
- creazione di View per l'esposizione dei dati;
- interrogazione di un modello semantico attraverso API REST;
- integrazione e verifica del funzionamento dei servizi cloud.

Le attività previste per la realizzazione della piattaforma sono state completate: l'applicazione Streamlit è integrata con le API REST di Cube Cloud, i Secrets necessari sono configurati e la dashboard è pubblicata su Streamlit Community Cloud.

Il progetto costituisce una dimostrazione pratica dell'integrazione tra Data Engineering, Data Modeling, Semantic Layer e Business Intelligence, attraverso un'architettura cloud e tecnologie utilizzabili in contesti professionali.
