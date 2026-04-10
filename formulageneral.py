#Audel Guadalupe Orozco Lopez
#Programa que resuelve la formula general de segundo grado
import math

class FormulaGeneral:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def resolver(self):
        discriminante = self.b**2 - 4*self.a*self.c

        if discriminante < 0:
            return "No tiene soluciones reales"

        x1 = (-self.b + math.sqrt(discriminante)) / (2*self.a)
        x2 = (-self.b - math.sqrt(discriminante)) / (2*self.a)

        return x1, x2
    
a = float(input("ingresa a: "))   
b = float(input("Ingresa b: "))
c = float(input("Ingresa c: "))

ecuacion = FormulaGeneral(a, b, c)
resultado = ecuacion.resolver()

print("Resultado:", resultado)
