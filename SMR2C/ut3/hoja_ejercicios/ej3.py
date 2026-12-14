import random

num_maquina = random.randint(1,100)
print(num_maquina)
max_intentos = 10
intento = 1
encontrado = False

while not encontrado and intento <= max_intentos:
    num = input("Ingresa tu intento:\t")
    try:
        num = int(num)
    except:
        continue
    if num == num_maquina:
        encontrado = True
    else:
        intento += 1
        if num > num_maquina:
            print("El número a adivinar es menor")
        else:
            print("El número a adivinar es mayor")
        print(f"Te quedan ({max_intentos - intento + 1}) intentos")

if encontrado:
    nick = input("Enhorabuena has acertado, ingresa tu nick:\t")
    with open("highscores.txt", "a",encoding="utf-8") as f:
        f.write(f"{nick}\t{intento}\tINTENTOS\n")
else:
    print("GAME OVER")



