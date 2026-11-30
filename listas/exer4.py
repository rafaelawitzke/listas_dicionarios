numeros = []
soma = 0

while True:
    numero = int(input("Digite um número (0 para parar): "))

    if numero == 0:
        break

    numeros.append(numero)
    soma += numero

print("Números digitados:", numeros)
print("Soma total:", soma)