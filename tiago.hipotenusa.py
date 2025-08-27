import math

cateto_oposto = float(input("Digite o comprimento do cateto oposto: ")) #Cliente digita o comprimento do cateto oposto
cateto_adjacente = float(input("Digite o comprimento do cateto adjacente: ")) #Cliente digita o comprimento do cateto oposto

hipotenusa = math.sqrt(cateto_oposto ** 2 + cateto_adjacente ** 2) #Descobre a hipotenusa (CAT.OP ao quadrado + CAT.ADJ ao quadrado)

print("O comprimento da hipotenusa é: ", hipotenusa) #Mostra o resultado ao cliente