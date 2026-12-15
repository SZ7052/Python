password = " Python2026 "

sinesp=password.strip()
lon=len(sinesp)

if lon>=8 :
    print("Longitud de contraseña válida")
else:
    print("Contraseña demasiado corta")

if sinesp.find(" ") == -1:

    print("no tiene espacio")
else:
    print("tiene espacio")

print("*"*len(sinesp[:6]) + "2026")
print(sinesp.replace("Python","******"))


