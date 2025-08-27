#programa para sortear a mega sena 


import random #importa a biblioteca de numeros aleatorios

n = random.sample(range(1, 61), 6) #define a variavel n com os numeros

n.sort()

print("Numeros sorteados da mega sena:", n)#mostra para os usuarios



