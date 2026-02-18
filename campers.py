# campers.py
# Funciones de gestion de campers (usadas por el Coordinador)
from utils import cargar_datos, guardar_datos

def registrar_camper():
    datos = cargar_datos()

    print("\n--- REGISTRO DE CAMPER ---")

    documento = input("Documento de Identidad del camper: ").strip()

    if documento in datos["campers"]:
        print("Ese Documento de Identidad ya existe.")
        return

    nombre = input("Nombre: ").strip()
    apellidos = input("Apellidos: ").strip()
    direccion = input("Direccion: ").strip()
    acudiente = input("Acudiente: ").strip()
    telefono_celular = input("Telefono celular: ").strip()
    telefono_fijo = input("Telefono fijo (opcional): ").strip()

    datos["campers"][documento] = {
        "nombre": nombre,
        "apellidos": apellidos,
        "direccion": direccion,
        "acudiente": acudiente,
        "telefono_celular": telefono_celular,
        "telefono_fijo": telefono_fijo,
        "estado": "Inscrito",
        "riesgo": "Bajo",
        "ruta_asignada": None,
        "trainer_asignado": None,
        "modulos": {},
        "nota_final": 0
    }

    guardar_datos(datos)
    print("Camper registrado correctamente.")


def ver_campers():
    datos = cargar_datos()

    print("\n" + "="*50)
    print("--- LISTA DE CAMPERS ---")
    print("="*50)

    if not datos["campers"]:
        print("No hay campers registrados.")
        return

    for documento, info in datos["campers"].items():
        print(f"\nDocumento de Identidad : {documento}")
        print(f"Nombre                 : {info['nombre']} {info.get('apellidos', '')}")
        print(f"Direccion              : {info['direccion']}")
        print(f"Acudiente              : {info['acudiente']}")
        print(f"Telefono celular       : {info.get('telefono_celular', 'N/A')}")
        print(f"Telefono fijo          : {info.get('telefono_fijo', 'N/A')}")
        print(f"Estado                 : {info['estado']}")
        print(f"Riesgo                 : {info['riesgo']}")
        print(f"Ruta asignada          : {info.get('ruta_asignada', 'Sin asignar')}")
        print(f"Trainer asignado       : {info.get('trainer_asignado', 'Sin asignar')}")
        if info.get("nota_final", 0) > 0:
            print(f"Nota final             : {info['nota_final']:.2f}")
        print("-"*50)


def actualizar_camper():
    datos = cargar_datos()

    print("\n--- ACTUALIZAR CAMPER ---")
    documento = input("Ingrese el Documento de Identidad del camper a actualizar: ").strip()

    if documento not in datos["campers"]:
        print("Documento de Identidad no encontrado.")
        return

    camper = datos["campers"][documento]

    print("\nDeje en blanco si no desea cambiar el dato.")

    nombre = input(f"Nombre ({camper['nombre']}): ").strip()
    apellidos = input(f"Apellidos ({camper.get('apellidos', '')}): ").strip()
    direccion = input(f"Direccion ({camper['direccion']}): ").strip()
    acudiente = input(f"Acudiente ({camper['acudiente']}): ").strip()
    telefono_celular = input(f"Telefono celular ({camper.get('telefono_celular', '')}): ").strip()

    if nombre:
        camper["nombre"] = nombre
    if apellidos:
        camper["apellidos"] = apellidos
    if direccion:
        camper["direccion"] = direccion
    if acudiente:
        camper["acudiente"] = acudiente
    if telefono_celular:
        camper["telefono_celular"] = telefono_celular

    guardar_datos(datos)
    print("Camper actualizado correctamente.")


def eliminar_camper():
    datos = cargar_datos()

    print("\n--- ELIMINAR CAMPER ---")
    documento = input("Ingrese el Documento de Identidad del camper a eliminar: ").strip()

    if documento not in datos["campers"]:
        print("Documento de Identidad no encontrado.")
        return

    confirmacion = input("Esta seguro que desea eliminar este camper? (s/n): ").strip().lower()

    if confirmacion == "s":
        del datos["campers"][documento]
        guardar_datos(datos)
        print("Camper eliminado correctamente.")
    else:
        print("Operacion cancelada.")


def cambiar_estado_camper():
    """Permite cambiar el estado de un camper."""
    datos = cargar_datos()

    print("\n--- CAMBIAR ESTADO DE CAMPER ---")
    documento = input("Ingrese el Documento de Identidad del camper: ").strip()

    if documento not in datos["campers"]:
        print("Documento de Identidad no encontrado.")
        return

    camper = datos["campers"][documento]

    print(f"\nEstado actual: {camper['estado']}")
    print("\nEstados disponibles:")
    print("1. Inscrito")
    print("2. Aprobado")
    print("3. Cursando")
    print("4. Graduado")
    print("5. Expulsado")
    print("6. Retirado")

    opcion = input("\nSeleccione el nuevo estado: ").strip()

    estados = {
        "1": "Inscrito",
        "2": "Aprobado",
        "3": "Cursando",
        "4": "Graduado",
        "5": "Expulsado",
        "6": "Retirado"
    }

    if opcion in estados:
        camper["estado"] = estados[opcion]
        guardar_datos(datos)
        print(f"Estado actualizado a: {estados[opcion]}")
    else:
        print("Opcion invalida.")


def asignar_camper_a_ruta():
    """Asigna un camper aprobado a una ruta de entrenamiento."""
    datos = cargar_datos()

    print("\n--- ASIGNAR CAMPER A RUTA ---")

    campers_aprobados = {
        doc: info for doc, info in datos["campers"].items()
        if info["estado"] == "Aprobado"
    }

    if not campers_aprobados:
        print("No hay campers en estado Aprobado.")
        return

    print("\nCampers disponibles (Estado: Aprobado):")
    for doc, info in campers_aprobados.items():
        print(f"  Documento de Identidad: {doc}  -  {info['nombre']} {info.get('apellidos', '')}")

    documento = input("\nIngrese el Documento de Identidad del camper: ").strip()

    if documento not in campers_aprobados:
        print("Documento de Identidad no encontrado o el camper no esta en estado Aprobado.")
        return

    if not datos["rutas"]:
        print("No hay rutas registradas.")
        return

    print("\nRutas disponibles:")
    for nombre_ruta, info_ruta in datos["rutas"].items():
        disponibles = info_ruta["capacidad"] - len(info_ruta.get("campers_asignados", []))
        print(f"  - {nombre_ruta}  (Disponibles: {disponibles}/{info_ruta['capacidad']})")

    nombre_ruta = input("\nIngrese el nombre de la ruta: ").strip()

    if nombre_ruta not in datos["rutas"]:
        print("Ruta no encontrada.")
        return

    ruta = datos["rutas"][nombre_ruta]

    if "campers_asignados" not in ruta:
        ruta["campers_asignados"] = []

    if len(ruta["campers_asignados"]) >= ruta["capacidad"]:
        print("La ruta ha alcanzado su capacidad maxima.")
        return

    ruta["campers_asignados"].append(documento)
    datos["campers"][documento]["ruta_asignada"] = nombre_ruta
    datos["campers"][documento]["estado"] = "Cursando"

    if ruta.get("trainer_asignado"):
        datos["campers"][documento]["trainer_asignado"] = ruta["trainer_asignado"]

    guardar_datos(datos)
    print(f"Camper asignado correctamente a la ruta '{nombre_ruta}'.")
