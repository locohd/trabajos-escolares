#Audel Guadalupe Orozco Lopez
#Programa que hace un programa de gasolina
print("---Gasonilera---")
print ("1. Magna 22.75 ")
print("2. premium 24.99")
print("3. Disel 25.00")
opcion = int(input("Selecione una opcion: "))

if opcion == 1:
    litro = float(input("Cuanto litros desea: "))
    print("Total de pagar:", litro * 22.75)
elif opcion == 2:
    litro = float(input("Cuanto litros desea: "))
    print("Total de pagar", litro * 24.99)
elif opcion == 3:
    litro = float(input("Cuanto litros desea: "))
    print ("Total de pagar: ", litro * 25.00)        