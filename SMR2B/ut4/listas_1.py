lista = []

i = 0
num = 0
while i < 9:
    lista.append(num)
    num += 2
    i += 1
print(lista)
lista.insert(len(lista) // 2, 100)
print(lista)

ultimo_valor = lista.pop(4)
print(ultimo_valor*2)
print(lista)
lista.append(4)
print(lista)
#lista.remove(4)
print(lista)
print(lista.count(4))
lista_sin_4 = []
for el in lista:
    if el != 4:
        lista_sin_4.append(el)
        
print(lista_sin_4)
lista_sin_4 = [x for x in lista if x != 4]
print(lista_sin_4)




