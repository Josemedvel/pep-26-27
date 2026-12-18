import random

random.seed(0)

lista = []
for i in range(10):
    lista.append(random.randint(0,100))
print(lista)
lista.sort(reverse=True)
print(lista)




