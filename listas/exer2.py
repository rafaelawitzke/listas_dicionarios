lista = [6, 9, 67, 16, 42]

maior = lista[0]

for numero in lista:
    if numero > maior:
        maior = numero

print("O maior número da lista é:", maior)