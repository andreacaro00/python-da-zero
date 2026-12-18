def rispondi(domanda, nome):
    if domanda == "ciao":
        return f"Ciao {nome}!"
    elif domanda == "come stai":
        return f"Benissimo grazie {nome}!"
    elif domanda == "quanto fa 7 * 8":
        return f"{7 * 8}"
    elif domanda == "cosa fai":
        return "Ti aiuto a programmare"
    elif domanda == "esci":
        return f"A presto {nome}!"
    else:
        return "Non ho capito, sto ancora imparando."

def mostra_storico(storico):
    print("Assistente: ecco cosa mi hai scritto:")
    for messaggio in storico:
        print("-", messaggio)

nome = input("Ciao! Come ti chiami? ")
print(f"Piacere {nome}, sono il tuo assistente. Scrivi 'esci' per chiudere.")

domanda = ""
storico = []

while domanda != "esci":
    domanda = input("Tu: ")
    storico.append(domanda)
    if domanda == "storico":
        mostra_storico(storico)
    else:
        risposta = rispondi(domanda, nome)
        print("Assistente:", risposta)
    
   