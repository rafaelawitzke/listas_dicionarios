notas = []

while True:
    nota = float(input("Digite uma nota (número negativo para sair): "))

    if nota < 0:
        break

    notas.append(nota)

if len(notas) > 0:
    soma = sum(notas)
    media = soma / len(notas)

    print("Soma das notas é:", soma)
    print("Média das notas é:", media)

else:
    print("Nenhuma nota foi cadastrada.")