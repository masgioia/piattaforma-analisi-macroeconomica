# Trasformazione in un DataFrame
```
osservazioni = pd.DataFrame([
    {
        "country_code": record["country"]["id"],
        "indicator_code": record["indicator"]["id"],
        "year": int(record["date"]),
        "value": record["value"]
    }
    for record in dati_json
])
```

pd.DataFrame() è una funzione della libreria Pandas che crea un DataFrame.
Le passiamo una lista di dizionari, e ogni dizionario diventerà una riga della tabella.

list comprehension è una modalità compatta per costruire una lista iterando su una sequenza di elementi.
Per ogni osservazione creiamo un nuovo dizionario con quattro campi.
```
{
    "country_code": record["country"]["id"],
    "indicator_code": record["indicator"]["id"],
    "year": int(record["date"]),
    "value": record["value"]
}
```
for record in dati_json signfica
Questa è la parte che permette di ripetere l'operazione per tutte le osservazioni.
Significa:
Per ogni elemento contenuto nella lista dati_json, chiamalo temporaneamente record e costruisci il dizionario descritto prima.
Se dati_json contiene 60 elementi, verranno costruiti 60 dizionari.
La struttura generale di una list comprehension è:
[espressione for elemento in sequenza]
Nel nostro caso:
- espressione: il dizionario con i quattro campi;
- elemento: record;
- sequenza: dati_json.
Il risultato è una lista di 60 dizionari.

Pandas la trasforma in un DataFrame di 60 righe e 4 colonne.
