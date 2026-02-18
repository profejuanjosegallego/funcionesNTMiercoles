#lista de notas
import random
def crear_lista_notas(cuantos):
    notas = []

    for _ in range(cuantos):
        nota = random.randint(1,5)
        notas.append(nota)
    return notas

resultado = crear_lista_notas(200)
print(resultado)