import sys
import os

if len(sys.argv) != 2:
    print("Error en el número de parámetros")
    os._exit(1)

ruta_lectura = sys.argv[1]
texto_comp = ""
contador_min = 0
ruta_escritura = "minusculas.txt"

try:
    with open(ruta_lectura, "r", encoding="utf-8") as f:
        texto_comp = f.read()
except Exception as e:
    print("Error:")
    print(e)
    os._exit(2)

#print(f"'{texto_comp}'")
for l in texto_comp:
    if l.strip() != "" and l.lower() == l:
        contador_min += 1
try:
    with open(ruta_escritura, "w", encoding="utf-8") as f:
        f.write(str(contador_min))
except Exception as e:
    print("Error:")
    print(e)
    os._exit(3)


