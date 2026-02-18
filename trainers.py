# trainers.py
# Funciones de gestion de trainers (usadas por el Coordinador)
from utils import cargar_datos, guardar_datos

def registrar_trainer():
    datos = cargar_datos()

    print("\n--- REGISTRO DE TRAINER ---")

    id_trainer = input("ID del trainer: ").strip()

    if id_trainer in datos["trainers"]:
        print("Ese ID ya existe.")
        return

    nombre = input("Nombre completo: ").strip()

    print("\nHorario (formato 24 horas)")
    hora_inicio = input("Hora de inicio (ej: 6 para 6AM): ").strip()
    hora_fin = input("Hora de fin (ej: 14 para 2PM): ").strip()

    try:
        hora_inicio = int(hora_inicio)
        hora_fin = int(hora_fin)
        if not (0 <= hora_inicio < 24 and 0 <= hora_fin < 24 and hora_inicio < hora_fin):
            print("Horario invalido.")
            return
    except ValueError:
        print("Debe ingresar numeros validos.")
        return

    print("\nEspecialidades disponibles:")
    print("1. NodeJS")
    print("2. Java")
    print("3. NetCore")

    especialidades = []
    especialidades_input = input("\nIngrese los numeros de las especialidades (separados por comas, ej: 1,2): ").strip()

    especialidades_map = {
        "1": "NodeJS",
        "2": "Java",
        "3": "NetCore"
    }

    for num in especialidades_input.split(","):
        num = num.strip()
        if num in especialidades_map:
            especialidades.append(especialidades_map[num])

    if not especialidades:
        print("Debe seleccionar al menos una especialidad.")
        return

    datos["trainers"][id_trainer] = {
        "nombre": nombre,
        "horario": {
            "inicio": hora_inicio,
            "fin": hora_fin
        },
        "especialidades": especialidades,
        "rutas_asignadas": [],
        "disponible": True
    }

    guardar_datos(datos)
    print("Trainer registrado correctamente.")


def ver_trainers():
    datos = cargar_datos()

    print("\n" + "="*50)
    print("--- LISTA DE TRAINERS ---")
    print("="*50)

    if not datos["trainers"]:
        print("No hay trainers registrados.")
        return

    for id_trainer, info in datos["trainers"].items():
        print(f"\nID              : {id_trainer}")
        print(f"Nombre          : {info['nombre']}")
        print(f"Horario         : {info['horario']['inicio']}:00 - {info['horario']['fin']}:00")
        print(f"Especialidades  : {', '.join(info['especialidades'])}")
        print(f"Rutas asignadas : {len(info.get('rutas_asignadas', []))}")
        if info.get("rutas_asignadas"):
            print(f"  -> {', '.join(info['rutas_asignadas'])}")
        print(f"Disponible      : {'Si' if info.get('disponible', True) else 'No'}")
        print("-"*50)


def actualizar_trainer():
    datos = cargar_datos()

    print("\n--- ACTUALIZAR TRAINER ---")
    id_trainer = input("Ingrese el ID del trainer a actualizar: ").strip()

    if id_trainer not in datos["trainers"]:
        print("Trainer no encontrado.")
        return

    trainer = datos["trainers"][id_trainer]

    print("\nDeje en blanco si no desea cambiar el dato.")

    nombre = input(f"Nombre ({trainer['nombre']}): ").strip()

    if nombre:
        trainer["nombre"] = nombre

    actualizar_horario = input("\nDesea actualizar el horario? (s/n): ").strip().lower()
    if actualizar_horario == "s":
        try:
            hora_inicio = input(f"Hora inicio ({trainer['horario']['inicio']}): ").strip()
            hora_fin = input(f"Hora fin ({trainer['horario']['fin']}): ").strip()

            if hora_inicio:
                trainer["horario"]["inicio"] = int(hora_inicio)
            if hora_fin:
                trainer["horario"]["fin"] = int(hora_fin)
        except ValueError:
            print("Horario no actualizado por error en el formato.")

    guardar_datos(datos)
    print("Trainer actualizado correctamente.")


def eliminar_trainer():
    datos = cargar_datos()

    print("\n--- ELIMINAR TRAINER ---")
    id_trainer = input("Ingrese el ID del trainer a eliminar: ").strip()

    if id_trainer not in datos["trainers"]:
        print("Trainer no encontrado.")
        return

    trainer = datos["trainers"][id_trainer]
    if trainer.get("rutas_asignadas"):
        print(f"Este trainer tiene {len(trainer['rutas_asignadas'])} ruta(s) asignada(s).")
        print("Primero debe reasignar las rutas a otro trainer.")
        return

    confirmacion = input("Esta seguro que desea eliminar este trainer? (s/n): ").strip().lower()

    if confirmacion == "s":
        del datos["trainers"][id_trainer]
        guardar_datos(datos)
        print("Trainer eliminado correctamente.")
    else:
        print("Operacion cancelada.")


def asignar_trainer_a_ruta():
    """Asigna un trainer a una ruta segun sus especialidades y disponibilidad."""
    datos = cargar_datos()

    print("\n--- ASIGNAR TRAINER A RUTA ---")

    if not datos["rutas"]:
        print("No hay rutas registradas.")
        return

    print("\nRutas disponibles:")
    for nombre_ruta, info_ruta in datos["rutas"].items():
        trainer_actual = info_ruta.get("trainer_asignado", "Sin asignar")
        print(f"  - {nombre_ruta}  (Trainer actual: {trainer_actual})")

    nombre_ruta = input("\nIngrese el nombre de la ruta: ").strip()

    if nombre_ruta not in datos["rutas"]:
        print("Ruta no encontrada.")
        return

    ruta = datos["rutas"][nombre_ruta]
    especialidad_requerida = ruta.get("especialidad", nombre_ruta)

    print(f"\nTrainers con especialidad en '{especialidad_requerida}':")
    trainers_compatibles = {}

    for id_t, info_t in datos["trainers"].items():
        if especialidad_requerida in info_t["especialidades"]:
            trainers_compatibles[id_t] = info_t
            disponibilidad = "Disponible" if info_t.get("disponible", True) else "Ocupado"
            print(f"  - {id_t}  {info_t['nombre']}  ({disponibilidad})")
            print(f"    Horario: {info_t['horario']['inicio']}:00 - {info_t['horario']['fin']}:00")

    if not trainers_compatibles:
        print(f"No hay trainers con especialidad en '{especialidad_requerida}'.")
        return

    id_trainer = input("\nIngrese el ID del trainer: ").strip()

    if id_trainer not in trainers_compatibles:
        print("Trainer no encontrado o no tiene la especialidad requerida.")
        return

    trainer = datos["trainers"][id_trainer]

    # Remover asignacion anterior si existe
    if ruta.get("trainer_asignado") and ruta["trainer_asignado"] in datos["trainers"]:
        old_trainer = datos["trainers"][ruta["trainer_asignado"]]
        if nombre_ruta in old_trainer.get("rutas_asignadas", []):
            old_trainer["rutas_asignadas"].remove(nombre_ruta)

    ruta["trainer_asignado"] = id_trainer

    if "rutas_asignadas" not in trainer:
        trainer["rutas_asignadas"] = []

    if nombre_ruta not in trainer["rutas_asignadas"]:
        trainer["rutas_asignadas"].append(nombre_ruta)

    for doc in ruta.get("campers_asignados", []):
        if doc in datos["campers"]:
            datos["campers"][doc]["trainer_asignado"] = id_trainer

    guardar_datos(datos)
    print(f"Trainer '{trainer['nombre']}' asignado correctamente a la ruta '{nombre_ruta}'.")
