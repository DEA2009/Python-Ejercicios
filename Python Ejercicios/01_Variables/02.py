celsius = float(input("Temperatura en Celsius: "))

fahrenheit = (celsius * 9 / 5) + 32
kelvin = celsius + 273.15

print("Temperatura en Celsius:", str(int(celsius)) + "°C")
print("Temperatura en Fahrenheit:", str(round(fahrenheit, 1)) + "°F")
print("Temperatura en Kelvin:", str(round(kelvin, 2)) + " K")