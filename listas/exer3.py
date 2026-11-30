def classificar_idade(idade):

    if idade <= 12:
        return "Criança"

    elif idade <= 17:
        return "Adolescente"

    elif idade <= 59:
        return "Adulto"

    else:
        return "Idoso"


idades = []

while True:
    idade = int(input("Digite uma idade para retornar sua descrição (0 para sair): "))

    if idade == 0:
        break

    idades.append(idade)

for idade in idades:
    print("Idade", idade, ":", classificar_idade(idade))