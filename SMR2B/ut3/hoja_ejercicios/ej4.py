#1. Recoger parámetros
#	1.1 Importar sys.argv
#	1.2 ¿Cuántos parámetros necesito? --> 2
#	1.3 ¿Cuántas posiciones tiene sys.argv? --> 3
#		1.3.1 ¿Posición del caracter? --> 1
#		1.3.2 ¿Posición del fichero? --> 2
#	1.4 ¿Hay que convertir los parámetros? --> No
#	1.5 ¿Hay que validar el 1er parámetro? --> sí, una letra, no vacía
#	1.6	¿Hay que validar el 2º parámetro? --> No, hay que gestionar excepción
#2.	Conteo de caracter en texto
#	2.1 Opción de usar caracter in texto
#	2.2 Opción de usar for i in range(len(texto)) como índice
#3. Leer un fichero de texto
#	3.1 ¿Es lectura o escritura? --> L
#	3.2 ¿Es binario? --> No
#	3.3 ¿Sé la ruta? --> Sí, es mi segundo parámetro de ejecución
#4.	Gestión de errores
#	4.1 Cosas problemáticas: abrir archivo que no sabemos si existe
#	4.2 Directiva de error: Acabar con codigo 1
#5. Escritura
#	5.1 Abrir archivo para esribir
#	5.2 ¿Con "a" o con "w"? --> "w"

import sys
import os

if len(sys.argv) != 3:
    print("error de numero de parámetros")
    os._exit(1)

caracter = sys.argv[1].strip()
ruta = sys.argv[2]

if len(caracter) != 1:
    print("longitud de caracter incorrecta")
    os._exit(2)

texto = ""
try:
    with open(ruta, "r", encoding="utf-8") as f:
        texto = f.read()
except:
    print("Ruta no existe")
    os._exit(3)

contador_caracter = 0

for letra in texto:
    if letra == caracter:
        contador_caracter += 1

with open("conteo_letras.txt", "w", encoding="utf-8") as f:
    f.write(str(contador_caracter))
print("FINITO")



