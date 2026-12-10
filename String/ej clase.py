texto= "Holaaaa lala"
cont=0
if "a" in texto:
    for i in range (0,len(texto)):
        if texto[i]=="a":
            cont+=1
print(cont)