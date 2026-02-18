import random
def crear_lista_notas(cantidadNotas):
    notas=[]
    for _ in range(cantidadNotas):
        nota=random.randint(1,5)
        notas.append(nota)
    return notas 

resultado=crear_lista_notas(200)
print(resultado)
