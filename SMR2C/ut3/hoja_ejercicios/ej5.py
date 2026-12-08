# Un primo es un número que solo tiene como divisores
# al 1 y a sí mismo, por lo que tendremos que
# comprobar todos los números hasta él mismo

import os

numero = input("Ingresa el número:\t")
try:
    numero = int(numero)
except:
    print("El número debe ser un entero positivo")
    os._exit(1)

i = 1
primo = True
while i <= numero and primo:
    if numero % i == 0 and i != 1 and i != numero:
        primo = False
    i += 1

with open("resultado_primo.txt", "w", encoding="utf-8") as f:
    if primo:
        f.write("Primo")
    else:
        f.write("No es primo")
