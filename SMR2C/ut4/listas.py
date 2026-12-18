lista = ["Juan", "Isabel", 1 , True]
lista_nombre = list(str(2026))
print(lista_nombre)

lista_vacia = []
i = 1
num = 1
while i <= 9:
    lista_vacia.append(num)
    i += 1
    num += 2
print(lista_vacia)

lista_vacia.insert(len(lista_vacia) // 2, "Punto medio")
print(lista_vacia)

#print(lista_vacia.pop(9))
#print(lista_vacia)
print(lista_vacia.pop())
print(lista_vacia)
lista_vacia.append(3)

print(lista_vacia)
#quitar el primer elemento de ese valor
#lista_vacia.remove(3)
#quitar todas las ocurrencias de un valor
#lista_vacia = [x for x in lista_vacia if x != 3]
print(lista_vacia)
lista_vacia.sort()
print(lista_vacia)

