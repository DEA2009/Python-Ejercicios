num_a = float(input("Número 1: "))
num_b = float(input("Número 2: "))
operacion = int(input("Operación: "))

if operacion == 1:
    resultado = num_a + num_b
    print("Resultado:", int(resultado) if resultado.is_integer() else resultado)
elif operacion == 2:
    resultado = num_a - num_b
    print("Resultado:", int(resultado) if resultado.is_integer() else resultado)
elif operacion == 3:
    resultado = num_a * num_b
    print("Resultado:", int(resultado) if resultado.is_integer() else resultado)
elif operacion == 4:
    if num_b != 0:
        resultado = num_a / num_b
        print("Resultado:", int(resultado) if resultado.is_integer() else resultado)
    else:
        print("No se puede dividir entre cero.")
else:
    print("Operación no válida.")