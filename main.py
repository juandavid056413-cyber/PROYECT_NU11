from utils import cargar_datos, guardar_datos
from rol_camper import menu_rol_camper
from rol_trainer import menu_rol_trainer
from coordinador import menu_coordinador
import json
import os

def menu_principal():
    while True:
        print("\n" + "="*50)
        print("   SISTEMA DE GESTION CAMPUSLANDS")
        print("="*50)
        print("Seleccione su rol:")
        print("")
        print("1. Camper")
        print("2. Trainer")
        print("3. Coordinador")
        print("4. Registrarse")
        print("5. Salir")
        print("="*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            menu_rol_camper()
        elif opcion == "2":
            menu_rol_trainer()
        elif opcion == "3":
            menu_coordinador()
        elif opcion == "4":
            pre_registrarse()
        elif opcion == "5":
            print("\nGracias por usar el sistema CampusLands.")
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion invalida. Intente nuevamente.")


def pre_registrarse():
    """
    Permite a una persona pre-registrarse ingresando datos basicos.
    Estos datos quedan en pre_registros.json hasta que el coordinador los matricule.
    """
    print("\n" + "="*50)
    print("   PRE-REGISTRO CAMPUSLANDS")
    print("="*50)
    print("Complete sus datos para pre-registrarse.")
    print("El coordinador completara su matricula posteriormente.")
    print("-"*50)

    # Cargar pre-registros existentes
    archivo_preregistros = "pre_registros.json"
    if os.path.exists(archivo_preregistros):
        with open(archivo_preregistros, "r", encoding="utf-8") as f:
            pre_registros = json.load(f)
    else:
        pre_registros = {}

    documento = input("\nDocumento de Identidad: ").strip()

    if not documento:
        print("El Documento de Identidad es obligatorio.")
        return

    # Verificar si ya existe
    if documento in pre_registros:
        print("Ya existe un pre-registro con ese Documento de Identidad.")
        print("Por favor espere a que el coordinador complete su matricula.")
        return

    # Verificar en datos principales
    datos = cargar_datos()
    if documento in datos["campers"]:
        print("Ya existe un camper registrado con ese Documento de Identidad.")
        return

    nombre = input("Nombre(s): ").strip()
    apellidos = input("Apellido(s): ").strip()
    direccion = input("Direccion: ").strip()
    acudiente = input("Acudiente: ").strip()
    telefono_celular = input("Telefono celular: ").strip()

    if not all([nombre, apellidos, direccion, acudiente, telefono_celular]):
        print("Todos los campos son obligatorios.")
        return

    # Guardar pre-registro
    pre_registros[documento] = {
        "nombre": nombre,
        "apellidos": apellidos,
        "direccion": direccion,
        "acudiente": acudiente,
        "telefono_celular": telefono_celular,
        "fecha_pre_registro": "PENDIENTE"  # El coordinador asignara fecha
    }

    with open(archivo_preregistros, "w", encoding="utf-8") as f:
        json.dump(pre_registros, f, indent=4, ensure_ascii=False)

    print("\n" + "="*50)
    print("PRE-REGISTRO EXITOSO")
    print("="*50)
    print(f"Bienvenido/a, {nombre} {apellidos}!")
    print(f"Su Documento de Identidad: {documento}")
    print("\nSus datos han sido guardados.")
    print("El coordinador completara su matricula asignando:")
    print("  - Ruta de entrenamiento")
    print("  - Trainer")
    print("  - Fechas de inicio y fin")
    print("  - Salon")
    print("\nPronto recibira confirmacion de su matricula.")


if __name__ == "__main__":
    cargar_datos()
    menu_principal()
