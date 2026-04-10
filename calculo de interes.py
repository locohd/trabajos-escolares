# Audel Guadalupe Orozco Lopez

opcion = ""

while opcion != "t":

    print("        CALCULO DE INTERESES")
    print("a) Interes Exacto en tiempo exacto (IE/TE)")
    print("b) Interes Exacto en tiempo aproximado (IE/TA)")
    print("c) Interes Ordinario en tiempo exacto (IO/TE)")
    print("d) Interes Ordinario en tiempo aproximado (IO/TA)")
    print("t) Terminar")
    

    opcion = input("Seleccione una opcion: ")

    if opcion != "t":

        C = float(input("Ingrese el Capital inicial (C): "))
        i = float(input("Ingrese la Tasa de interes (i): "))
        t = float(input("Ingrese el tiempo en dias (t): "))

        if opcion == "a":
            interes = (C * i * t) / 365
            print("Interes Exacto / Tiempo Exacto =", interes)

        elif opcion == "b":
            interes = (C * i * t) / 365
            print("Interes Exacto / Tiempo Aproximado =", interes)

        elif opcion == "c":
            interes = (C * i * t) / 360
            print("Interes Ordinario / Tiempo Exacto =", interes)

        elif opcion == "d":
            interes = (C * i * t) / 360
            print("Interes Ordinario / Tiempo Aproximado =", interes)

        else:
            print("Opcion no valida.")

    print("\nPresione ENTER para continuar...")
    input()

print("Programa terminado")