cant_32 = int(input("Cantidad de calificaciones: "))
print("Calificaciones:")
calificaciones = []
suma_calif = 0
for i in range(cant_32):
    nota = float(input())
    calificaciones.append(nota)
    suma_calif += nota

promedio = suma_calif / cant_32
print("Promedio:", f"{promedio:.2f}")