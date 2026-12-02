num_vocales = 0
frase = input("Escribe tu frase:\t")
for letra in frase:
    if letra in "aeiouáéíóúAEIOUÁÉÍÓÚüÜ":
        num_vocales += 1
with open("num_vocales.txt", "w", encoding="utf-8") as f:
    f.write(str(num_vocales))