num = int(input("Introduce un número entero: "))

for i in range(1, num + 1):
    for j in range(i, 0, -2):
        print(j, end=" ")
    print()