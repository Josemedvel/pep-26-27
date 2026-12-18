import random

random.seed(0)
lista = []

for i in range(100):
    lista.append(random.randint(0,100))

print(lista)
lista.sort(reverse=True)
print(lista)
lista.reverse()
print(lista)

lista_desordenada = []
for i in range(10):
    print()
    lista_desordenada.append(random.randint(1,100))
print(lista_desordenada)

ordenado = False
while not ordenado:
    cambio = False
    for i in range(len(lista_desordenada) - 1):
        if lista_desordenada[i] < lista_desordenada[i+1]:
            aux = lista_desordenada[i]
            lista_desordenada[i] = lista_desordenada[i + 1]
            lista_desordenada[i + 1] = aux
            cambio = True
    if not cambio: # no ha habido cambio, está ordenada
        ordenado = True
print(lista_desordenada)
        
            
    


