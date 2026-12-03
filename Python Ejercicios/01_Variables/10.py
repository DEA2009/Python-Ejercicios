pesos = int(input("Pesos colombianos: "))

dolares = pesos / 4000
euros = pesos / 4600

print("Pesos colombianos: $" + str(pesos))
print("Dólares: $" + f"{dolares:.2f}" + " USD")
print("Euros: €" + f"{euros:.2f}" + " EUR")