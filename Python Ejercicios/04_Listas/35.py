cant_35 = int(input("Cantidad de palabras: "))
print("Palabras:")
palabras = []
for i in range(cant_35):
    palabras.append(input())

print("Lista invertida:")
for i in range(cant_35 - 1, -1, -1):
    print(palabras[i])