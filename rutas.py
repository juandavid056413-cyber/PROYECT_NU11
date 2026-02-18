# rutas.py
# Funciones de gestion de rutas (usadas por el Coordinador)
from utils import cargar_datos, guardar_datos

def registrar_ruta():
    datos = cargar_datos()

    print("\n--- REGISTRAR RUTA ---")

    print("\nRutas disponibles:")
    print("1. NodeJS")
    print("2. Java")
    print("3. NetCore")

    opcion = input("\nSeleccione una ruta (1-3): ").strip()

    rutas_map = {
        "1": "NodeJS",
        "2": "Java",
        "3": "NetCore"
    }

    if opcion not in rutas_map:
        print("Opcion invalida.")
        return

    nombre_ruta = rutas_map[opcion]

    if nombre_ruta in datos["rutas"]:
        print("La ruta ya existe.")
        return

    modulos_predefinidos = {
        "NodeJS": [
            "Fundamentos de programacion",
            "Introduccion a la algoritmia",
            "PSeInt y Python",
            "Programacion Web (HTML, CSS, Bootstrap)",
            "Bases de datos (MySQL, MongoDB, PostgreSQL)",
            "Backend (NodeJS, Express)"
        ],
        "Java": [
            "Fundamentos de programacion",
            "Introduccion a la algoritmia",
            "PSeInt y Python",
            "Programacion formal (Java, JavaScript, C#)",
            "Bases de datos (MySQL, MongoDB, PostgreSQL)",
            "Backend (Spring Boot)"
        ],
        "NetCore": [
            "Fundamentos de programacion",
            "Introduccion a la algoritmia",
            "PSeInt y Python",
            "Programacion formal (Java, JavaScript, C#)",
            "Bases de datos (MySQL, MongoDB, PostgreSQL)",
            "Backend (NetCore)"
        ]
    }

    datos["rutas"][nombre_ruta] = {
        "capacidad": 33,
        "campers_asignados": [],
        "trainer_asignado": None,
        "especialidad": nombre_ruta,
        "modulos": {},
        "areas_entrenamiento": []
    }

    for i, nombre_modulo in enumerate(modulos_predefinidos[nombre_ruta], 1):
        datos["rutas"][nombre_ruta]["modulos"][f"modulo_{i}"] = {
            "nombre": nombre_modulo,
            "fecha_inicio": None,
            "fecha_fin": None,
            "salon": None,
            "completado": False
        }

    guardar_datos(datos)
    print(f"Ruta '{nombre_ruta}' registrada correctamente con {len(modulos_predefinidos[nombre_ruta])} modulos.")


def ver_rutas():
    datos = cargar_datos()

    print("\n" + "="*50)
    print("--- LISTA DE RUTAS ---")
    print("="*50)

    if not datos["rutas"]:
        print("No hay rutas registradas.")
        return

    for nombre, info in datos["rutas"].items():
        disponibles = info["capacidad"] - len(info.get("campers_asignados", []))
        print(f"\nRuta                  : {nombre}")
        print(f"Especialidad          : {info.get('especialidad', nombre)}")
        print(f"Capacidad             : {info['capacidad']}")
        print(f"Lugares disponibles   : {disponibles}")
        print(f"Campers asignados     : {len(info.get('campers_asignados', []))}")
        print(f"Trainer               : {info.get('trainer_asignado', 'Sin asignar')}")
        print(f"Modulos               : {len(info.get('modulos', {}))}")
        print(f"Areas de entrenamiento: {len(info.get('areas_entrenamiento', []))}")
        print("-"*50)


def agregar_modulo_a_ruta():
    datos = cargar_datos()

    print("\n--- AGREGAR MODULO A RUTA ---")

    if not datos["rutas"]:
        print("No hay rutas registradas.")
        return

    print("\nRutas disponibles:")
    for nombre_ruta in datos["rutas"].keys():
        print(f"  - {nombre_ruta}")

    nombre_ruta = input("\nIngrese el nombre de la ruta: ").strip()

    if nombre_ruta not in datos["rutas"]:
        print("Ruta no encontrada.")
        return

    ruta = datos["rutas"][nombre_ruta]

    nombre_modulo = input("Nombre del modulo: ").strip()

    num_modulos = len(ruta.get("modulos", {})) + 1
    id_modulo = f"modulo_{num_modulos}"

    if "modulos" not in ruta:
        ruta["modulos"] = {}

    ruta["modulos"][id_modulo] = {
        "nombre": nombre_modulo,
        "fecha_inicio": None,
        "fecha_fin": None,
        "salon": None,
        "completado": False
    }

    guardar_datos(datos)
    print(f"Modulo '{nombre_modulo}' agregado correctamente.")


def ver_modulos_ruta():
    datos = cargar_datos()

    print("\n--- VER MODULOS DE RUTA ---")

    if not datos["rutas"]:
        print("No hay rutas registradas.")
        return

    print("\nRutas disponibles:")
    for nombre_ruta in datos["rutas"].keys():
        print(f"  - {nombre_ruta}")

    nombre_ruta = input("\nIngrese el nombre de la ruta: ").strip()

    if nombre_ruta not in datos["rutas"]:
        print("Ruta no encontrada.")
        return

    ruta = datos["rutas"][nombre_ruta]
    modulos = ruta.get("modulos", {})

    if not modulos:
        print("Esta ruta no tiene modulos registrados.")
        return

    print(f"\nModulos de la ruta '{nombre_ruta}':")
    print("="*50)

    for id_modulo, info_modulo in modulos.items():
        estado = "Completado" if info_modulo.get("completado", False) else "En progreso"
        print(f"\nID       : {id_modulo}")
        print(f"Nombre   : {info_modulo['nombre']}")
        print(f"Estado   : {estado}")
        if info_modulo.get("fecha_inicio"):
            print(f"Inicio   : {info_modulo['fecha_inicio']}")
        if info_modulo.get("fecha_fin"):
            print(f"Fin      : {info_modulo['fecha_fin']}")
        if info_modulo.get("salon"):
            print(f"Salon    : {info_modulo['salon']}")


def crear_area_entrenamiento():
    """
    Crea un area de entrenamiento con horarios especificos.
    Las areas tienen capacidad de 33 campers y clases cada 4 horas.
    """
    datos = cargar_datos()

    print("\n--- CREAR AREA DE ENTRENAMIENTO ---")

    if not datos["rutas"]:
        print("No hay rutas registradas.")
        return

    print("\nRutas disponibles:")
    for nombre_ruta in datos["rutas"].keys():
        print(f"  - {nombre_ruta}")

    nombre_ruta = input("\nIngrese el nombre de la ruta: ").strip()

    if nombre_ruta not in datos["rutas"]:
        print("Ruta no encontrada.")
        return

    ruta = datos["rutas"][nombre_ruta]

    nombre_area = input("Nombre del area de entrenamiento: ").strip()

    print("\nHorarios disponibles (clases cada 4 horas):")
    print("1. 6AM  - 10AM")
    print("2. 10AM - 2PM")
    print("3. 2PM  - 6PM")

    opcion_horario = input("Seleccione un horario (1-3): ").strip()

    horarios_map = {
        "1": {"inicio": 6,  "fin": 10, "texto": "6AM - 10AM"},
        "2": {"inicio": 10, "fin": 14, "texto": "10AM - 2PM"},
        "3": {"inicio": 14, "fin": 18, "texto": "2PM - 6PM"}
    }

    if opcion_horario not in horarios_map:
        print("Opcion invalida.")
        return

    horario = horarios_map[opcion_horario]

    if "areas_entrenamiento" not in ruta:
        ruta["areas_entrenamiento"] = []

    for area in ruta["areas_entrenamiento"]:
        if area["horario"]["inicio"] == horario["inicio"]:
            print(f"Ya existe un area en este horario: {area['nombre']}")
            return

    area = {
        "nombre": nombre_area,
        "capacidad": 33,
        "horario": horario,
        "campers": [],
        "trainer": ruta.get("trainer_asignado")
    }

    ruta["areas_entrenamiento"].append(area)

    guardar_datos(datos)
    print(f"Area '{nombre_area}' creada correctamente.")
    print(f"  Horario  : {horario['texto']}")
    print(f"  Capacidad: 33 campers")


def ver_areas_entrenamiento():
    datos = cargar_datos()

    print("\n--- AREAS DE ENTRENAMIENTO ---")

    if not datos["rutas"]:
        print("No hay rutas registradas.")
        return

    hay_areas = False

    for nombre_ruta, info_ruta in datos["rutas"].items():
        areas = info_ruta.get("areas_entrenamiento", [])

        if areas:
            hay_areas = True
            print(f"\nRuta: {nombre_ruta}")
            print("="*50)

            for area in areas:
                print(f"\nArea     : {area['nombre']}")
                print(f"Horario  : {area['horario']['texto']}")
                print(f"Capacidad: {area['capacidad']}")
                print(f"Campers  : {len(area.get('campers', []))}/{area['capacidad']}")
                print(f"Trainer  : {area.get('trainer', 'Sin asignar')}")

    if not hay_areas:
        print("No hay areas de entrenamiento creadas.")
