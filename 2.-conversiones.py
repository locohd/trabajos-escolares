#Audel Guadalupe Orozco Lopez
#Programa que hace conversiobes de  militros, galones - litros y etc
def menu():
    print("1. Convertir mililitros a litros")
    print("2. Convertir litros a galones")
    print("3. Convertir galones a litros")
    print("4. Convertir litros a mililitros")
    opcion = int(input("Seleccione una opción: "))
    
    if opcion == 1:
        mililitros = float(input("Ingrese la cantidad de mililitros: "))
        litros = mililitros / 1000
        print(f"{mililitros} mililitros son {litros} litros.")
    elif opcion == 2:
        litros = float(input("Ingrese la cantidad de litros: "))
        galones = litros / 3.78541
        print(f"{litros} litros son {galones} galones.")
    elif opcion == 3:
        galones = float(input("Ingrese la cantidad de galones: "))
        litros = galones * 3.78541
        print(f"{galones} galones son {litros} litros.")
    elif opcion == 4:
        litros = float(input("Ingrese la cantidad de litros: "))
        mililitros = litros * 1000
        print(f"{litros} litros son {mililitros} mililitros.")
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 4.")


menu()