frase = input("Escribe tu frase:\t")
vocales = "aeiouáéíóúü"
contador = 0

for letra in frase:
    if letra.lower() in vocales:
        contador += 1

with open("num_vocales.txt", "w", encoding="utf-8") as f:
    f.write(str(contador))
        