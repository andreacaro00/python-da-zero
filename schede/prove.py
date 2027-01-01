import random

# contatti = [
#     {"nome": "Luca", "eta": 30},
#     {"nome": "Sara", "eta": 25}
# ]

# print(contatti)
# print(contatti[1])
# print(contatti[1]["eta"])
# print(contatti[0]['nome'])
# for contatto in contatti:
#     print('->', contatto['nome'], 'ha', contatto['eta'], 'anni')

def lancia_dado():
    return random.randint(1, 6)

def raddoppia(n):
    return n * 2

numero = lancia_dado()
print(numero)
print(raddoppia(numero))