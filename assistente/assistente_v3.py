def rispondi(domanda, nome):
    risposte = {
        "ciao": f"Ciao {nome}!",
        "come stai": f"Benissimo grazie, {nome}!",
        "quanto fa 7*8": f"{7*8}",
        "cosa fai": "ti aiuto a programmare",
        "esci": f"a presto {nome}!"
    }
    return risposte.get(domanda, "Non ho capito sto ancora imparando")

def mostra_storico(storico):
    print("Assistente: ecco cosa mi hai scritto:")
    for messaggio in storico:
        print("-", messaggio)

nome = input("Ciao! Come ti chiami? ")
print(f"Piacere {nome}, sono il tuo assistente. Scrivi 'esci' per chiudere.")

domanda = ""
storico = []

while domanda != "esci":
    domanda = input("Tu: ").lower()
    storico.append(domanda)
    if domanda == "storico":
        mostra_storico(storico)
    else:
        risposta = rispondi(domanda, nome)
        print("Assistente:", risposta)
    
   