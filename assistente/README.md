# Il mio assistente IA 🤖

Un assistente che costruisco un pezzo alla volta, man mano che imparo Python.
Ogni versione usa quello che ho imparato nelle lezioni.

## Come provarlo
```bash
cd assistente
python3 assistente_v0.py
```
Scrivi `esci` per chiudere.

## Versioni

### v0 – Chat con risposte fisse (lezioni 1-3)
File: `assistente_v0.py`

Cosa sa fare:
- chiede il nome e lo usa nelle risposte
- risponde a: `ciao`, `come stai`, `quanto fa 7 * 8`, `cosa fai`
- continua a chattare finché non scrivi `esci`

Cosa ho usato:
- `input()` per leggere quello che scrivo
- `while` per tenere aperta la chat
- `if` / `elif` / `else` per scegliere la risposta
- f-string, anche con un calcolo dentro: `{7 * 8}`

Limiti:
- capisce solo le frasi scritte **identiche** (maiuscole e `?` comprese)
- non si ricorda niente di quello che ci siamo detti

### v1 – Memoria della chat (lezione 4)
File: `assistente_v1.py`

Novità:
- salva ogni messaggio in una lista `storico`
- se scrivi `storico` ti elenca tutto quello che gli hai scritto

Cosa ho usato:
- lista vuota `storico = []` e `.append()`
- `for` per scorrere lo storico

### v2 – Codice organizzato in funzioni (lezione 5)
File: `assistente_v2.py`

Novità:
- `rispondi(domanda, nome)` sceglie la risposta e la restituisce con `return`
- `mostra_storico(storico)` stampa la chat
- il `while` adesso è cortissimo e si legge come una frase

### v3 – Risposte in un dizionario (lezione 6)
File: `assistente_v3.py`

Novità:
- le risposte stanno in un dizionario `domanda → risposta`: aggiungerne una è una riga sola
- capisce anche le maiuscole grazie a `.lower()`

### v4 – Memoria su file (lezione 7)
File: `assistente_v4.py`

Novità:
- si ricorda il mio nome: la seconda volta dice "Bentornato"
- salva ogni messaggio in `storico.txt` e lo ricarica all'avvio
- il comando `storico` mostra anche le chat delle volte precedenti; `storico` ed `esci` non vengono salvati (grazie a un `elif`)

Cosa ho usato:
- `with open(...)` nei modi `"w"`, `"a"`, `"r"`
- `os.path.exists()` per capire se è la prima volta
- `.strip()` per pulire le righe lette

Da lanciare da dentro `assistente`: `nome.txt` e `storico.txt` sono nel `.gitignore`.

### v5 – Collegato a una vera IA (lezione 8)
File: `assistente_v5.py`

Novità:
- se la domanda è nel dizionario risponde subito, altrimenti chiede all'IA locale (Ollama, `llama3.2:3b`)
- l'IA viene chiamata solo quando serve: risposte istantanee per le domande note
- i file (`nome.txt`, `storico.txt`) nascono sempre nella cartella `assistente`, da qualunque posto lo lancio

Cosa ho usato:
- `requests.post` e il JSON (= dizionario)
- la funzione `chiedi_ia(domanda)`
- `if domanda in risposte` / `else` per scegliere chi risponde
- `os.chdir(os.path.dirname(os.path.abspath(__file__)))`: `__file__` è l'indirizzo del programma, lo riempie Python

Prima di lanciarlo: Ollama acceso e `(.venv)` attivo.

### v6 – L'IA ha memoria
File: `assistente_v6.py`

Novità:
- Ora l'assistente IA ha una memoria. Quando gli chiedi "Chi è Dante?" risponde, e se continui con altre domande non devi ripetere di chi stai parlando.

Cosa ho usato:
- Una lista di dizionari con `role` (chi parla) e `content` (cosa dice).
- `/api/chat` al posto di `/api/generate` per proseguire la conversazione
- la risposta in `data["message]["content"]`
- come fa a ricordare? L'IA non ha memoria: `conversation.append` aggiunge ogni domanda e ogni risposta alla lista `conversation`, e a ogni messaggio le mando **tutta la lista**, così rilegge la conversazione e sa di cosa stiamo parlando

### v7 – L'IA ha personalità
File: `assistente_v7.py`

Novità:
- Ora l'assistente ha un nome e una personalità tutta sua. Se le chiedi come si chiama o se la chiami per nome ti risponde.
- Con datetime passo data e ora a ogni domanda, così l'IA non se le inventa

Cosa ho usato:
- In `conversation = []` ho inserito un messaggio con `"role": "system"` che dice all'IA chi è e come deve rispondere 
- Ora è come un quaderno e i ruoli sono tre:
- `user = io` sono io che scrivo nel quaderno facendo le domande
- `assistant =` è l'IA che calcola e modula le risposte
- `system =` è la copertina scritta una volta sola all'inizio, ogni volta che faccio una nuova domanda l'IA rilegge la copertina con le istruzioni e poi mi risponde
- Ho cambiato il modello passando da `llama3.2:3b` a `llama3.1:8b` perché le risposte in italiano non erano precise
- `get_time()`: funzione che consegna giorno, data e ora esatti; `question_ia` li mette nel post-it di ogni domanda
- Le istruzioni dell'IA sono nel file `instructions_ia.md` (privato, nel .gitignore). Con `if os.path.exists` lo leggo e lo metto nella copertina (`system`); se il file non esiste, con `else` uso un'istruzione di base.
- Su GitHub c'è `instructions_ia.example.md`: un modello da copiare e completare.

### v8 – L'IA ha una memoria a breve termine
File: `assistente_v8.py`

Novità:
- Ora l'assistente ha una memoria breve: all'IA mando solo la copertina e le ultime 10 pagine, così risponde più veloce anche nelle chat lunghe. In cambio dimentica le cose più vecchie (prova del gatto Briciola).

Cosa ho usato:
- `len()` per tenere traccia della lunghezza di `conversation` e dare un limite al numero di domande da ricordare
- la posizione `[0]` per prendere la copertina, che non va mai dimenticata, e la fetta `[-10:]` per le ultime 10 pagine della memoria breve con i due punti altrimenti sarebbe una pagina sola
- `if` ed `else`: se il quaderno è corto lo mando intero, altrimenti la copertina verrebbe mandata due volte