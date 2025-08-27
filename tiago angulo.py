import math

angulo = float(input("Digite um ângulo em graus: "))

# Converter para radianos
rad = math.radians(angulo)

# Calcular seno, cosseno e tangente
seno = math.sin(rad)
cosseno = math.cos(rad)
tangente = math.tan(rad)

print(f"O ângulo de {angulo}° tem:")
print(f"Seno = {seno:.4f}")
print(f"Cosseno = {cosseno:.4f}")
print(f"Tangente = {tangente:.4f}")