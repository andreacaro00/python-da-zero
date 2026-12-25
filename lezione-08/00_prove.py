import requests

risposta = requests.get("https://api.github.com/users/andreacaro00")
dati = risposta.json()

print(dati["name"])
print(dati["public_repos"])