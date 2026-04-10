import math
capital = float(input("Ingrese el capital: "))
tiempo = float(input("Ingrese el tiempo en años: "))
capital_final = float(input("Ingrese el capital final: "))
i = ((capital_final / capital)-1 ) / tiempo
print(f"Su tasa de intres es de: % {i}")