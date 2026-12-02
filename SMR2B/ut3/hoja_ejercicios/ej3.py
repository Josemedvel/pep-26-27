import random

random.seed(0)
max_intentos = 10
intentos = max_intentos
num_adivinar = random.randint(0, 100)
print(num_adivinar)

while intentos > 0:
    num = input("Dime tu prueba:\t")
    try:
        num = int(num)
    except:
        print("Te has equivocado con el formato, se piden enteros positivos")
        continue
    if num == num_adivinar:
        print("Enhorabuena")
        nick = input("Ingresa tu nick:\t")
        with open("highscores.txt", "a", encoding="utf-8") as f:
            f.write(f"{nick} {max_intentos-(intentos-1)} INTENTOS\n")
        break
    else:
        if num < num_adivinar:
            print("El número es mayor")
        else:
            print("El número es menor")
    intentos -= 1
    
if intentos == 0:
    print("Has perdido")