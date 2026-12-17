spesa = []
prodotto = input("Cosa devi comprare? (scrivi 'fine' per finire) ")

while prodotto != "fine":
    spesa.append(prodotto)
    prodotto = input("Altro? ")

print(f"Devi comprare {len(spesa)} prodotti:") 
for prodotto in spesa:
    print("-", prodotto)

