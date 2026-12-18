cadena = "palabra"
print(cadena[:5]) # palab
print(cadena[1::2]) #aar
print(cadena[::-1]) # arbalap

#mayusculas
print(cadena.upper())
#title
print(cadena.title())

# si está el índice, si no
# -1
print(cadena.find("bra"))

# reemplazo
print(cadena.replace("a", "u"))

# separación
numeros = "1,2,3,8,5,1,89"
lista_numeros = numeros.split(",")
print(lista_numeros)

numero = 2026
lista_digitos = [x for x in str(numero)]
print([int(x) for x in str(numero)])

print("hoasdfnlas".join(lista_digitos))

print("CMO-0314".startswith("CMO"))
