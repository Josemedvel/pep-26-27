import sys
import os

if len(sys.argv) != 2:
    os._exit(1)
texto = ""
try:
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        texto = f.read()
except:
    os._exit(2)

en_palabra = False
inicio_palabra = None
fin_palabra = None
palabra = ""
contador = 0
for i in range(len(texto)):
    if texto[i].strip() != "" and not en_palabra: # deberíamos empezar a contar la palabra desde aquí
        en_palabra = True
        inicio_palabra = i
        fin_palabra = None
        palabra += texto[i]
    elif texto[i].strip() != "" and en_palabra: #hay que continuar la misma palabra
        palabra += texto[i]
    elif texto[i].strip() == "" and en_palabra: # espacio mientras buscaba el fin de la palabra
        print(palabra)
        palabra = ""
        en_palabra = False
        contador += 1
    else:
        pass
if en_palabra:
    print(palabra)
    contador += 1
try:
    with open("conteo.txt", "w", encoding="utf-8") as f:
        f.write(str(contador))
except:
    os._exit(3)
    
    
    
    
    
    