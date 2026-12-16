nome = input("Ciao! Come ti chiami? ")
print(f"Piacere {nome}, sono il tuo assistente. Scrivi 'esci' per chiudere.")

domanda = ""
while domanda != "esci":
    domanda = input("Tu: ")
    if domanda == "ciao":
        print(f"Assistente: Ciao {nome}!")
    elif domanda == "come stai":
        print(f"Assistente: benissimo grazie!")
    elif domanda == "quanto fa 7 * 8":
        print(f"Assistente: {7 * 8}!")
    elif domanda == "cosa fai":
        print("Assistente: Ti aiuto a programmare!")
    elif domanda == "esci":
        print(f"Assistente: A presto {nome}!")
    else:
        print(f"Assistente: Non ho capito, sto ancora imparando.")
