# Lezione 2 – Condizioni (if / elif / else)

Con `if` il programma può **scegliere** cosa fare in base a una condizione.

## Operatori di confronto
Danno come risultato `True` (vero) o `False` (falso).

| Operatore | Significato |
|-----------|-------------|
| `==` | uguale |
| `!=` | diverso |
| `>` `<` | maggiore / minore |
| `>=` `<=` | maggiore o uguale / minore o uguale |

> ⚠️ `=` mette un valore in una variabile, `==` confronta due valori.

## if / else
```python
eta = int(input("Quanti anni hai? "))
if eta >= 18:
    print("Sei maggiorenne")
else:
    print("Sei minorenne")
```

Regole:
- dopo la condizione e dopo `else` servono i **due punti** `:`
- le righe "dentro" vanno **rientrate di 4 spazi** (indentazione)

## elif: più di due strade
```python
voto = int(input("Voto: "))
if voto >= 9:
    print("Ottimo")
elif voto >= 6:
    print("Sufficiente")
else:
    print("Insufficiente")
```
Python controlla dall'alto in basso e si ferma alla **prima** condizione vera.

## Esercizi
| File | Cosa fa |
|------|---------|
| `01_segno.py` | dice se un numero è positivo, negativo o zero |
| `02_sconto.py` | calcolatore della spesa con 10% di sconto sopra i 20 € |

## Errori che ho fatto
- (da completare)