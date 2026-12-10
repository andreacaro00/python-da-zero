prodotto = input("Cos'hai comprato? ")
prezzo = float(input("Prezzo al Kg: "))
kg = float(input("Quanti Kg hai comprato? "))
costo = prezzo * kg
if costo > 20:
    sconto = costo * 0.10
    costo -= sconto
    print(f"Hai diritto ad uno sconto di {sconto:.2f} euro")
print(f"Hai comprato {kg} Kg di {prodotto} al prezzo di {prezzo:.2f} al Kg, per un costo totale di {costo:.2f} euro")
