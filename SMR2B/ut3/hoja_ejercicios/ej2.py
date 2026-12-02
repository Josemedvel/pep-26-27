import sys
import os
import math

if len(sys.argv) != 2:
    print("Número incorrecto de parámetros")
    os._exit(1)
    
num = sys.argv[1]

try:
    num = int(num)
    if num < 1:
        raise Exception("")
except:
    print("El parámetro debería ser un entero positivo")
    os._exit(2)


# 12: 1,2,3,4,6,12
with open(f"divisores_{num}.txt", "w", encoding="utf-8") as f:
    i = 1
    while i <= num:
        if num % i == 0: # es divisor
            f.write(str(f"{i}\n"))
        i += 1
