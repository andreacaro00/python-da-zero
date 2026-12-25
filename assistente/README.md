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



## Prossime versioni
- **v4 – file**: una memoria che resta anche dopo averlo chiuso
- **v5 – API**: collegato a una vera IA