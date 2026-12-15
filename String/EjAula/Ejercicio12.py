datos = "Mario Delgado;2DAW;Programación;8.5"

datos_separados = datos.split(";")
Nombre_del_estudiante = datos_separados[0].strip()
Curso=datos_separados[1].strip()
Modulo=datos_separados[2].strip()
Calificacion=datos_separados[3].strip()

print(f"Nombre:{Nombre_del_estudiante}\nCurso:{Curso}\nModulo:{Modulo}\nCalificacion:{Calificacion}")
