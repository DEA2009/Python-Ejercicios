segundos_totales = int(input("Segundos: "))

horas_calc = segundos_totales // 3600
segundos_sobrantes = segundos_totales % 3600
minutos_calc = segundos_sobrantes // 60
segundos_finales = segundos_sobrantes % 60

print(segundos_totales, "segundos equivalen a:")
print(horas_calc, "hora(s)")
print(minutos_calc, "minuto(s)")
print(segundos_finales, "segundo(s)")