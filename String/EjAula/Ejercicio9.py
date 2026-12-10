frase = " Python es fácil de aprender "

lista=frase.strip().split(" ")





print(frase + f" tiene {len(lista)} palabras")
print(" ".join(lista) + f" tiene {len(lista)} palabras")
