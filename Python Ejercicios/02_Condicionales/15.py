valor_compra = int(input("Valor de la compra: "))

if valor_compra > 500000:
    descuento = int(valor_compra * 0.10)
else:
    descuento = 0

total_pagar = valor_compra - descuento

print("Descuento: $" + str(descuento))
print("Total a pagar: $" + str(total_pagar))