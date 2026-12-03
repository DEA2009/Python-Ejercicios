cant_40 = int(input("Cantidad de productos: "))
print("Productos:")
productos = []
for i in range(cant_40):
    productos.append(input())

print("Lista de compras:")
for i in range(cant_40):
    print(str(i + 1) + ".", productos[i])