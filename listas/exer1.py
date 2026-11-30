lista = []

for i in range(5):
    numero = int(input("Digite um número de sua escolha: "))
    lista.append(numero)

procurar = int(input("Qual número você deseja procurar? "))

if procurar in lista:
    print("O número digitado está na lista!")
else:
    print("O número digitado não está na lista!")