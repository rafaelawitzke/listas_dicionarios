estoque = {
    "Arroz": 12,
    "Feijão": 29,
    "Farofa": 18
}

estoque["Carne"] = 7

estoque["Feijão"] = 42

print("Produtos no estoque:")

for produto, quantidade in estoque.items():
    print(produto, ":", quantidade)

del estoque["Farofa"]

print("Estoque atualizado:")
print(estoque)