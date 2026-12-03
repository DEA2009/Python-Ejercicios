terminos = int(input("Cantidad de términos: "))
a = 0
b = 1
for i in range(terminos):
    print(a, end=" ")
    siguiente = a + b
    a = b
    b = siguiente
print()