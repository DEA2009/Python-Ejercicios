cant_37 = int(input("Cantidad de números: "))
print("Lista:")
lista_37 = []
for i in range(cant_37):
    lista_37.append(int(input()))

for i in range(cant_37):
    for j in range(0, cant_37 - i - 1):
        if lista_37[j] > lista_37[j + 1]:
            aux = lista_37[j]
            lista_37[j] = lista_37[j + 1]
            lista_37[j + 1] = aux

print("Lista ordenada:")
for num in lista_37:
    print(num)