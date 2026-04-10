import math
def menu():
    print("seleccione una opcion")
    print("1. seno")
    print("2. coseno")
    print("3. tangente")
    opcion = int(input("ingrese su opcion: "))
    if opcion == 1:
        num = float(input("ingrese el numero en grados: "))
        print("el seno de", num, "es:", math.sin(math.radians(num)))
    if opcion == 2:
        num = float(input("ingrese el numero en grados: "))
        print("el coseno de", num, "es:", round(math.cos(math.radians(num)), 2))
    if opcion == 3:
        num = float(input("ingrese el numero en grados: "))
        print("la tangente de", num, "es:", math.tan(math.radians(num)))    
menu()        