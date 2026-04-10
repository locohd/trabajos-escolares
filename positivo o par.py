numero = int(input("Ingresa un número: "))

if numero > 0 and numero % 2 == 0:
    print("Es positivo y par")
elif numero > 0:
    print("Es positivo pero impar")
elif numero % 2 == 0:
    print("Es negativo y par")
else:
    print("Es negativo e impar")