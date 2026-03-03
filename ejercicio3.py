
# EPM - CONTROL DE CONSUMO DE AGUA


lideres = {
    "lider1": "111",
    "lider2": "222",
    "lider3": "333",
    "lider4": "444",
    "lider5": "555"
}

def iniciar_sesion():
    intentos = 0

    while intentos < 2:
        usuario = input("Ingrese usuario: ")
        clave = input("Ingrese contraseña: ")

        if usuario in lideres and lideres[usuario] == clave:
            print("Acceso permitido")
            return True
        else:
            intentos += 1
            print(" Datos incorrectos")

    return False

def ingresar_lecturas():
    lecturas = []

    print("\nIngrese las 20 lecturas de consumo:")

    for i in range(20):
        consumo = float(input(f"Lectura {i+1}: "))
        lecturas.append(consumo)

    return lecturas

def calcular_promedio(lista):
    suma = 0
    contador = 0

    for valor in lista:
        suma += valor
        contador += 1

    promedio = suma / contador
    return promedio

def clasificar_estado(promedio):

    if promedio < 50:
        print(" Alerta por bajo nivel de agua")
    elif promedio <= 150:
        print("Consumo estable")
    else:
        print(" Consumo alto - Abrir compuertas o redistribuir")

acceso = iniciar_sesion()

if acceso == True:
    datos = ingresar_lecturas()
    promedio = calcular_promedio(datos)

    print("\nPromedio de consumo:", promedio)

    clasificar_estado(promedio)
else:
    print("🚫 Acceso bloqueado")
