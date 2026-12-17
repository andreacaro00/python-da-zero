spesa = ["pane", "latte", "uova"]
print(spesa[0])
print(spesa[2])
print(spesa[-1])

print(len(spesa))

spesa.append("mele")
print(spesa)

for cosa in spesa:
    print("-", cosa)

for cosa in spesa:
    print("sto guardando", cosa)

if "latte" in spesa:
    print("il latte ce l'hai già")

