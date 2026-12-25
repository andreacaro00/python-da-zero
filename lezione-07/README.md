# Lezione 7 – File

Con i file un programma si ricorda le cose anche dopo che l'ho chiuso.

```python
with open("diario.txt", "a", encoding="utf-8") as file:
    file.write("una frase\n")
```

| Modo | Cosa fa |
|------|---------|
| `"w"` | scrive da zero (cancella quello che c'era) |
| `"a"` | aggiunge in fondo |
| `"r"` | legge |

| Cosa | Codice |
|------|--------|
| leggere tutto | `file.read()` |
| leggere riga per riga | `for riga in file:` |
| togliere l'a capo | `riga.strip()` |
| il file esiste? | `os.path.exists("nome.txt")` (serve `import os`) |

Il file nasce **nella cartella da cui lancio il programma**: prima `cd` nella cartella giusta.
I file con dati miei li metto nel `.gitignore`, così non finiscono su GitHub.
Per sbirciare in un file dal terminale: `cat nome.txt`.

## Esercizi
| File | Cosa fa |
|------|---------|
| `00_prove.py` | prove degli esempi |
| `01_diario.py` | aggiunge una frase al diario e lo rilegge tutto |
| `../assistente/assistente_v4.py` | ricorda il mio nome e la chat |

## Errori che ho fatto
- `"{frase}\n"` senza la `f`: nel file finiva scritto `{frase}`
- lanciato dalla cartella sbagliata: i file nascevano nella radice
- confuso la variabile `nome` con il file `"nome.txt"`
- `append("-", riga)`: `append` accetta una cosa sola
- riga sopra l'`if` invece che dentro l'`else`: veniva eseguita sempre