#necesito registrar 200 notas de 1 a 5 y almacenarlas en una variable
import random

notasSimulada = random.randint(1,5)
notas = []
for i in range(5):
    notasSimulada = random.randint(1,5)
    #llenando una lista en python
    notas.append(notasSimulada)

#Metodos utiles para trabajar con listas
notas.insert(0,80)
#notas.remove(80)
#notas.pop(0)
notas.sort(reverse=True)
valor = notas.index(80)
notas.clear()

print(notas)
print(valor)
