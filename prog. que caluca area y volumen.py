import math
print("\n. Hola que quieres hacer")
print("1. El area y volumen")
print("2. Área y volumen de un trapecio")
print("3. Volumen de un cono")
opcion = int(input("ELiga opcion: "))

if opcion == 1:
    base = float(input("ingrese la base: "))
    altura = float(input("Ingrese altura: "))
    area = base * altura
    print("La area es: ", area)
    largo = float(input("Ingrese el largo: "))
    ancho = float(input("ingrese el ancho: "))
    alto = float(input("Ingrese el alto: "))
    volumen = largo * ancho * alto
    print("El volumen es: ", volumen)
elif opcion == 2:
    B = float(input("Introduce la base mayor: "))
    b = float(input("Ingrese la base menor: "))
    h = float(input("Ingrese la altura: "))
    area = ((B + b) * h) / 2
    print("El area de trapecio es: ", area)
    B = float(input("Introduce la base mayor: "))
    b = float(input("Ingrese la base menor: "))
    h = float(input("Ingrese la altura: "))
    H = float(input("Ingrese la longitud: "))
    volumen = ((B + b) * h) / 2 * H
    print("El volumen es: ", volumen)
    
elif opcion == 3:
    r = float(input("Ingrese el radio: "))
    h = float(input("Ingresa la altura: "))
    volumen = (math.pi * r**2 * h) / 3
    print("El volumen es: ", volumen)    