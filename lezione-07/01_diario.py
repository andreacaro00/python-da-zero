frase = input("Scrivi una frase: ")
with open("diario.txt", "a", encoding="utf-8") as file:
    file.write(f"{frase}\n")
with open("diario.txt", "r", encoding="utf-8") as file:
    for riga in file:
        print("-", riga.strip())