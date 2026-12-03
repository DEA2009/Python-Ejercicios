num_fact = int(input("Número: "))
factorial = 1
for i in range(1, num_fact + 1):
    factorial *= i
print("El factorial de", num_fact, "es:", factorial)