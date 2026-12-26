# Lezione 8 – Librerie esterne e la prima IA

## Ambiente virtuale (venv)
Una "scatola" per le librerie del progetto, così non sporco tutto il computer.

| Cosa | Comando (dalla radice) |
|------|------------------------|
| creare (una volta sola) | `python3 -m venv .venv` |
| entrare | `source .venv/bin/activate` → compare `(.venv)` |
| uscire | `deactivate` |

La prima volta su Ubuntu serviva: `sudo apt install python3.14-venv`.
`.venv` è nel `.gitignore`: non va su GitHub.

## pip
Il "negozio" delle librerie: `pip install requests`, `pip list` per vedere cosa c'è.
Insieme a una libreria arrivano le sue **dipendenze**, cioè le librerie che usa lei.

## requests: parlare con internet
```python
risposta = requests.get("https://api.github.com/users/andreacaro00")  # chiedo dati
dati = risposta.json()                                                 # JSON → dizionario
print(dati["name"])
```
- `get` = chiedo dei dati, `post` = mando qualcosa (es. una domanda)
- il JSON in Python diventa un **dizionario**: la lezione 6 serve qui!

## Ollama: un'IA sul mio PC
- installato con `curl -fsSL https://ollama.com/install.sh | sh`
- modello `llama3.2:3b` (2 GB): `ollama run llama3.2:3b` per chattare, `/bye` per uscire
- da Python risponde su `http://localhost:11434/api/generate` (localhost = questo computer)
- i modelli piccoli a volte inventano con sicurezza (**allucinazioni**): il P greco "è 8" 😄

## Esercizi
| File | Cosa fa |
|------|---------|
| `00_prove.py` | legge i miei dati da GitHub con `requests` |
| `01_ollama.py` | fa una domanda all'IA locale e stampa la risposta |
| `../assistente/assistente_v5.py` | assistente collegato all'IA |

## Errori che ho fatto
- creato cartelle invece di file in VS Code (la freccetta › = cartella)
- funzione chiamata `input`: sostituiva l'`input` di Python
- `return risposta` (il pacco chiuso) invece di `dati["response"]` (la lettera)
- dimenticato `import requests`
- `chiedi_ia` senza parentesi: restituisce la funzione, non la risposta
- `.get(domanda, chiedi_ia(domanda))` chiamava l'IA **sempre**: meglio `if domanda in risposte` / `else`