#funcion para crear una lista que almacene estudiantes
def crear_lista_estudiantes(numeroEstudiantes):
    estudiantes = []

    for _ in range(numeroEstudiantes):
        estudiante = {}
        estudiante["id"] = input("id: ")
        estudiante["nombre"] = input("nombre completo: ")
        estudiante["documento"] = input("Documento: ")
        estudiante["semestre"] = input("semestre cursado: ")
        estudiantes.append(estudiante)
    return estudiantes

#las funciones se prueban llamandolas o invocandolas
resultado = crear_lista_estudiantes(3)
print (resultado)