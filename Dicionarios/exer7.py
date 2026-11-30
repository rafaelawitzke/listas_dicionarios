alunos = {
    "Davi": [8, 9, 7],
    "Heitor": [7, 6, 7],
    "João": [3, 5, 7]
}

for nome, notas in alunos.items():
    media = sum(notas) / len(notas)

    print(nome, "- Média:", media)

    if media > 7:
        print("Aluno com média acima de 7")