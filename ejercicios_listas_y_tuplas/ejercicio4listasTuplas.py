numeros = []
print("Introduce los números ganadores de la lotería primitiva:")
for i in range(6):
    numero = int(input(f"Introduce el número {i+1}: "))
    numeros.append(numero)
numeros.sort()
print("Los números ganadores ordenados de menor a mayor son:")
print(numeros)