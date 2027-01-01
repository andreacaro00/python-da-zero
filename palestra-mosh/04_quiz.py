# Creo una lista di domande
domande = [
{"domanda": "Chi ha scritto la Divina Commedia? ", "scelte": {"A": "Dante Alighieri", "B": "Alessandro Manzoni", "C": "Giovanni Pascoli"}, "risposta": "A"},
{"domanda": "In quale anno scoppiò la rivoluzione francese? ", "scelte": {"A": "1752", "B": "1789", "C": "1863"}, "risposta": "B"},
{"domanda": "Quale è la capitale d'Italia? ", "scelte": {"A": "Roma", "B": "Torino", "C": "Milano"}, "risposta": "A"}
]

punteggio = 0

for quesito in domande:
    # stampo il testo della domanda
    print(quesito['domanda'])
    # stampo le tre scelte, tipo "A) Dante Alighieri"
    for lettera, testo in quesito['scelte'].items():
        print(f"{lettera}) {testo}")
    # chiedo la risposta del giocatore
    risposta_giocatore = input('La tua risposta: ').upper()
    # controllo la risposta con il conteggio 
    if risposta_giocatore == quesito['risposta']:
        punteggio += 1
        print('Risposta esatta!')
    else:
        print(f"Sbagliato! La risposta giusta era {quesito['risposta']}")
# stampo il risultato        
print(f'Hai fatto {punteggio} punti su {len(domande)}')
