#Audel Guadalupe Orozco Lopez
#Programa que simula un cajero automatico con opciones de consultar saldo, depositar, retirar y salir
saldo = 1000
intetos = 0

print("---Cajero automatico---")
while intetos < 3:
    pin = int(input("ingresa tu pin: "))
    if pin == 1234:
        print("Acesso concedido\n")
        break
    else:
        print("Pin incorreto ")
        intetos +=1
        
if intetos == 3:
    print("Trajeta bloqueda ")
else:
    while True:
        print("\n1. Consultar saldo")
        print("2. Depositar ")
        print("3. Retirar")
        print("4. Salir") 
        opcion = int(input("Selecione una opcion: "))
        
        if opcion == 1:
            print(f"Tu saldo es: $ {saldo}")
        elif opcion == 2:
            deposito = int(input("Cantidad a depositar: "))
            
            if deposito > 0:
                saldo += deposito
                print(f"deposito existoso. Su nuevo saldo ${saldo}")
            else:
                print("Cantidad inavlidad")
        elif opcion == 3:
            Retiro = int(input("Cuanto desea retirar: "))
            
            if Retiro <= 0:
                print("Cantidad invalidad")
            elif Retiro > saldo:
                print("Fondos insuficientes")
            else:
                saldo -= Retiro
                print(f"Retiro existoso. Su nuevo saldo$ {saldo}")
        elif opcion == 4:
            print("Gracia por usar el cajero")
            break
        else:
            print("Opcion no valiada")
                        
                
                    
                                   
    
    