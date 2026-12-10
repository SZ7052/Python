texto = "Python permite crear programas de forma sencilla"

textopeq=texto.lower()
indice=0
if "python" in textopeq:
    print("La palabra se encuentra en el texto")
    indice=textopeq.find("python")
    print(texto[indice:indice+6])
else:
    print("La palabra no se encuentra en el texto")

