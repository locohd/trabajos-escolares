def menu ():
    print("Menu de bebidas")
    print("1. cafe su precio es de $26")
    print("2. Chocolate calientes su precio es de $35")
    print("3. Café americano su precio es de $40")
    
    opcion = int(input("Ingrese el numero de la bebida que desea: "))
    if opcion == 1:
        print("Cuanto cafe desea?")
        cantidad = int(input("Ingrese la cantidad de cafe: "))
        total = cantidad * 26
        print(f"su total de pagar es de: ${total}")
        dinero = int(input("ingrese el dinero: "))
        if dinero >= total:
            cambio = dinero - total
            print(f"su cambio es de ${cambio}")
        else:
            print("Dinero insuficiente")
            dinero_faltante = int(input("ingrese la cantidad de dinero faltante: "))
            dinero_faltante = total + dinero
            print("Pago completado")
        
    elif opcion == 2:
        print("Cuanto chocolate caliente desea?")
        cantidad = int(input("Ingrese la cantidad de chocolate caliente: "))
        total = cantidad * 35
        print(f"su total de pagar es de: ${total}")
        dinero = int(input("ingrese el dinero: "))
        if dinero >= total:
            cambio = dinero - total
            print(f"su cambio es de ${cambio}")
        else:
            print("ingrese el dinero faltante.")
            dinero_faltante = int(input("ingrese la cantidad de dinero faltante: "))
            dinero_faltante = total + dinero
            print("Pago completado")
    elif opcion == 3:
        print("Cuantos cafe americanos desea?")
        cantidad = int(input("Ingrese la cantidad de cafe americano:"))
        total = cantidad * 40
        print(f"SU total de pagar es de: ${total}")
        dinero = int(input("ingrese el dinero: "))
        if dinero >= total:
            cambio = dinero - total
            print(f"su cambio es de ${cambio}")
        else:
            print("ingrese el dinero faltante.")
            dinero_faltante = int(input("ingrese la cantidad de dinero faltante: "))
            dinero_faltante = total + dinero
            print("Pago completado")

menu()        