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

## Prossime versioni
- **v1 – liste**: si ricorda lo storico della chat
- **v2 – funzioni**: codice organizzato in pezzi, tipo `rispondi(domanda)`
- **v3 – dizionari e file**: una memoria che resta anche dopo averlo chiuso
- **v4 – API**: collegato a una vera IA