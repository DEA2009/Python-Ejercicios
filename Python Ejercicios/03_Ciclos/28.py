palabra = input("Palabra: ")
vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
contador_vocales = 0
for letra in palabra:
    if letra in vocales:
        contador_vocales += 1
print("La palabra contiene", contador_vocales, "vocales.")