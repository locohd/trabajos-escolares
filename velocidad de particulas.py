v1 = float(input("Ingresa velocidad: "))
t = float(input("Ingresa tiempo: "))
v2 = v1 + v1 * t +(0.5 * 9.8 * t**2)
print(f"La velocidad de la partícula es m/s: {v2}")