from datetime import datetime
import requests
import os

# lavoro sempre nella cartella del file, anche se lancio dalla radice
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# risposte pronte: se la domanda è nel dizionario rispondo io, altrimenti chiedo all'IA
def answer(question, name):
    answers = {
        "ciao": f"Ciao {name}!",
        "come stai": f"Benissimo grazie, {name}!",
        "quanto fa 7*8": f"{7*8}",
        "cosa fai": "ti aiuto a programmare",
        "esci": f"a presto {name}!"
    }

    if question in answers:
        return answers[question]
    else:
        return question_ia(question)
# faccio leggere le istruzioni dell'IA al programma
if os.path.exists("instructions_ia.md"):
    with open("instructions_ia.md", "r", encoding="utf-8") as file:
        instructions_ia = file.read().strip()
else:
    instructions_ia = "Sei un assistente gentile. Rispondi in italiano."

# apro il quaderno: la copertina (system) dice all'IA chi è e come deve rispondere
conversation = [
    {"role": "system", "content": instructions_ia}]

# giorni della settimana: posizione 0 = lunedì, come weekday() e ora
def get_time():
    days = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    today = days[datetime.now().weekday()]
    return f"{today} {now}"

# chiedo all'IA: aggiungo la domanda al quaderno, lo mando e salvo la risposta
def question_ia(question):
    # aggiungo la mia domanda al quaderno
    conversation.append({"role": "user", "content": f"Data e ora: {get_time()}. Domanda: {question}"})
    # finestra scorrevole: copertina + ultime 10 pagine
    if len(conversation) > 11:
        cover = conversation[0]
        last = conversation[-10:]
        window = [cover] + last
    # se è corto, lo spedisco intero
    else:
        window = conversation
    # mando solo la finestra
    response = requests.post(
        "http://localhost:11434/api/chat",
        json = {"model": "llama3.1:8b", "messages": window, "stream": False}
    )
    # ricevo la risposta
    data = response.json()
    text = data["message"]["content"]
    # scrivo la risposta dell'IA nel quaderno
    conversation.append({"role": "assistant", "content": text})
    # restituisco il testo
    return text


# stampo tutti i messaggi che ho scritto
def show_history(history):
    print("Assistente: ecco cosa mi hai scritto:")
    for message in history:
        print("-", message)


# leggo il nome dal file; se non c'è lo chiedo e lo salvo
if os.path.exists("nome.txt"):
    with open("nome.txt", "r", encoding="utf-8") as file:
        name = file.read().strip()
    print(f"Bentornato {name}!")
else:
    name = input("Ciao! Come ti chiami? ")
    with open("nome.txt", "w", encoding="utf-8") as file:
        file.write(name)
    print(f"Piacere {name}, sono il tuo assistente. Scrivi 'esci' per chiudere.")


# preparo la domanda vuota e carico lo storico dal file, se esiste
question = ""
history = []
if os.path.exists("storico.txt"):
    with open("storico.txt", "r", encoding="utf-8") as file:
        for line in file:
            history.append(line.strip())

# ciclo principale: chiedo, rispondo, finché non scrivo "esci"
while question != "esci":
    question = input("Tu: ").lower()
    if question == "storico":
        show_history(history)
    elif question == "esci":
        print(f"Assistente: a presto {name}!")
    else:
        # salvo la domanda sul file e nella lista
        with open("storico.txt", "a", encoding="utf-8") as file:
            file.write(f"{question}\n")
        history.append(question)
        # cerco la risposta e la stampo
        reply = answer(question, name)
        print("Assistente:", reply)
