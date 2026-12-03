num_primo = int(input("Número: "))
es_primo = True
if num_primo <= 1:
    es_primo = False
else:
    for i in range(2, num_primo):
        if num_primo % i == 0:
            es_primo = False
            break
if es_primo:
    print("El número", num_primo, "es primo.")
else:
    print("El número", num_primo, "no es primo.")