# Schede di ripasso Python

Come usarle: leggi la domanda, rispondi a voce senza guardare, poi apri la risposta.
Una scheda nuova solo quando sbagli due volte la stessa cosa.

## 1. `def` e chiamata

**A cosa serve:** `def` crea una funzione, che parte solo quando la chiami.

```python
def saluta():
    print("Ciao!")

saluta()
```

**Errore tipico:** dimentico le parentesi o gli argomenti.

**Domanda:** cosa vedi se cancelli l'ultima riga, `saluta()`?

<details><summary>Risposta</summary>
Niente, nemmeno un errore: la funzione esiste ma nessuno la chiama.
</details>

## 2. `print` e `return`

**A cosa serve:** `print` mostra un valore a schermo. `return` lo consegna a chi ha chiamato la funzione.

```python
def doppio(n):
    return n * 2

a = doppio(3)
doppio(a)
print(a)
```

**Errore tipico:** chiamo la funzione e non uso quello che consegna, quindi va perso.

**Regola mia:** se non lo scrive, non lo può sapere. Senza `=` il risultato va perso.

**Domanda:** cosa stampa `print(a)`? E il risultato di `doppio(a)` che fine fa?

<details><summary>Risposta</summary>
Stampa 6. <code>doppio(a)</code> consegna 12, ma nessuno lo prende: <code>a</code> cambia solo con un <code>=</code>.
</details>

## 3. Rientri

**A cosa serve:** il rientro dice a Python dove comincia e dove finisce un blocco.

```python
storico = []
domanda = input("Tu: ")

if domanda == "storico":
    print("Ecco lo storico")
else:
    storico.append(domanda)
    print("Salvato")
print("Fine")
```

**Errore tipico:** metto una riga nella strada sbagliata.

**Domanda:** se scrivi `storico`, vedi "Fine"? E se davanti a `print("Fine")` metti 4 spazi?

<details><summary>Risposta</summary>
Ora sì, perché è fuori da tutti e due i blocchi. Con 4 spazi no: entra nell'<code>else</code>. Per capirlo, risali fino alla prima riga meno rientrata che finisce con i due punti.
</details>

## 4. `if`, `elif`, `else`

**A cosa serve:** `if` = se, `elif` = altrimenti se, `else` = in tutti gli altri casi. Python esegue una strada sola.

```python
numero = 50
scelta = 80

if scelta > numero:
    print("Troppo alto")
elif scelta < numero:
    print("Troppo basso")
else:
    print("Indovinato")
```

**Errore tipico:** scrivo `if` al posto di `elif`, e parte un secondo controllo separato.

**Domanda:** cosa vedi se al posto di `elif` c'è un secondo `if`?

<details><summary>Risposta</summary>
"Troppo alto" e anche "Indovinato". Nel secondo controllo 80 &lt; 50 è falso, quindi Python passa all'<code>else</code>. Una condizione falsa non ferma il programma.
</details>

## 5. `while True` e `break`

**A cosa serve:** `while True` ripete un blocco all'infinito, `break` lo interrompe.

```python
numero = 50
tentativi = 0

while True:
    scelta = int(input("Inserisci un numero: "))
    tentativi += 1
    if scelta == numero:
        print(f"Indovinato in {tentativi} tentativi")
        break
    print("Riprova")
```

**Errore tipico:** azzero il contatore dentro il ciclo.

**Domanda:** se `tentativi = 0` sta dentro il `while` e indovini al terzo colpo, quanti tentativi segna?

<details><summary>Risposta</summary>
Sempre 1, perché riparte da zero a ogni giro.
</details>

## 6. Liste e dizionari

**A cosa serve:** in una lista trovi un elemento con la posizione, contando da 0. In un dizionario lo trovi con la chiave.

```python
spesa = ["pane", "latte", "uova"]
prezzi = {"pane": 2.5, "latte": 1.2}

print(spesa[1])
print(prezzi["latte"])
print(prezzi.get("uova", "non disponibile"))
```

**Errore tipico:** sbaglio cosa va tra le parentesi, come in `.get(domanda, nome)`.

**Domanda:** cosa stampano le tre righe? E cosa succede con `prezzi["uova"]`?

<details><summary>Risposta</summary>
latte, 1.2, non disponibile. Con <code>prezzi["uova"]</code> esce un <code>KeyError</code>: il secondo valore di <code>.get</code> è la risposta di riserva.
</details>

## 7. Pezzi di lista

**A cosa serve:** le quadre dopo il nome di una lista prendono un elemento, `[0]`, o una fetta, `[-2:]`.

```python
pagine = ["copertina", "lunedì", "martedì", "mercoledì", "giovedì"]

finestra = [pagine[0]] + pagine[-2:]
print(finestra)
```

**Errore tipico:** unisco un elemento a una lista senza metterlo tra quadre.

**Domanda:** cosa stampa? E perché `pagine[0]` vuole altre quadre e la fetta no?

<details><summary>Risposta</summary>
['copertina', 'mercoledì', 'giovedì']. Il + unisce lista con lista: <code>pagine[0]</code> è un testo, la fetta è già una lista.
</details>

## 8. Virgolette sì o no

**A cosa serve:** con le virgolette è testo, senza è un nome che Python va a cercare.

```python
frutto = "mela"

print(frutto)
print("frutto")
print("Mangio una {frutto}")
print(f"Mangio una {frutto}")
```

**Errore tipico:** metto tra virgolette una variabile, o dimentico la `f`.

**Domanda:** cosa stampano le quattro righe? E cosa succede con `print(mela)`?

<details><summary>Risposta</summary>
mela, frutto, Mangio una {frutto}, Mangio una mela. Con <code>print(mela)</code> esce un <code>NameError</code>: cerca una variabile che si chiama mela e non la trova.
</details>

## 9. Lista di dizionari

**A cosa serve:** tiene insieme tante cose con la stessa struttura, come domande o contatti.

```python
contatti = [
    {"nome": "Luca", "eta": 30},
    {"nome": "Sara", "eta": 25}
]

print(contatti[1]["eta"])

for contatto in contatti:
    print(f"{contatto['nome']} ha {contatto['eta']} anni")
```

**Errore tipico:** mi fermo al dizionario intero, o uso la chiave sulla lista.

**Domanda:** cosa contiene `contatto` a ogni giro? E perché `contatti["nome"]` dà errore?

<details><summary>Risposta</summary>
Un dizionario intero. <code>contatti</code> è una lista e vuole un numero: prima il cassetto, <code>[1]</code>, poi la chiave, <code>["eta"]</code>.
</details>

## 10. Parametri sì o no

**A cosa serve:** tra le parentesi va quello che la funzione non può sapere da sola.

```python
import random

def lancia_dado():
    return random.randint(1, 6)

def raddoppia(n):
    return n * 2

numero = lancia_dado()
print(numero)
print(raddoppia(numero))
```

**Errore tipico:** metto un parametro che non serve, o due lavori in una funzione sola.

**Domanda:** perché `lancia_dado` ha le parentesi vuote e `raddoppia` no?

<details><summary>Risposta</summary>
Il dado trova il numero da solo. A <code>raddoppia</code> devi dire tu quale numero raddoppiare.
</details>
