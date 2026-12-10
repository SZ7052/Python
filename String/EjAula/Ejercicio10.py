correo = " ALUMNO.DAW@EDUCA.MADRID.ORG "

sinesp=correo.strip().lower()

if sinesp.find("@") and sinesp.find(".") and sinesp.find(" ")==-1 and sinesp.endswith(".org"):
    print("Formato de correo válido")
else:
    print("Formato de correo no válido")

ind=sinesp.index("@")
print(sinesp[:ind])
print(sinesp[ind+1:])
