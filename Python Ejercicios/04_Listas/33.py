cant_33 = int(input("Cantidad de números: "))
print("Números:")
numeros_33 = []
pares = 0
impares = 0
for i in range(cant_33):
    n = int(input())
    numeros_33.append(n)
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Pares:", pares)
print("Impares:", impares)