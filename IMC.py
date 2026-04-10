# Audel Guadalupe Orozco Lopez

peso = float(input("Ingrese su peso en kg: "))
altura = float(input("Ingrese su altura en metros (ej. 1.75): "))

imc = peso / (altura * altura)

print("Su Índice de Masa Corporal (IMC) es:", imc)

if imc < 18.5:
    print("Peso insuficiente")
elif imc < 25:
    print("Peso normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")