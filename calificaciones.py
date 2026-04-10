#Audel Guadalupe Orozco Lopez
#Programa que califica a un estudiante segun su calificacion
calificaciones = float(input("Ingrese la calificación del estudiante: "))
if calificaciones >= 10:
    print("excelente")
elif calificaciones >= 9:
    print("muy bueno")
elif calificaciones >= 6:
    print("bueno")    
else:
    print("reprobado")