cant_34 = int(input("Cantidad de números: "))
print("Lista:")
lista_34 = []
for i in range(cant_34):
    lista_34.append(int(input()))

buscar = int(input("Número a buscar: "))
posicion = -1
for i in range(cant_34):
    if lista_34[i] == buscar:
        posicion = i
        break

if posicion != -1:
    print("El número", buscar, "se encuentra en la posición", str(posicion) + ".")
else:
    print("El número", buscar, "no se encuentra en la lista.")