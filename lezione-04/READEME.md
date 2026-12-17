# Lezione 4 – Liste

Una lista contiene **tanti valori in ordine** in una sola variabile.
```python
spesa = ["pane", "latte", "uova"]
```

## Operazioni base
| Cosa | Codice | Risultato |
|------|--------|-----------|
| primo elemento | `spesa[0]` | `"pane"` (si parte da 0!) |
| ultimo elemento | `spesa[-1]` | `"uova"` |
| quanti elementi | `len(spesa)` | `3` |
| aggiungere in fondo | `spesa.append("mele")` | |
| c'è? | `"latte" in spesa` | `True` |

## Scorrere una lista con for
```python
for prodotto in spesa:
    print("-", prodotto)
```
A ogni giro `prodotto` prende l'elemento successivo. Come nome si usa il singolare della lista.

## Riempire una lista con while
```python
spesa = []
prodotto = input("Cosa devi comprare? ")
while prodotto != "fine":
    spesa.append(prodotto)
    prodotto = input("Altro? ")
```
Prima aggiungo, poi richiedo: così "fine" non entra nella lista.

## Esercizi
| File | Cosa fa |
|------|---------|
| `00_prove.py` | prove degli esempi |
| `01_spesa.py` | lista della spesa riempita dall'utente |
| `../assistente/assistente_v1.py` | assistente con lo storico della chat |

## Errori che ho fatto
- `farina` senza virgolette → `NameError`: Python pensava fosse una variabile
- scrivere i valori dell'utente nel codice invece di usare la variabile dell'`input`
- `spesa.append` senza parentesi: è il nome del comando, non lo esegue
- 3 spazi di rientro invece di 4
- nel `for` ho riusato il nome `domanda`, sovrascrivendo la variabile del `while`