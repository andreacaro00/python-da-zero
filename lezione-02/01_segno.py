
print(5 > 3)
print(-3 < 3)
print(0 > -3)
print(float(1.5) < float(2.5))
print(float(1.5) > float(2.5))

numero = float(input("Scrivi un numero: "))
if numero > 0:
    print("Il numero è positivo")
elif numero < 0:
    print("Il numero è negativo")
else:
    print("Il numero è zero")