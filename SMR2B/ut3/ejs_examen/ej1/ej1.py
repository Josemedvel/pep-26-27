import sys
import os

if len(sys.argv) != 4:
    print("Número de parámetros incorrecto")
    os._exit(1)

busqueda_ruta = sys.argv[1]
lectura_ruta = sys.argv[2]
escritura_ruta = sys.argv[3]

busqueda_txt = ""
contador = 0

try:
    with open(busqueda_ruta, "r", encoding="utf-8") as f:
        busqueda_txt = f.read()
    with open(lectura_ruta, "r", encoding="utf-8") as f:
        for l in f:
            if busqueda_txt in l:
                contador += 1
    with open(escritura_ruta, "w", encoding="utf-8") as f:
        f.write(str(contador))
except Exception as e:
    print("Ha habido un fallo")
    print(e)
    os._exit(2)