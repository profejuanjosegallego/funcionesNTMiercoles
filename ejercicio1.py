#Registro

asesores = {
    "asesor1": "123",
    "asesor2": "345",
    "asesor3": "123",
    "asesor4": "567",
    "asesor5": "123"
}
#Login

intentos = 3
acceso = False

while intentos > 0:
    print("\n--- INICIO DE SESIÓN ---")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario in asesores and asesores[usuario] == clave:
        print("Acceso permitido")
        acceso = True
        break
    else:
        intentos -= 1
        print("Datos incorrectos")
        print("Intentos restantes:", intentos)

if acceso == True:

    print(" REGISTRO DE 100 MEDICIONES ")

    mediciones = []

    # Registrar mediciones
    for i in range(5):
        numero = int(input("Ingrese rotación: "))
        mediciones.append(numero)

    # promedio

    suma = 0

    for valor in mediciones:
        suma += valor

    promedio = suma / 5

    print("Promedio de rotación:", promedio)

    
    if promedio < 15:
        print("BAJA ROTACIÓN")
    elif promedio <= 35:
        print("ROTACIÓN NORMAL")
    else:
        print("ROTACIÓN ALTA - REABASTECER")

else:
    print("Sistema bloqueado por seguridad")
