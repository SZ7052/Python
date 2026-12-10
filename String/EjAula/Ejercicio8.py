frase = "Programar en Python requiere práctica"
frasepeq=frase.lower().replace("á","a")



print(frasepeq.count("a"))

cont=0
if "a" in frasepeq:
    for i in range (len(frasepeq)):
        if frasepeq[i]=="a":
            cont+=1
print(cont)