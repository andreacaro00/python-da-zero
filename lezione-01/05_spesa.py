prodotto = input("Cosa'hai comprato? ")
prezzo = float(input("Prezzo al Kg: "))
kg = float(input("Quanti Kg hai comprato? "))
costo = prezzo * kg
print(f"Hai comprato {kg} Kg di {prodotto} al prezzo di {prezzo} al Kg, per un costo totale di {costo} euro")