cadena = "palabra"

print(cadena[:5])
print(cadena[::-1])
print(cadena[1::2])

print(cadena.title())
print(cadena.find("boasdf"))
print(cadena.startswith("la"))
print(cadena.replace("a", "u"))
numeros = "1,6,8,4"
lista_numeros = numeros.split(",")
print(lista_numeros)
print("-".join(lista_numeros))
print(numeros.replace(",", "-"))
