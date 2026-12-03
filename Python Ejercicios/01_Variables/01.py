nombre = input("Nombre: ")
horas = int(input("Horas trabajadas: "))
valor_hora = int(input("Valor por hora: "))

salario_total = horas * valor_hora

print("Empleado:", nombre)
print("Horas trabajadas:", horas)
print("Valor por hora: $" + str(valor_hora))
print("Salario total: $" + str(salario_total))