
# SISTEMA METRO - MONITOREO

operadores = {
    "operador1@metro.com": "123",
    "operador2@metro.com": "456",
    "operador3@metro.com": "789",
    "operador4@metro.com": "abc",
    "operador5@metro.com": "xyz"
}

def iniciar_sesion():
    intentos = 0

    while intentos < 5:
        correo = input("Ingrese su correo: ")
        clave = input("Ingrese su contraseña: ")

        if correo in operadores and operadores[correo] == clave:
            print("✅ Acceso concedido")
            return True
        else:
            intentos += 1
            print("Datos incorrectos. Intento:", intentos)

    return False

def ingresar_mediciones():
    tiempos = []

    print("\nIngrese las 50 mediciones en segundos:")

    for i in range(50):
        tiempo = float(input(f"Medición {i+1}: "))
        tiempos.append(tiempo)

    return tiempos

def calcular_promedio(lista):
    promedio = sum(lista) / len(lista)
    return promedio

def clasificar_servicio(promedio):

    if promedio > 180:
        print("Demora crítica")
    elif promedio > 120:
        print("Congestión severa - Activar plan de contingencia")
    else:
        print(" Operación normal")


acceso = iniciar_sesion()

if acceso == True:
    tiempos = ingresar_mediciones()
    promedio = calcular_promedio(tiempos)

    print("\nPromedio de espera:", promedio, "segundos")

    clasificar_servicio(promedio)
else:
    print("Acceso bloqueado. Superó el número de intentos.")
