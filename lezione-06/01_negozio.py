# crea un dizionario prezzi con almeno 4 prodotti e i loro prezzi
prezzi = {"pane": 2.5, "latte": 2.1, "uova": 3.1, "farina": 1.8}
articoli = {"pane": "il", "latte": "il", "uova": "le", "farina": "la"}

for prodotto, prezzo in prezzi.items():
    print(f"{prodotto}: {prezzo:.2f} euro")

scelta = input("Cosa vuoi comprare? ")
if scelta in prezzi:
    if articoli[scelta] in ["le", "i", "gli"]:
        verbo = "costano"
    else:
        verbo = "costa"
    print(f"{articoli[scelta].capitalize()} {scelta} ce l'abbiamo")
    print(f"{verbo.capitalize()}: {prezzi[scelta]:.2f} euro")
else:
    print("Mi dispiace, questo articolo non c'è")
