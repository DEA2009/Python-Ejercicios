num_a = int(input("Número A: "))
num_b = int(input("Número B: "))

auxiliar = num_a
num_a = num_b
num_b = auxiliar

print("Después del intercambio:")
print("Número A:", num_a)
print("Número B:", num_b)