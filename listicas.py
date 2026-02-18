#Necesito registrar 200 notas de 1 a 5 y almacenarlas en una variable
import random

notas=[]
for i in range(5):
    notaSimulada=random.randint(1,5)
    #LLenando una lista en python
    notas.append(notaSimulada)


#Metodos utiles para trabajar con listas
notas.insert(0,80)
#notas.remove(80)
#notas.pop(0)
notas.sort(reverse=True)
valor=notas.index(80)
notas.clear()

print(notas)
print(valor)

