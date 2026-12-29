Schede di ripasso Python
Come usarle: leggi la domanda, rispondi a voce senza guardare, poi apri la risposta. Una scheda nuova solo quando sbagli due volte la stessa cosa.

1. def e chiamata
A cosa serve: def crea una funzione, che parte solo quando la chiami.

def saluta():
    print("Ciao!")

saluta()
Errore tipico: dimentico le parentesi o gli argomenti.

Domanda: cosa vedi se cancelli l'ultima riga, saluta()?

Risposta

Niente, nemmeno un errore: la funzione esiste ma nessuno la chiama.

2. print e return
A cosa serve: print mostra un valore a schermo. return lo consegna a chi ha chiamato la funzione.

def doppio(n):
    return n * 2

a = doppio(3)
doppio(a)
print(a)
Errore tipico: chiamo la funzione e non uso quello che consegna, quindi va perso.

Domanda: cosa stampa print(a)? E il risultato di doppio(a) che fine fa?

Risposta

Stampa 6. doppio(a) consegna 12, ma nessuno lo prende: a cambia solo con un =.

3. Rientri
A cosa serve: il rientro dice a Python dove comincia e dove finisce un blocco.

storico = []
domanda = input("Tu: ")

if domanda == "storico":
    print("Ecco lo storico")
else:
    storico.append(domanda)
    print("Salvato")
print("Fine")
Errore tipico: metto una riga nella strada sbagliata.

Domanda: se scrivi storico, vedi "Fine"? E se davanti a print("Fine") metti 4 spazi?

Risposta

Ora sì, perché è fuori da tutti e due i blocchi. Con 4 spazi no: entra nell'else. Per capirlo, risali fino alla prima riga meno rientrata che finisce con i due punti.

4. if, elif, else
A cosa serve: if = se, elif = altrimenti se, else = in tutti gli altri casi. Python esegue una strada sola.

numero = 50
scelta = 80

if scelta > numero:
    print("Troppo alto")
elif scelta < numero:
    print("Troppo basso")
else:
    print("Indovinato")
Errore tipico: scrivo if al posto di elif, e parte un secondo controllo separato.

Domanda: cosa vedi se al posto di elif c'è un secondo if?

Risposta

"Troppo alto" e anche "Indovinato". Nel secondo controllo 80 < 50 è falso, quindi Python passa all'else. Una condizione falsa non ferma il programma.

5. while True e break
A cosa serve: while True ripete un blocco all'infinito, break lo interrompe.

numero = 50
tentativi = 0

while True:
    scelta = int(input("Inserisci un numero: "))
    tentativi += 1
    if scelta == numero:
        print(f"Indovinato in {tentativi} tentativi")
        break
    print("Riprova")
Errore tipico: azzero il contatore dentro il ciclo.

Domanda: se tentativi = 0 sta dentro il while e indovini al terzo colpo, quanti tentativi segna?

Risposta

Sempre 1, perché riparte da zero a ogni giro.

6. Liste e dizionari
A cosa serve: in una lista trovi un elemento con la posizione, contando da 0. In un dizionario lo trovi con la chiave.

spesa = ["pane", "latte", "uova"]
prezzi = {"pane": 2.5, "latte": 1.2}

print(spesa[1])
print(prezzi["latte"])
print(prezzi.get("uova", "non disponibile"))
Errore tipico: sbaglio cosa va tra le parentesi, come in .get(domanda, nome).

Domanda: cosa stampano le tre righe? E cosa succede con prezzi["uova"]?

Risposta

latte, 1.2, non disponibile. Con prezzi["uova"] esce un KeyError: il secondo valore di .get è la risposta di riserva.

