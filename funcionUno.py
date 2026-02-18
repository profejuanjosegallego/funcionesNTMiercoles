#Funcion para crear una lista que almacena estudiantes
def crear_lista_estudiantes(numeroEstudiantes):
    estudiantes=[]
    for _ in range(numeroEstudiantes):
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["nombre"]=input("nombres completos: ")
        estudiante["documento"]=input("documento: ")
        estudiante["semestre"]=input("semestre cursado: ")
        estudiantes.append(estudiante)
    return estudiantes

#Las funciones se prueban llamandolas (invocandolas)
resultado=crear_lista_estudiantes(3)
print(resultado)