```python
risposta = requests.get(url, params=parametri, timeout=30)
```

`requests.get()` esegue una richiesta HTTP GET verso l'indirizzo costruito in `url`, trasmettendo i parametri contenuti in `parametri`.

L'oggetto `risposta` contiene, tra le altre cose:

| Attributo | Che cosa restituisce |
| :--- | :--- |
| `risposta.status_code` | Codice HTTP, ad esempio `200` |
| `risposta.url` | URL completo effettivamente richiesto, parametri inclusi |
| `risposta.headers` | Intestazioni della risposta HTTP |
| `risposta.text` | Contenuto della risposta sotto forma di testo |
| `risposta.json()` | Contenuto della risposta convertito in oggetto Python, se è JSON |

Quindi `risposta` è un oggetto Python di tipo `requests.models.Response`, non un semplice dizionario o una lista.

```python
contenuto = risposta.json()
```

Questo metodo interpreta il testo JSON e lo converte nelle corrispondenti strutture dati Python.

| Elemento JSON | Tipo Python |
| :--- | :--- |
| Oggetto `{ }` | Dizionario (`dict`) |
| Array `[ ]` | Lista (`list`) |
| Stringa | `str` |
| Numero intero | `int` |
| Numero decimale | `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |
