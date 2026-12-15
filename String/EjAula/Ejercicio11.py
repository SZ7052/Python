codigo = " dam-2026-015 "

codigo_mayus= codigo.upper().strip()
print(codigo_mayus[-3:])
if "DAM" in codigo_mayus and codigo_mayus[-3:].isdigit() and codigo_mayus.count("-")==2 and len(codigo_mayus)==12 and codigo_mayus.find(" ")==-1:
    print("Código válido")
else:
    print("Código no válido")


