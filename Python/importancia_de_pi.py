import math

def calcular_circunferencia(pi_aproximado):
    raio_orbita_terra_km = 149.6e6  # Raio médio da órbita da Terra em quilômetros
    circunferencia_aproximada = 2 * pi_aproximado * raio_orbita_terra_km
    return circunferencia_aproximada

# Aproximação de pi com 3.14
circunferencia_314 = calcular_circunferencia(3.14)

# Aproximação de pi com várias casas decimais
circunferencia_precisa = calcular_circunferencia(math.pi)

print("Circunferência com pi = 3.14:", circunferencia_314, "quilômetros")
print("Circunferência com pi preciso:", circunferencia_precisa, "quilômetros")
