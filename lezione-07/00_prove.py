with open("note.txt", "w", encoding="utf-8") as file:
    file.write("Prima riga\n")
    file.write("Seconda riga\n")
with open("note.txt", "a", encoding="utf-8") as file:
    file.write("Riga aggiuntiva\n")
with open("note.txt", "r", encoding="utf-8") as file:
    testo = file.read()
print(testo)
with open("note.txt", "r", encoding="utf-8") as file:
    for riga in file:
        print("->", riga.strip())
import os
if os.path.exists("note.txt"):
    print("Il file c'è")  