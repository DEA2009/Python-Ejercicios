cant_31 = int(input("Cantidad de números: "))
print("Números:")
numeros_31 = []
for i in range(cant_31):
    numeros_31.append(int(input()))

mayor = numeros_31[0]
menor = numeros_31[0]
for num in numeros_31:
    if num > mayor:
        mayor = num
    if num < menor:
        menor = num

print("Mayor:", mayor)
print("Menor:", menor)