carro = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2020,
    "cor": "Prata"
}

if "preco" in carro:
    print("A chave preço existe.")
else:
    print("Chave não encontrada.")

if "ano" in carro:
    print("Ano:", carro["ano"])