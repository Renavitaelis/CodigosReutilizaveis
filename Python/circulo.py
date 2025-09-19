class Circulo:
    def __init__(self, diametro_em_cm):
        self.diametro=diametro_em_cm
    def calcular_circunferencia(self):
        return 3.14159 * self.diametro
    def calcular_area(self):
        return (3.14159 * self.diametro**2)/4

c1=Circulo(1)
c2=Circulo(5)
c3=Circulo(7)

print(f'A área de c1 é {c1.calcular_area()} cm^2')
print(f'A circunferencia de c1 é {c1.calcular_circunferencia()} cm')
print(f'A área de c2 é {c2.calcular_area()} cm^2')
print(f'A circunferencia de c2 é {c2.calcular_circunferencia()} cm')
print(f'A área de c3 é {c3.calcular_area()} cm^2')
print(f'A circunferencia de c3 é {c3.calcular_circunferencia()} cm')
