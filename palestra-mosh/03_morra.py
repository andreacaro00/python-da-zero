import random

scelte = ("c", "f", "s")
emoji = {"c": "📄", "f": "✂️", "s": "🪨"}


while True:
    scelta_giocatore = input("Scegli Carta, Forbice o Sasso (C, F, S): ").lower()
    if scelta_giocatore not in scelte:
        print("Scelta non valida, riprova")
        continue 
    scelta_cpu = random.choice(scelte)

    print(f"Tu: {emoji[scelta_giocatore]}")
    print(f"Computer: {emoji[scelta_cpu]}")

    if scelta_giocatore == scelta_cpu:
        print("Nessun vincitore, riprova")
    elif (
        (scelta_giocatore == "c" and scelta_cpu == "s") or
        (scelta_giocatore == "f" and scelta_cpu == "c") or 
        (scelta_giocatore == "s" and scelta_cpu == "f")):
        print("Hai vinto!")
    else:
        print("Il Computer ha vinto")

    vuoi_continuare = input('Continuiamo? (s/n): ').lower()
    if vuoi_continuare == 'n':
        print("Grazie per aver giocato!")
        break


 
    