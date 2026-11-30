pessoas = [
    {"nome": "Ana", "idade": 25},
    {"nome": "Bruno", "idade": 30},
    {"nome": "Clara", "idade": 22}
]

print("Segunda pessoa:", pessoas[1]["nome"])

print("Idades:")

for pessoa in pessoas:
    print(pessoa["idade"])

for pessoa in pessoas:
    print(pessoa["nome"], "tem", pessoa["idade"], "anos")