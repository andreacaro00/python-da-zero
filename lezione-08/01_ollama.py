import requests

domanda = input("TU: ")

risposta = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "llama3.2:3b", "prompt": domanda, "stream": False}
)
dati = risposta.json()

print("IA:", dati["response"]) 