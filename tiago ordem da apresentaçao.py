# Programa para sortear alguem 
# Diogo Maia 
#26/08/25

import random
# Lendo os nomes dos alunos
aluno1 = input("Digite o nome do primeiro aluno: ")
aluno2 = input("Digite o nome do segundo aluno: ")
aluno3 = input("Digite o nome do terceiro aluno: ")
aluno4 = input("Digite o nome do quarto aluno: ")

# Colocando em uma lista
alunos = [aluno1, aluno2, aluno3, aluno4]

# Embaralhando a ordem
random.shuffle(alunos)

# Mostrando a ordem sorteada
print("\nOrdem de apresentação:")
for i, nome in enumerate(alunos, start=1):
    print(f"{i}º - {nome}")
    