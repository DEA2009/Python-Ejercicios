cantidad = int(input("Cantidad: "))
print("Números:")
positivos = 0
negativos = 0
ceros = 0
for i in range(cantidad):
    valor = float(input())
    if valor > 0:
        positivos += 1
    elif valor < 0:
        negativos += 1
    else:
        ceros += 1
print("Positivos:", positivos)
print("Negativos:", negativos)
print("Ceros:", ceros)