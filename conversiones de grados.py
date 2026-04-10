def menu():
    print("1. Convertir de grados centrigados a grados fahrenheit")
    print("2. Convertir de grados fahrenheit a grados centrigados")
    print("3. Convertir de grados Kevin a grados centrigados")
    print("4. Convertir de grados Kevina a grados fahrenheit")
    print("5. Salir")
    
    option = int(input("Eliga una opcion: "))
    return option

option = menu()    
    
while option != 5:
    if option == 1:
        grados_centrigados = float(input("Ingrese los grados centrigados: "))
        grados_centrigados = (grados_centrigados * 1.8) + 32
        print("Los grados centrigados convertidos a grados fahrenheit son: ", grados_centrigados)
    elif option == 2:
        grados_fahrenheit = float(input("Ingrese los grados fahrenheit: "))
        grados_fahrenheit = (grados_fahrenheit - 32) / 1.8
        print("Los grados fahrenheit convertidos a grados centrigados son: ", grados_fahrenheit)
    elif option == 3:
        grados_kelvin = float(input("Ingrese los grados kelvin: "))
        grados_kelvin = grados_kelvin - 273.15
        print("Los grados kelvin convertidos a grados centrigados son: ", grados_kelvin)
    elif option == 4:
        grados_kelvin = float(input("Ingrese los grados kelvin: "))
        grados_kelvin = (grados_kelvin - 273.15) * 1.8 + 32
        print("Los grados kelvin convertidos a grados fahrenheit son: ", grados_kelvin)
    elif option == 5:
        print("Hasta la vista...")
    else:
        print("Opcion no valida, por favor elija una opcion del menu")    
        
    option = menu()
print("Hasta la vista...")   
        
   
    
    
    
    
    


   