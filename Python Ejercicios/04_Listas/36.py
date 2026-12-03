cant_36 = int(input("Cantidad de números: "))
print("Lista:")
lista_36 = []
for i in range(cant_36):
    lista_36.append(int(input()))

sin_repetidos = []
for num in lista_36:
    if num not in sin_repetidos:
        sin_repetidos.append(num)

print("Lista sin elementos repetidos:")
for num in sin_repetidos:
    print(num)