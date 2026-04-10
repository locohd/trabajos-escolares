#Audel Guadalupe Orozco Lopez
#Programa que calcula el area y la cicunferencia de un circulo dado su radio
import math

radio = float(input("ingese un el radio del circulo: "))

cicuferencia = 2 * math.pi * radio
area = math.pi * radio**2

print("circunferencia: ", cicuferencia)
print("area: ", area)

