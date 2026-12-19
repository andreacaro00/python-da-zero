prezzi = {"pane": 2.5, "latte": 1.2, "uova": 3.0}
prezzi["mele"] = 2.0
prezzi["pane"] = 2.8
print(prezzi["pane"])

if "pane" in prezzi:
    print("il pane ce l'abbiamo")

print(prezzi.get("pizza", "pizza non disponibile"))

for prodotto, prezzo in prezzi.items():
    print(f"{prodotto}: {prezzo} euro")

# Bonus
print("Ciao come STAI".lower())
