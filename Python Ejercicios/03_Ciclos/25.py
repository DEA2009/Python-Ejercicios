cantidad_notas = int(input("Cantidad de notas: "))
print("Notas:")
suma_notas = 0
for i in range(cantidad_notas):
    nota = float(input())
    suma_notas += nota
promedio = suma_notas / cantidad_notas
print("El promedio de las notas es:", f"{promedio:.2f}")