# Palestra Mosh 🏋️

Progetti di allenamento dal *Python Project Handbook* di Mosh Hamedani (Code with Mosh).
Li faccio dopo ogni lezione per esercitarmi; il progetto principale resta [l'assistente](../assistente).

## Progetti
| # | Progetto | Difficoltà | File | Stato |
|---|----------|-----------|------|-------|
| 1 | Lancio dei dadi | 2/10 | `01_dado.py` | ✅ base (bonus da fare) |
| 2 | Indovina il numero | 3/10 | `02_indovina.py` | ✅ | 

## Cosa ho imparato

### 01 – Dado
- `import random` e `random.randint(1, 6)`: numero casuale, il 6 è **compreso**
- `while True` + `break`: ciclo infinito con uscita decisa dentro il ciclo
- `.lower()` sull'input, così va bene anche "S"

### 02 - indovina il numero
- ancora `import random` e `random.randint(1 , 100)`: numero casuale tra 1 e 100 **compreso**
- il ciclo `while True` + `break`: questa volta il ciclo continua fino a quando si indovina il numero
- `if`, `elif` ed `else`: i tre casi **troppo alto**. **troppo basso** e **esatto**
- sopra il `while` va quello che parte una volta sola (numero segreto, `tentativi = 0`), dentro quello che succede a ogni giro (`input`, `tentativi += 1`)

### 03 carta, forbice, sasso
- ancora `import random` ma questa volta `random.choice`: per la scelta a caso tra le opzioni
- il ciclo `while True` + `break` ma dopo una scelta e un saluto finale
- scelte `("c", "f", "s")` con le tonde: è una tupla, cioè una lista che non si può più modificare. Ha senso, perché le mosse non cambiano mai
- le parentesi intorno a ogni coppia, e quella grande che permette di andare a capo dentro l'`elif`, l'uso un `or` = basta che una delle tre combinazioni vincenti sia vera; `and` = devono essere vere tutte
- `not in` + `continue`: se la scelta non è valida, salto il resto e ricomincio il giro
- dizionario `emoji` per trasformare la lettera nell'emoji: `emoji[scelta_giocatore]`