import math
def menu ():
    print("---Menu---")
    print("[1] Suma de dos numeros")
    print("[2] Sacar la hipotenusa")
    print("[3] Area del circulo")
    print("[4] Sumar, restar, multiplicar o dividir dos numeros")
    print("[5] Terminar programa")
    option = int(input("Elige una opcion: "))
    
    while option != 5:
        if option == 1:
            print("Estas en la opcion de suma")
            print("a + b")
            a = int(input("Introduce el numero: "))
            b = int(input("Introduce un numero: "))
            suma = a + b
            print("La suma de los dos numeros es: ", suma)
        elif option == 2:
            print("Estas en la opcion de hipotenusa")
            print("a^2 + b^2 = c^2")
            a = int(input("Introduce el numero: "))
            b = int(input("Introduce un numero: "))
            hipotenusa = math.sqrt(a**2 + b**2)
            print("La hipotenusa es: ", hipotenusa)
        elif option == 3:
            print("Estas en la opcion de area del circulo")
            print("A = pi * r^2")
            r = int(input("Introduce el radio del circulo: "))
            area = math.pi * r**2
            print("El area del circulo es: ", area)
        elif option == 4:
            print("Estas en la opcion de operaciones basicas")
            print("[1] Suma")
            print("[2] Resta")
            print("[3] Multiplicacion")
            print("[4] Division")
            operation = int(input("Elige una operacion: "))
            
            if operation == 1:
                print("a + b")
                a = int(input("Introduce el numero: "))
                b = int(input("Introduce un numero: "))
                result = a + b
                print("El resultado de la suma es: ", result)
            elif operation == 2:
                print("a - b")
                a = int(input("Introduce el numero: "))
                b = int(input("Introduce un numero: "))
                result = a - b
                print("El resultado de la resta es: ", result)
            elif operation == 3:
                print("a * b")
                a = int(input("Introduce el numero: "))
                b = int(input("Introduce un numero: "))
                result = a * b
                print("El resultado de la multiplicacion es: ", result)
            elif operation == 4:
                print("a / b")
                a = int(input("Introduce el numero: "))
                b = int(input("Introduce un numero: "))
                if b == 0:
                    print("Error: No se puede dividir por cero")
                else:
                    result = a / b
                    print("El resultado de la division es: ", result)
        option = int(input("Elige una opcion: "))
    print("Hasta la vista...")
    
menu()    
        
