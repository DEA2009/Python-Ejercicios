cant_39 = int(input("Cantidad de números: "))
print("Lista:")
lista_39 = []
for i in range(cant_39):
    lista_39.append(int(input()))

mayor_1 = lista_39[0]
for num in lista_39:
    if num > mayor_1:
        mayor_1 = num

segundo_mayor = None
for num in lista_39:
    if num != mayor_1:
        if segundo_mayor is None or num > segundo_mayor:
            segundo_mayor = num

print("El segundo número mayor es:", segundo_mayor)