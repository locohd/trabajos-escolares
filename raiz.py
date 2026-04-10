import math
entrada = float(input("ingrese un numero: "))
if entrada < 0:
    print("Error: No se puede calcular la raíz cuadrada de un número negativo.")
else:
    raiz_cuadrada = entrada ** 0.5
    print("La raíz cuadrada de", entrada, "es:", raiz_cuadrada)