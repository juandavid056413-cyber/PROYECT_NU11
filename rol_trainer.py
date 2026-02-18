# rol_trainer.py
# Funciones exclusivas del rol Trainer:
# - Ver su informacion y rutas asignadas
# - Ver los campers de sus rutas
# - Registrar quices y trabajos (el 10% de la nota)
# - Ver el rendimiento de sus campers
from utils import cargar_datos, guardar_datos

def menu_rol_trainer():
    while True:
        print("\n" + "-"*50)
        print("--- MENU TRAINER ---")
        print("-"*50)
        print("1. Ver mi informacion y rutas asignadas")
        print("2. Ver campers de mis rutas")
        print("3. Registrar nota de quices y trabajos")
        print("4. Ver rendimiento de mis campers")
        print("5. Volver al menu principal")
        print("-"*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ver_mi_informacion_trainer()
        elif opcion == "2":
            ver_campers_de_mis_rutas()
        elif opcion == "3":
            registrar_nota_quices()
        elif opcion == "4":
            ver_rendimiento_campers()
        elif opcion == "5":
            break
        else:
            print("Opcion invalida.")


def ver_mi_informacion_trainer():
    """El trainer puede ver su informacion ingresando su ID de trainer."""
    datos = cargar_datos()

    print("\n--- MI INFORMACION ---")
    id_trainer = input("Ingrese su ID de Trainer: ").strip()

    if id_trainer not in datos["trainers"]:
        print("Trainer no encontrado.")
        return

    trainer = datos["trainers"][id_trainer]

    print("\n" + "="*50)
    print("INFORMACION DEL TRAINER")
    print("="*50)
    print(f"ID              : {id_trainer}")
    print(f"Nombre          : {trainer['nombre']}")
    print(f"Horario         : {trainer['horario']['inicio']}:00 - {trainer['horario']['fin']}:00")
    print(f"Especialidades  : {', '.join(trainer['especialidades'])}")
    print(f"Disponible      : {'Si' if trainer.get('disponible', True) else 'No'}")

    rutas = trainer.get("rutas_asignadas", [])
    if rutas:
        print(f"\nRutas asignadas ({len(rutas)}):")
        for ruta in rutas:
            info_ruta = datos["rutas"].get(ruta, {})
            num_campers = len(info_ruta.get("campers_asignados", []))
            capacidad = info_ruta.get("capacidad", 33)
            print(f"  - {ruta}  ({num_campers}/{capacidad} campers)")
    else:
        print("\nNo tiene rutas asignadas.")


def ver_campers_de_mis_rutas():
    """El trainer puede ver los campers que pertenecen a sus rutas."""
    datos = cargar_datos()

    print("\n--- CAMPERS DE MIS RUTAS ---")
    id_trainer = input("Ingrese su ID de Trainer: ").strip()

    if id_trainer not in datos["trainers"]:
        print("Trainer no encontrado.")
        return

    trainer = datos["trainers"][id_trainer]
    rutas_asignadas = trainer.get("rutas_asignadas", [])

    if not rutas_asignadas:
        print("No tiene rutas asignadas.")
        return

    for nombre_ruta in rutas_asignadas:
        if nombre_ruta not in datos["rutas"]:
            continue

        ruta = datos["rutas"][nombre_ruta]
        campers_ruta = ruta.get("campers_asignados", [])

        print(f"\n" + "="*50)
        print(f"RUTA: {nombre_ruta}")
        print(f"Campers: {len(campers_ruta)}/{ruta['capacidad']}")
        print("="*50)

        if not campers_ruta:
            print("No hay campers asignados a esta ruta.")
            continue

        for doc in campers_ruta:
            if doc not in datos["campers"]:
                continue
            camper = datos["campers"][doc]
            print(f"\n  Documento de Identidad : {doc}")
            print(f"  Nombre                 : {camper['nombre']} {camper.get('apellidos', '')}")
            print(f"  Estado                 : {camper['estado']}")
            print(f"  Riesgo                 : {camper.get('riesgo', 'Bajo')}")
            nota = camper.get("nota_final", 0)
            if nota > 0:
                print(f"  Nota final             : {nota:.2f}")


def registrar_nota_quices():
    """
    El trainer registra la nota de quices y trabajos (10%) de un camper en un modulo.
    El trainer solo puede registrar esta parte; las notas teorica y practica
    las registra el coordinador.
    """
    datos = cargar_datos()

    print("\n--- REGISTRAR NOTA DE QUICES Y TRABAJOS ---")
    id_trainer = input("Ingrese su ID de Trainer: ").strip()

    if id_trainer not in datos["trainers"]:
        print("Trainer no encontrado.")
        return

    trainer = datos["trainers"][id_trainer]
    rutas_asignadas = trainer.get("rutas_asignadas", [])

    if not rutas_asignadas:
        print("No tiene rutas asignadas.")
        return

    # Mostrar campers disponibles de sus rutas
    print("\nCampers de sus rutas (estado: Cursando):")
    print("-"*50)
    campers_disponibles = {}

    for nombre_ruta in rutas_asignadas:
        if nombre_ruta not in datos["rutas"]:
            continue
        ruta = datos["rutas"][nombre_ruta]
        for doc in ruta.get("campers_asignados", []):
            if doc in datos["campers"] and datos["campers"][doc]["estado"] == "Cursando":
                campers_disponibles[doc] = datos["campers"][doc]
                camper = datos["campers"][doc]
                print(f"  Documento de Identidad: {doc}  -  {camper['nombre']} {camper.get('apellidos', '')}  -  Ruta: {nombre_ruta}")

    if not campers_disponibles:
        print("No hay campers en estado Cursando en sus rutas.")
        return

    documento = input("\nIngrese el Documento de Identidad del camper: ").strip()

    if documento not in campers_disponibles:
        print("Documento de Identidad no encontrado o el camper no pertenece a sus rutas.")
        return

    camper = datos["campers"][documento]
    ruta_asignada = camper.get("ruta_asignada")

    if not ruta_asignada or ruta_asignada not in datos["rutas"]:
        print("El camper no tiene una ruta valida asignada.")
        return

    ruta = datos["rutas"][ruta_asignada]
    modulos = ruta.get("modulos", {})

    if not modulos:
        print("Esta ruta no tiene modulos registrados.")
        return

    print(f"\nModulos de la ruta '{ruta_asignada}':")
    for id_mod, info_mod in modulos.items():
        print(f"  {id_mod}: {info_mod['nombre']}")

    id_modulo = input("\nIngrese el ID del modulo (ej: modulo_1): ").strip()

    if id_modulo not in modulos:
        print("Modulo no encontrado.")
        return

    modulo_nombre = modulos[id_modulo]["nombre"]

    print(f"\nRegistrando nota de quices/trabajos para el modulo: {modulo_nombre}")
    print("Este valor representa el 10% de la nota final del modulo.")

    try:
        nota_quices = float(input("Nota de quices y trabajos (0-100): "))
    except ValueError:
        print("Debe ingresar un numero valido.")
        return

    if not (0 <= nota_quices <= 100):
        print("La nota debe estar entre 0 y 100.")
        return

    # Guardar la nota de quices en el camper para ese modulo
    if "modulos" not in camper:
        camper["modulos"] = {}

    if id_modulo not in camper["modulos"]:
        camper["modulos"][id_modulo] = {
            "nombre": modulo_nombre,
            "nota_teorica": 0,
            "nota_practica": 0,
            "nota_quices": 0,
            "nota_final": 0,
            "aprobado": False
        }

    camper["modulos"][id_modulo]["nota_quices"] = nota_quices

    # Recalcular nota final del modulo si ya existen las otras notas
    mod = camper["modulos"][id_modulo]
    nota_teorica = mod.get("nota_teorica", 0)
    nota_practica = mod.get("nota_practica", 0)

    if nota_teorica > 0 or nota_practica > 0:
        nota_final_modulo = (nota_teorica * 0.3) + (nota_practica * 0.6) + (nota_quices * 0.1)
        mod["nota_final"] = nota_final_modulo
        mod["aprobado"] = nota_final_modulo >= 60

        # Recalcular nota final general del camper
        notas = [m["nota_final"] for m in camper["modulos"].values() if m["nota_final"] > 0]
        if notas:
            camper["nota_final"] = sum(notas) / len(notas)

        if nota_final_modulo < 60:
            camper["riesgo"] = "Alto"
        else:
            camper["riesgo"] = "Bajo"

        print(f"\nNota final del modulo recalculada: {nota_final_modulo:.2f}")
        print(f"Estado del modulo: {'APROBADO' if mod['aprobado'] else 'REPROBADO'}")
    else:
        print("\nNota de quices guardada. La nota final se calculara cuando el coordinador registre las notas teorica y practica.")

    guardar_datos(datos)
    print("Nota de quices y trabajos registrada correctamente.")


def ver_rendimiento_campers():
    """El trainer puede ver el rendimiento de los campers de sus rutas."""
    datos = cargar_datos()

    print("\n--- RENDIMIENTO DE MIS CAMPERS ---")
    id_trainer = input("Ingrese su ID de Trainer: ").strip()

    if id_trainer not in datos["trainers"]:
        print("Trainer no encontrado.")
        return

    trainer = datos["trainers"][id_trainer]
    rutas_asignadas = trainer.get("rutas_asignadas", [])

    if not rutas_asignadas:
        print("No tiene rutas asignadas.")
        return

    for nombre_ruta in rutas_asignadas:
        if nombre_ruta not in datos["rutas"]:
            continue

        ruta = datos["rutas"][nombre_ruta]
        campers_ruta = ruta.get("campers_asignados", [])

        print(f"\n" + "="*50)
        print(f"RUTA: {nombre_ruta}")
        print("="*50)

        if not campers_ruta:
            print("No hay campers asignados.")
            continue

        bajo_rendimiento = []
        buen_rendimiento = []

        for doc in campers_ruta:
            if doc not in datos["campers"]:
                continue
            camper = datos["campers"][doc]
            nota = camper.get("nota_final", 0)
            nombre_completo = f"{camper['nombre']} {camper.get('apellidos', '')}"

            print(f"\n  Documento de Identidad : {doc}")
            print(f"  Nombre                 : {nombre_completo}")
            print(f"  Nota final             : {nota:.2f}")
            print(f"  Riesgo                 : {camper.get('riesgo', 'Bajo')}")

            if nota < 60 and nota > 0:
                bajo_rendimiento.append(nombre_completo)
            elif nota >= 60:
                buen_rendimiento.append(nombre_completo)

        print(f"\n  Resumen:")
        print(f"  - Buen rendimiento   : {len(buen_rendimiento)}")
        print(f"  - Bajo rendimiento   : {len(bajo_rendimiento)}")

        if bajo_rendimiento:
            print(f"\n  ATENCION - Campers en bajo rendimiento:")
            for nombre in bajo_rendimiento:
                print(f"    - {nombre}")
