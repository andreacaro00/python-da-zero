import random
numero =  random.randint(1, 100)
tentativi = 0

while True:
    scelta = int(input("Inserisci un numero: "))
    tentativi += 1   
    if scelta > numero:
        print(f"Il numero è troppo alto!")
    elif scelta < numero:
        print(f"Il numero è troppo basso!")
    else:
        print(f"Hai indovinato in {tentativi} tentativi")
        break
    