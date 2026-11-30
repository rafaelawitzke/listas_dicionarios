contatos = {
    "Ana": "47999999999",
    "Bruno": "47988888888"
}

contatos["João"] = "47977777777"

del contatos["Bruno"]

contatos["Ana"] = "47966666666"

nome = input("Digite um nome para procurar: ")

if nome in contatos:
    print("Telefone:", contatos[nome])
else:
    print("Contato não encontrado")

print("Lista de contatos:")
print(contatos)