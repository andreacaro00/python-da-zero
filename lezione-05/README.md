# Lezione 5 – Funzioni

Una funzione è un pezzo di codice con un **nome**: lo scrivo una volta e lo uso quando voglio.

## Creare e chiamare
```python
def saluta(nome):
    print(f"Ciao {nome}!")

saluta("Andrea")
```
- `def` + nome + parametri tra `()` + `:`
- il contenuto è rientrato di 4 spazi
- definirla **non** la esegue: parte solo quando la chiamo

## return: restituire un risultato
```python
def quadrato(n):
    return n * n

print(quadrato(5))   # 25
```
- `return` si usa solo **dentro** un `def`
- senza `return` la funzione restituisce `None`

## Esercizi
| File | Cosa fa |
|------|---------|
| `00_prove.py` | prove degli esempi |
| `01_funzioni.py` | `quadrato(n)` e `e_maggiorenne(eta)` |
| `../assistente/assistente_v2.py` | assistente con le funzioni `rispondi` e `mostra_storico` |

## Errori che ho fatto
- chiamare una funzione col nome sbagliato → `NameError`
- `def quadrato(n, n)` → due parametri con lo stesso nome
- calcoli dentro le parentesi del `def` → `SyntaxError`
- chiamare `quadrato()` senza il numero → `missing 1 required argument`
- `print` invece di `return` dentro la funzione
- `return` fuori da una funzione: lì le funzioni si chiamano, non si scrivono
- `f"(7 * 8)"` con le tonde: il calcolo va tra graffe `{}`