import sys
import os

if len(sys.argv) != 2:
    print("Error en el número de parámetros")
    os._exit(1)

ruta_lectura = sys.argv[1]

contador = 0

try:
    with open(ruta_lectura, "r", encoding="utf-8") as f:
        for l in f:
            if l.strip() != "":
                contador += 1
    with open("lineas.txt", "w", encoding="utf-8") as f:
        f.write(str(contador))
        print("Archivo escrito!")
except Exception as e:
    print("Error:")
    print(e)