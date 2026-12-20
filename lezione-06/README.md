# Lezione 6 – Dizionari

Un dizionario è una "rubrica" di coppie **chiave → valore**: cerco per nome, non per posizione.
```python
prezzi = {"pane": 2.5, "uova": 3.1}
```

| Cosa | Codice |
|------|--------|
| leggere | `prezzi["pane"]` |
| aggiungere / cambiare | `prezzi["mele"] = 2.0` |
| c'è? | `"pane" in prezzi` |
| leggere senza errori | `prezzi.get("pizza", "non disponibile")` |
| scorrere tutto | `for prodotto, prezzo in prezzi.items():` |

Utili per i testi: `.lower()` (tutto minuscolo), `.capitalize()` (prima lettera maiuscola).

## Esercizi
| File | Cosa fa |
|------|---------|
| `00_prove.py` | prove degli esempi |
| `01_negozio.py` | listino prezzi con articoli e costa/costano |
| `../assistente/assistente_v3.py` | risposte in un dizionario, capisce le maiuscole |

## Errori che ho fatto
- `input` non salvato in una variabile: usavo la variabile rimasta dal `for`
- `float()` su numeri che erano già numeri
- `.get(domanda, nome)`: la risposta di riserva era il nome!