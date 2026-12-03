precio = int(input("Precio: "))
porcentaje_descuento = int(input("Descuento: "))

valor_descuento = int(precio * (porcentaje_descuento / 100))
precio_final = precio - valor_descuento

print("Precio original: $" + str(precio))
print("Descuento aplicado: $" + str(valor_descuento))
print("Precio final: $" + str(precio_final))