opcion = ""

opcion = ""

while opcion.lower() != "t":

    print("==============================================")
    print("1. Bucle For")
    print("2. Bucle While")
    print("3. Bucle Do-While")
    print("T. Terminar")
    print("==============================================")

    opcion = input("Seleccionar: ")

    if opcion == "1":
        print("Se esta ejecutando el bucle for...")
        print("Numeros menores a 100 de manera descendente:")

        for i in range(100, 0, -1):
            print(i, end=" ")

        print()
        input("Presiona Enter para continuar...")

    elif opcion == "2":
        print("Se esta ejecutando el bucle while...")
        contador = 100

        while contador >= 1:
            print(contador, end=" ")
            contador -= 1

        print()
        input("Presiona Enter para continuar...")

    elif opcion == "3":
        print("Se esta ejecutando el bucle do-while...")
        contar = 100

        while True:
            print(contar, end=" ")
            contar -= 1
            if contar == 0:
                break

        print()
        input("Presiona Enter para continuar...")

    elif opcion.lower() == "t":
        print("Terminando programa...")

    else:
        print("Opcion invalida...")
        input("Presiona Enter para continuar...")