cant_38 = int(input("Cantidad de elementos: "))
print("Lista 1:")
lista1 = []
for i in range(cant_38):
    lista1.append(int(input()))

print("Lista 2:")
lista2 = []
for i in range(cant_38):
    lista2.append(int(input()))

lista_combinada = []
for num in lista1:
    lista_combinada.append(num)
for num in lista2:
    lista_combinada.append(num)

print("Lista combinada:")
for num in lista_combinada:
    print(num)