def menu():
    print("menu de opciones")
    print("[1] suma de dos numeros")
    print("[2] resta de dos numeros")
    print("[3] multiplicar dos numeros")
    print("[4] dividir dos numeros")
    print("[5] terminar programa")
    
    option = int(input("eliga opcion: "))

    while option != 5:
        if option == 1:
            print("Estas en la opcion de suma")
            print("a+b")
            a = int(input("introduce el numero: "))
            b = int(input("ingrese un numero: "))
            suma = a + b
            print("la suma de los dos numero es: ", suma)
        elif option == 2:
            print("Estas en la opcion de resta")
            print("a - b")
            a = int(input("ingrese un numero: "))
            b = int(input("ingrese un numero: "))
            resta = a - b
            print("la resta de dos numeros es: ", resta) 
        elif option == 3:
            print("Estas en la opcion de multplicacion")
            print("a * b")
            a = int(input("ingrese un numero: "))
            b = int(input("ingrese un numero: "))
            multiplicacion = a * b
            print("la multiplicacion de dos numero es: ",multiplicacion)
        elif option == 4:
            print("Estas en la opcion de division")
            print ("a / b")   
            a = int(input("ingrese un numero: "))
            b = int(input("ingrese un numero: "))
            if a == 0 or b == 0:
               
                print("Error: No se puede dividir por cero")
            else:
                division = a / b
                print("resultado", division)

        option = int(input("elige opcion"))
    print("hasta la vista...")    

menu()        
        

        





    
