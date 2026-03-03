
# PLAZA MINORISTA - CADENA DE FRÍO

encargados = {
    "enc1@plaza.com": "111",
    "enc2@plaza.com": "222",
    "enc3@plaza.com": "333",
    "enc4@plaza.com": "444",
    "enc5@plaza.com": "555"
}

def iniciar_sesion():
    intentos = 0

    while intentos < 3:
        correo = input("Ingrese correo: ")
        clave = input("Ingrese contraseña: ")

        if correo in encargados and encargados[correo] == clave:
            print("✅ Acceso permitido")
            return True
        else:
            intentos += 1
            print("❌ Datos incorrectos")

    return False

def ingresar_mediciones():
    temperaturas = []

    print("\nIngrese las 100 mediciones de temperatura:")

    for i in range(100):
        temp = float(input(f"Medición {i+1}: "))
        temperaturas.append(temp)

    return temperaturas


def gestionar_lista(lista):

     # Eliminar última medición
    lista.pop()
    print("Última medición eliminada.")

    #Buscar posición de una medición
    valor_buscar = float(input("Ingrese temperatura a buscar: "))

    if valor_buscar in lista:
        posicion = lista.index(valor_buscar)
        print("La temperatura está en la posición:", posicion)
    else:
        print("Temperatura no encontrada.")

    # Eliminar por posición
    pos_eliminar = int(input("Ingrese posición a eliminar: "))

    if pos_eliminar >= 0 and pos_eliminar < len(lista):
        lista.pop(pos_eliminar)
        print("Medición eliminada correctamente.")
    else:
        print("Posición inválida.")

    return lista

def calcular_promedio(lista):
    suma = 0
    contador = 0

    for valor in lista:
        suma += valor
        contador += 1

    promedio = suma / contador
    return promedio


#  Clasificar riesgo sanitario
def clasificar_riesgo(promedio):

    if promedio >= 2 and promedio <= 4:
        print("✅ Temperatura segura")
    elif promedio > 4 and promedio <= 8:
        print("⚠️ Temperatura en observación")
    else:
        print("🚨 Temperatura peligrosa")


acceso = iniciar_sesion()

if acceso == True:
    datos = ingresar_mediciones()
    datos = gestionar_lista(datos)

    promedio = calcular_promedio(datos)

    print("\nPromedio final:", promedio)

    clasificar_riesgo(promedio)

else:
    print("🚫 Acceso bloqueado")
