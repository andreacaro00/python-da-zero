import random

while True:
    scelta = input("Vuoi tirare i dadi? (s/n): ").lower()
    if scelta == "s":
        dado1 = random.randint(1, 6)
        dado2 = random.randint(1, 6)
        print(f"({dado1}, {dado2})")
    elif scelta == "n":
        print("Grazie per aver giocato!")
        break
    else:
        print("Questa opzione non è possibile")
