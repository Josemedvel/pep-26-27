import sys
import os

if len(sys.argv) != 2:
    print("Número incorrecto de parámetros")
    os._exit(1)

num = sys.argv[1]

try:
    num = int(num)
    if num <= 0:
        raise Exception()
except:
    print("El parámetro debe ser un entero positivo")
    os._exit(2)
nombre = f"divisores_{num}.txt"

with open(nombre, "w", encoding="utf-8") as f:
    for i in range(1, num+1):
        if num % i == 0:
            f.write(f"{i}\n")

        
        
        
        
        
        