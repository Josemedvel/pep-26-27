suma_total = 0
descuento = 0.1
fin = False


while not fin:
    numero = input("Ingresa el precio del producto:\t")
    try:
        numero = float(numero)
        if numero < 0:
            raise Exception()
    except:
        print("El número debe ser un número decimal válido, positivo")
    if numero == 0:
        
    