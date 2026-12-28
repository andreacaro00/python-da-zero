import random

scelte = ("c", "f", "s")
emoji = {"c": "📄", "f": "✂️", "s": "🪨"}

def chiedi_scelta():
    while True:
        scelta = input("Scegli Carta, Forbice o Sasso (C, F, S): ").lower()
        if scelta in scelte:
            return scelta
        else:
            print("Scelta non valida, riprova")

def mostra_scelte(scelta_giocatore, scelta_cpu):
    print(f"Tu: {emoji[scelta_giocatore]}")
    print(f"Computer: {emoji[scelta_cpu]}")

def decidi_vincitore(scelta_giocatore, scelta_cpu):
    if scelta_giocatore == scelta_cpu:
        return "Nessun vincitore, riprova"
    elif (
            (scelta_giocatore == "c" and scelta_cpu == "s") or
            (scelta_giocatore == "f" and scelta_cpu == "c") or 
            (scelta_giocatore == "s" and scelta_cpu == "f")):
        return "Hai vinto!"
    else:
        return "Il Computer ha vinto"

def gioca():
    while True:
        scelta_giocatore = chiedi_scelta()
        scelta_cpu = random.choice(scelte)

        mostra_scelte(scelta_giocatore, scelta_cpu)

        risultato = decidi_vincitore(scelta_giocatore, scelta_cpu)
        print(risultato)

        vuoi_continuare = input('Continuiamo? (s/n): ').lower()

        if vuoi_continuare == 'n':
            print("Grazie per aver giocato!")
            break

gioca()

 
    