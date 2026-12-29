from datetime import datetime
import requests
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def rispondi(domanda, nome):
    risposte = {
        "ciao": f"Ciao {nome}!",
        "come stai": f"Benissimo grazie, {nome}!",
        "quanto fa 7*8": f"{7*8}",
        "cosa fai": "ti aiuto a programmare",
        "esci": f"a presto {nome}!"
    }

    if domanda in risposte:
        return risposte[domanda]
    else:
        return question_ia(domanda)
 
conversation = [
    {"role": "system", "content": "sei il mio assistente personale, ti chiami Jarvis. Io mi chiamo Andrea, sei educato, rispondi in modo informale in italiano e vai al punto senza dilungarti troppo. Usa data e ora solo se te le chiedo entrambi."}
]


def question_ia(question):
    # aggiungo l'ora a ogni domanda
    adesso = datetime.now().strftime("%d/%m/%y %H:%M")
    # aggiungo la mia domanda al quaderno
    conversation.append({"role": "user", "content": f"Sono le {adesso}. Domanda {question}"})
    # mando tutto il quaderno
    answer = requests.post(
        "http://localhost:11434/api/chat",
        json = {"model": "llama3.1:8b", "messages": conversation, "stream": False}
    )
    # ricevo la risposta
    data = answer.json()
    text = data["message"]["content"]
    # scrivo la risposta dell'IA nel quaderno
    conversation.append({"role": "assistant", "content": text})
    # restituisco il testo
    return text

def mostra_storico(storico):
    print("Assistente: ecco cosa mi hai scritto:")
    for messaggio in storico:
        print("-", messaggio)

if os.path.exists("nome.txt"):
    with open("nome.txt", "r", encoding="utf-8") as file:
        nome = file.read().strip()
    print(f"Bentornato {nome}!")
else:
    nome = input("Ciao! Come ti chiami? ")
    with open("nome.txt", "w", encoding="utf-8") as file:
        file.write(nome)
    print(f"Piacere {nome}, sono il tuo assistente. Scrivi 'esci' per chiudere.")


domanda = ""
storico = []
if os.path.exists("storico.txt"):
    with open("storico.txt", "r", encoding="utf-8") as file:
        for riga in file:
            storico.append(riga.strip())
while domanda != "esci":
    domanda = input("Tu: ").lower()
    if domanda == "storico":
        mostra_storico(storico)
    elif domanda == "esci":
        print(f"Assistente: a presto {nome}!")
    else:
        with open("storico.txt", "a", encoding="utf-8") as file:
                file.write(f"{domanda}\n")
        storico.append(domanda)
        risposta = rispondi(domanda, nome)
        print("Assistente:", risposta)
