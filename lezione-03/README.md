# Lezione 3 – Cicli (for e while)

I cicli servono a ripetere un'azione senza riscriverla.

## for + range
```python
for i in range(1, 6):
    print(i)   # 1, 2, 3, 4, 5
```
- `range(inizio, fine)`: la fine è **esclusa** → per arrivare a 100 serve `range(1, 101)`

## Accumulare con +=
```python
totale = 0
for n in range(1, 101):
    totale += n
print(totale)   # 5050
```
La variabile va creata **prima** del ciclo.

## while: ripeti finché una condizione è vera
```python
password = input("Password: ")
while password != "python123":
    password = input("Errata, riprova: ")
print("Accesso consentito")
```
- `for` quando so quante volte ripetere, `while` quando non lo so
- se la condizione non diventa mai falsa il ciclo non finisce: `Ctrl + C` per fermarlo

## Esercizi
| File | Cosa fa |
|------|---------|
| `01_tabellina.py` | tabellina da 1 a 10 di un numero |
| `02_somma.py` | somma dei numeri da 1 a 100 |
| `03_password.py` | richiede la password finché non è giusta |

## Errori che ho fatto
- `range(1, 100)` invece di `range(1, 101)`: errore "off-by-one", mi usciva 4950 invece di 5050
- `IndentationError`: mancavano i 4 spazi dentro il `for`