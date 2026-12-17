nome = input("Ciao! Come ti chiami? ")
print(f"Piacere {nome}, sono il tuo assistente. Scrivi 'esci' per chiudere.")

domanda = ""
storico = []
while domanda != "esci":
    domanda = input("Tu: ")
    storico.append(domanda)
    if domanda == "ciao":
        print(f"Assistente: Ciao {nome}!")
    elif domanda == "come stai":
        print(f"Assistente: benissimo grazie!")
    elif domanda == "quanto fa 7 * 8":
        print(f"Assistente: {7 * 8}!")
    elif domanda == "cosa fai":
        print("Assistente: Ti aiuto a programmare!")
    elif domanda == "storico":
        print("Assistente: Ecco cosa mi hai chiesto:")
        for messaggio in storico:
            print("-", messaggio)
    elif domanda == "esci":
        print(f"Assistente: A presto {nome}!")
    else:
        print(f"Assistente: Non ho capito, sto ancora imparando.")
