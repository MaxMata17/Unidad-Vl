import os
import struct

ARCHIVO_TXT = "coleccion_carros.txt"
ARCHIVO_BIN = "coleccion_carros.bin"

FORMATO = "<iiii"
TAMANO = struct.calcsize(FORMATO)

def crear_archivos():
    try:
        with open(ARCHIVO_TXT, "a", encoding="utf-8"):
            pass

        with open(ARCHIVO_BIN, "ab"):
            pass

        if os.path.getsize(ARCHIVO_TXT) == 0 and os.path.getsize(ARCHIVO_BIN) == 0:
            carros = [
                ("Mustang GT", "Ford", 2024, 450, 250, 95),
                ("Camaro SS", "Chevrolet", 2023, 455, 250, 90),
                ("Supra MK5", "Toyota", 2024, 382, 250, 94),
                ("Nissan GT-R", "Nissan", 2023, 565, 315, 98),
                ("Challenger SRT", "Dodge", 2023, 807, 320, 97),
                ("Huracan", "Lamborghini", 2022, 631, 325, 99),
                ("911 Turbo S", "Porsche", 2024, 640, 330, 96),
                ("M4 Competition", "BMW", 2024, 503, 290, 92),
                ("Civic Type R", "Honda", 2024, 315, 272, 85),
                ("Aventador", "Lamborghini", 2022, 769, 350, 99),
                ("Chiron", "Bugatti", 2023, 1500, 420, 100)
            ]

            for i, carro in enumerate(carros, 1):
                nombre, marca, anio, potencia, velocidad, rareza = carro

                with open(ARCHIVO_TXT, "a", encoding="utf-8") as archivo:
                    archivo.write(f"{i}|{nombre}|{marca}|{anio}\n")

                guardar_binario(i, potencia, velocidad, rareza)

            print("Colección de carros creada correctamente.")

    except OSError as e:
        print("Error al crear los archivos:", e)

def guardar_binario(id, potencia, velocidad, rareza):
    try:
        with open(ARCHIVO_BIN, "ab") as archivo:
            datos = struct.pack(FORMATO, id, potencia, velocidad, rareza)
            archivo.write(datos)

    except (OSError, struct.error) as e:
        print("Error al guardar datos:", e)

def leer_elementos():
    elementos = []

    try:
        with open(ARCHIVO_TXT, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")

                if len(datos) == 4:
                    elementos.append((
                        int(datos[0]),
                        datos[1],
                        datos[2],
                        int(datos[3])
                    ))

    except FileNotFoundError:
        print("No se encontró el archivo.")

    except (ValueError, OSError) as e:
        print("Error al leer:", e)

    return elementos

def agregar_carro():
    try:
        print("\n--- AGREGAR CARRO ---")

        nombre = input("Nombre del carro: ").strip()
        marca = input("Marca: ").strip()

        if not nombre or not marca:
            raise ValueError("Los campos no pueden estar vacíos.")

        anio = int(input("Año: "))
        potencia = int(input("Potencia en HP: "))
        velocidad = int(input("Velocidad máxima en km/h: "))
        rareza = int(input("Rareza (1-100): "))

        if not 1900 <= anio <= 2100:
            raise ValueError("Año no válido.")

        if potencia <= 0 or velocidad <= 0:
            raise ValueError("La potencia y velocidad deben ser positivas.")

        if not 1 <= rareza <= 100:
            raise ValueError("La rareza debe estar entre 1 y 100.")

        elementos = leer_elementos()
        id = max([e[0] for e in elementos], default=0) + 1

        with open(ARCHIVO_TXT, "a", encoding="utf-8") as archivo:
            archivo.write(f"{id}|{nombre}|{marca}|{anio}\n")

        guardar_binario(id, potencia, velocidad, rareza)

        print("\nCarro agregado correctamente.")

    except ValueError as e:
        print("Error:", e)

    except OSError as e:
        print("Error con los archivos:", e)

    finally:
        print("Registro finalizado.")

def mostrar_coleccion():
    print("\n--- COLECCIÓN DE CARROS ---")

    elementos = leer_elementos()

    if not elementos:
        print("No hay carros registrados.")
        return

    for id, nombre, marca, anio in elementos:
        print("\nID:", id)
        print("Carro:", nombre)
        print("Marca:", marca)
        print("Año:", anio)

def buscar_carro():
    try:
        nombre = input("\nNombre del carro que buscas: ").strip()

        if not nombre:
            raise ValueError("Debes escribir un nombre.")

        elementos = leer_elementos()
        encontrado = False

        for id, carro, marca, anio in elementos:
            if carro.lower() == nombre.lower():
                print("\nCarro encontrado")
                print("ID:", id)
                print("Nombre:", carro)
                print("Marca:", marca)
                print("Año:", anio)
                encontrado = True

        if not encontrado:
            print("No se encontró el carro.")

    except ValueError as e:
        print("Error:", e)

def mostrar_binario():
    print("\n--- ESTADÍSTICAS DE CARROS ---")

    try:
        elementos = leer_elementos()

        with open(ARCHIVO_BIN, "rb") as archivo:
            while True:
                datos = archivo.read(TAMANO)

                if not datos:
                    break

                if len(datos) != TAMANO:
                    print("Registro incompleto.")
                    break

                id, potencia, velocidad, rareza = struct.unpack(FORMATO, datos)

                carro = next((e for e in elementos if e[0] == id), None)

                if carro:
                    print("\nCarro:", carro[1])
                    print("Marca:", carro[2])
                    print("Potencia:", potencia, "HP")
                    print("Velocidad máxima:", velocidad, "km/h")
                    print("Rareza:", rareza)

    except FileNotFoundError:
        print("No existe el archivo binario.")

    except (OSError, struct.error) as e:
        print("Error al leer los datos:", e)

def menu():
    crear_archivos()

    while True:
        print("\n===== MI COLECCIÓN DIGITAL DE CARROS =====")
        print("1. Agregar carro")
        print("2. Mostrar colección completa")
        print("3. Buscar carro por nombre")
        print("4. Mostrar datos binarios")
        print("5. Salir")

        try:
            opcion = input("\nSelecciona una opción: ")

            if opcion == "1":
                agregar_carro()

            elif opcion == "2":
                mostrar_coleccion()

            elif opcion == "3":
                buscar_carro()

            elif opcion == "4":
                mostrar_binario()

            elif opcion == "5":
                print("Gracias por utilizar la colección.")
                break

            else:
                print("Opción no válida.")

        except (ValueError, OSError) as e:
            print("Error:", e)

if __name__ == "__main__":
    menu()
