
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar atleta")
    print("2. Buscar atleta")
    print("3. Eliminar atleta")
    print("4. Actualizar estado")
    print("5. Mostrar atletas")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:

        texto = input("ingrese una opción: ")

        try:
            opcion = int(texto)
        except ValueError:
            print("Error: debe ingresar un número entero.")
            continue

        if 1 <= opcion <= 6:
            return opcion
        print("Error: la opción debe estar entre 1 y 6.")



def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(texto):
    try:
        edad = int(texto)
    except ValueError:
        return False
    return edad > 0


def validar_rendimiento(texto):
    try:
        rendimiento = float(texto)
    except ValueError:
        return False
    return 0 <= rendimiento <= 10


def agregar_atleta(lista):
    nombre = input("Nombre completo: ")

    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacío ni ser solo espacios.")
        return

    edad = input("Edad: ")
    if not validar_edad(edad):
        print("Error: la edad debe ser un número entero mayor que cero.")
        return

    rendimiento = input ("Rendimiento (0 - 10): ")
    if not validar_rendimiento(rendimiento):
        print("Error: el rendimiento debe ser un número entre 0 y 10")
        return

    atleta = {
        "nombre": nombre.strip(),
        "edad": int(edad),
        "rendimiento": float(rendimiento),
        "activo": False,
    }
    lista.append(atleta)
    print("Atleta registrado correctamente.")



def buscar_atleta(lista, nombre):
    for posicion in range(len(lista)):
        if lista[posicion]["nombre"] == nombre:
            return posicion
    return -1



def actualizar_estado(lista):
    for atleta in lista:
        if atleta["rendimiento"] >= 7.5:
            atleta["activo"] = True
        else:
            atleta["activo"] = False


def mostrar_atleta(atleta):
    estado = "ACTIVO" if atleta["activo"] else "INACTIVO"
    print(f"Nombre: {atleta['nombre']}")
    print(f"Edad: {atleta['edad']}")
    print(f"Rendimiento: {atleta['rendimiento']}")
    print(f"Estado: {estado}")


def mostrar_atletas(lista):
    actualizar_estado(lista)

    print("\n=== LISTA DE ATLETAS ===")

    if len(lista) == 0:
        print("No hay atletas registrados.")
        return
    
    for atleta in lista:
        mostrar_atleta(atleta)
        print("*" * 44)



def main():
    atletas = []  
    opcion = 0

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_atleta(atletas)

        elif opcion == 2:
            nombre = input("Nombre del atleta a buscar: ").strip()
            posicion = buscar_atleta(atletas, nombre)

            if posicion != -1:
                print(f"Atleta encontrado en la posición {posicion}:")
                mostrar_atleta(atletas[posicion])

            else:
                print(f"El atleta '{nombre}' no se encuentra registrado.")

        elif opcion == 3:
            nombre = input("Nombre del atleta que desea eliminar: ").strip()
            posicion = buscar_atleta(atletas, nombre)

            if posicion != -1:
                atletas.pop(posicion)
                print(f"El atleta '{nombre}' fue eliminado.")

            else:
                print(f"El atleta '{nombre}' no se encuentra registrado.")

        elif opcion == 4:
            actualizar_estado(atletas)
            print("Estado de los atletas actualizado.")

        elif opcion == 5:
            mostrar_atletas(atletas)

        else:
            print("Gracias por usar el sistema. Vuelva Pronto")


if __name__ == "__main__":
    main()