Nombre="Clara Gómez"
Ciclo="Desarrollo de Aplicaciones Web"
Curso="Segundo"


cadena=f"DATOS DEL ESTUDIANTE Nombre: {Nombre} \nCiclo: {Ciclo} Curso: {Curso}"
if "Clara" in cadena and "DAM" not in cadena:
    print(cadena.replace("Clara Gómez","Carlos Martín"))