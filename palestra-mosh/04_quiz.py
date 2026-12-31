# Creo una lista di domande
domande = [
{"domanda": "Chi ha scritto la Divina Commedia? ", "scelte": {"A": "Dante Alighieri", "B": "Alessandro Manzoni", "C": "Giovanni Pascoli"}, "risposta": "A"},
{"domanda": "In quale anno scoppiò la rivoluzione francese? ", "scelte": {"A": "1752", "B": "1789", "C": "1863"}, "risposta": "B"},
{"domanda": "Quale è la capitale d'Italia? ", "scelte": {"A": "Roma", "B": "Torino", "C": "Milano"}, "risposta": "A"}
]
for quesito in domande:
    # stampo il testo della domanda
    print(quesito["domanda"])
    # stampo le tre scelte, tipo "A) Dante Alighieri"
    for lettera, testo in quesito["scelte"].items():
        print(f"{lettera}) {testo}")
# prima domanda
# le tre scelte di risposta
# la tua risposta
# il risultato corretto o no

# seconda domanda
# le tre scelte di risposta
# la tua risposta
# il risultato corretto o no
