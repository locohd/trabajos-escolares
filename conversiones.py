# Audel Guadalupe Orozco Lopez
# Programa que hace conversiobes de km - mts, mill - kms y etc
def menu():
    
    option = 0
    
    while option !=7:
        print("\n --- Menu---")
        print ("[1] km - Mts")
        print("[2] Mts - kms")
        print("[3] Mill - Kms")
        print("[4] kms - mill")
        print("[5] Mill - Mts")
        print("[6] Mts - Mill")
        print("[7] - Salir progrma")
        option = int(input("Eliga una opcion: "))
        
        if option == 1:
            Kilometros = float(input("Ingrese kilometros: "))
            metros = Kilometros * 1000
            print("Metros: ", metros)
            input("Presiona entre para continua...")
        elif option == 2:
            metros = float(input("Ingrese Metros: "))
            Kilometros = metros * 0.001
            print("kilometros: ", Kilometros)
            input("Presiona Entre para continua...")
        elif option == 3:
            Millas = float(input("Ingresan millas: "))
            Kilometros = Millas * 1.609
            print("kilometros", Kilometros)
            input("Presiona Enter para continua....")    
        elif option == 4:
            Kilometros = float(input("Ingresa kilometros: "))
            Millas = Kilometros * 0.621
            print("Millas", Millas)
            input("Presiona Enter para continua...")
        elif option == 5:
            Millas = float(input("Ingrsa millas: "))
            metros = Millas * 1609.344
            print("Metros: ", metros)
            input("Presiona Enter para continua...")        
        elif option == 6:
            metros = float(input("Ingresa metros: "))
            Millas = metros * 1609.344
            print("Millas: ", Millas)
            input("Presiona Enter para continua...")    
        elif option == 7:
            print("saliendo del Programa")
        else:
            print("Opcion no valida")        
            
                
            
       
                
menu()   
    
        
                     
            
    