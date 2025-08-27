import random

# Lê os nomes dos 4 alunos
aluno1 = input("Digite o nome do primeiro aluno: ")
aluno2 = input("Digite o nome do segundo aluno: ")
aluno3 = input("Digite o nome do terceiro aluno: ")
aluno4 = input("Digite o nome do quarto aluno: ")

# Coloca todos em uma lista
alunos = [aluno1, aluno2, aluno3, aluno4]

# Sorteia um da lista
escolhido = random.choice(alunos)

print(f"O aluno escolhido para apagar o quadro foi: {escolhido}")