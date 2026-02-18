# Funciones exclusivas del rol Coordinador:
# - Registrar y actualizar notas (teorica y practica) de campers
# - Aprobar campers (Inscrito -> Aprobado)
# - Ver campers en riesgo
# - Crear matriculas de modulo (con salon)
# - Evaluar rendimiento por ruta
# - Gestion completa de campers (registrar, ver, actualizar, eliminar)
# - Gestion completa de trainers
# - Gestion completa de rutas
# - Acceso a todos los reportes
# - Matricular campers pre-registrados
from utils import cargar_datos, guardar_datos
from campers import (registrar_camper, ver_campers, actualizar_camper,
                     eliminar_camper, cambiar_estado_camper, asignar_camper_a_ruta)
from trainers import (registrar_trainer, ver_trainers, actualizar_trainer,
                      eliminar_trainer, asignar_trainer_a_ruta)
from rutas import (registrar_ruta, ver_rutas, agregar_modulo_a_ruta,
                   ver_modulos_ruta, crear_area_entrenamiento, ver_areas_entrenamiento)
from reportes import menu_reportes
import json
import os

def menu_coordinador():
    while True:
        print("\n" + "="*50)
        print("--- COORDINACION ACADEMICA ---")
        print("="*50)
        print("1. Notas y evaluaciones")
        print("2. Gestion de campers")
        print("3. Gestion de trainers")
        print("4. Gestion de rutas")
        print("5. Reportes")
        print("6. Volver al menu principal")
        print("="*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            menu_notas()
        elif opcion == "2":
            menu_gestion_campers()
        elif opcion == "3":
            menu_gestion_trainers()
        elif opcion == "4":
            menu_gestion_rutas()
        elif opcion == "5":
            menu_reportes()
        elif opcion == "6":
            break
        else:
            print("Opcion invalida.")


# -------------------------------------------------
# SUB-MENU: NOTAS Y EVALUACIONES
# -------------------------------------------------

def menu_notas():
    while True:
        print("\n" + "-"*50)
        print("--- NOTAS Y EVALUACIONES ---")
        print("-"*50)
        print("1. Registrar/Actualizar notas de camper")
        print("2. Ver notas de camper")
        print("3. Aprobar campers (Inscrito -> Aprobado)")
        print("4. Ver campers en riesgo")
        print("5. Crear matricula de modulo")
        print("6. Evaluar rendimiento de ruta")
        print("7. Volver")
        print("-"*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_notas()
        elif opcion == "2":
            ver_notas_camper()
        elif opcion == "3":
            aprobar_campers()
        elif opcion == "4":
            ver_campers_en_riesgo()
        elif opcion == "5":
            crear_matricula_modulo()
        elif opcion == "6":
            evaluar_rendimiento_ruta()
        elif opcion == "7":
            break
        else:
            print("Opcion invalida.")


# -------------------------------------------------
# SUB-MENU: GESTION DE CAMPERS
# -------------------------------------------------

def menu_gestion_campers():
    while True:
        print("\n" + "-"*50)
        print("--- GESTION DE CAMPERS ---")
        print("-"*50)
        print("1. Registrar camper")
        print("2. Ver campers")
        print("3. Actualizar camper")
        print("4. Eliminar camper")
        print("5. Cambiar estado de camper")
        print("6. Asignar camper a ruta")
        print("7. Matricular camper pre-registrado")
        print("8. Volver")
        print("-"*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_camper()
        elif opcion == "2":
            ver_campers()
        elif opcion == "3":
            actualizar_camper()
        elif opcion == "4":
            eliminar_camper()
        elif opcion == "5":
            cambiar_estado_camper()
        elif opcion == "6":
            asignar_camper_a_ruta()
        elif opcion == "7":
            matricular_camper_pre_registrado()
        elif opcion == "8":
            break
        else:
            print("Opcion invalida.")


# -------------------------------------------------
# SUB-MENU: GESTION DE TRAINERS
# -------------------------------------------------

def menu_gestion_trainers():
    while True:
        print("\n" + "-"*50)
        print("--- GESTION DE TRAINERS ---")
        print("-"*50)
        print("1. Registrar trainer")
        print("2. Ver trainers")
        print("3. Actualizar trainer")
        print("4. Eliminar trainer")
        print("5. Asignar trainer a ruta")
        print("6. Volver")
        print("-"*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_trainer()
        elif opcion == "2":
            ver_trainers()
        elif opcion == "3":
            actualizar_trainer()
        elif opcion == "4":
            eliminar_trainer()
        elif opcion == "5":
            asignar_trainer_a_ruta()
        elif opcion == "6":
            break
        else:
            print("Opcion invalida.")


# -------------------------------------------------
# SUB-MENU: GESTION DE RUTAS
# -------------------------------------------------

def menu_gestion_rutas():
    while True:
        print("\n" + "-"*50)
        print("--- GESTION DE RUTAS DE ENTRENAMIENTO ---")
        print("-"*50)
        print("1. Registrar ruta")
        print("2. Ver rutas")
        print("3. Agregar modulo a ruta")
        print("4. Ver modulos de una ruta")
        print("5. Crear area de entrenamiento")
        print("6. Ver areas de entrenamiento")
        print("7. Volver")
        print("-"*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_ruta()
        elif opcion == "2":
            ver_rutas()
        elif opcion == "3":
            agregar_modulo_a_ruta()
        elif opcion == "4":
            ver_modulos_ruta()
        elif opcion == "5":
            crear_area_entrenamiento()
        elif opcion == "6":
            ver_areas_entrenamiento()
        elif opcion == "7":
            break
        else:
            print("Opcion invalida.")


# -------------------------------------------------
# FUNCIONES EXCLUSIVAS DEL COORDINADOR
# -------------------------------------------------

def registrar_notas():
    """
    Registra las notas teorica y practica de un camper en un modulo.
    Sistema de evaluacion: 30% teorica, 60% practica, 10% quices (los quices los registra el Trainer).
    """
    datos = cargar_datos()

    print("\n--- REGISTRAR / ACTUALIZAR NOTAS ---")

    campers_cursando = {
        doc: info for doc, info in datos["campers"].items()
        if info.get("estado") in ["Cursando", "Aprobado"]
    }

    if not campers_cursando:
        print("No hay campers en estado Cursando o Aprobado.")
        return

    print("\nCampers disponibles:")
    for doc, info in campers_cursando.items():
        ruta = info.get("ruta_asignada", "Sin ruta")
        print(f"  Documento de Identidad: {doc}  -  {info['nombre']} {info.get('apellidos', '')}  -  Ruta: {ruta}")

    documento = input("\nIngrese el Documento de Identidad del camper: ").strip()

    if documento not in campers_cursando:
        print("Documento de Identidad no encontrado o el camper no esta cursando.")
        return

    camper = datos["campers"][documento]
    ruta_asignada = camper.get("ruta_asignada")

    if not ruta_asignada or ruta_asignada not in datos["rutas"]:
        print("El camper no tiene una ruta asignada valida.")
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

    modulo = modulos[id_modulo]

    print(f"\nRegistrando notas para el modulo: {modulo['nombre']}")
    print("Nota: El 10% de quices lo registra el Trainer. Aqui se registra teorica (30%) y practica (60%).")

    try:
        nota_teorica = float(input("Nota teorica (0-100): "))
        nota_practica = float(input("Nota practica (0-100): "))
    except ValueError:
        print("Debe ingresar numeros validos.")
        return

    if not (0 <= nota_teorica <= 100 and 0 <= nota_practica <= 100):
        print("Las notas deben estar entre 0 y 100.")
        return

    if "modulos" not in camper:
        camper["modulos"] = {}

    # Conservar la nota de quices si ya fue registrada por el trainer
    nota_quices = 0
    if id_modulo in camper.get("modulos", {}):
        nota_quices = camper["modulos"][id_modulo].get("nota_quices", 0)

    nota_final_modulo = (nota_teorica * 0.3) + (nota_practica * 0.6) + (nota_quices * 0.1)

    camper["modulos"][id_modulo] = {
        "nombre": modulo["nombre"],
        "nota_teorica": nota_teorica,
        "nota_practica": nota_practica,
        "nota_quices": nota_quices,
        "nota_final": nota_final_modulo,
        "aprobado": nota_final_modulo >= 60
    }

    notas_modulos = [mod["nota_final"] for mod in camper["modulos"].values()]
    camper["nota_final"] = sum(notas_modulos) / len(notas_modulos)

    if nota_final_modulo < 60:
        camper["riesgo"] = "Alto"
        print("\nALERTA: El camper ha quedado en RIESGO ALTO por nota menor a 60.")
    else:
        camper["riesgo"] = "Bajo"

    guardar_datos(datos)

    print(f"\nNotas registradas correctamente.")
    print(f"Nota final del modulo : {nota_final_modulo:.2f}")
    print(f"Nota final general    : {camper['nota_final']:.2f}")
    print(f"Estado                : {'APROBADO' if nota_final_modulo >= 60 else 'REPROBADO'}")


def ver_notas_camper():
    """Muestra todas las notas de un camper."""
    datos = cargar_datos()

    print("\n--- VER NOTAS DE CAMPER ---")
    documento = input("Ingrese el Documento de Identidad del camper: ").strip()

    if documento not in datos["campers"]:
        print("Documento de Identidad no encontrado.")
        return

    camper = datos["campers"][documento]

    print(f"\nCamper         : {camper['nombre']} {camper.get('apellidos', '')}")
    print(f"Ruta           : {camper.get('ruta_asignada', 'Sin asignar')}")
    print(f"Nota general   : {camper.get('nota_final', 0):.2f}")
    print(f"Riesgo         : {camper.get('riesgo', 'Bajo')}")

    modulos = camper.get("modulos", {})

    if not modulos:
        print("\nEste camper no tiene notas registradas.")
        return

    print("\nNOTAS POR MODULO:")
    print("="*60)

    for id_mod, info_mod in modulos.items():
        print(f"\nModulo   : {info_mod['nombre']}")
        print(f"  Teorica  (30%) : {info_mod['nota_teorica']:.2f}")
        print(f"  Practica (60%) : {info_mod['nota_practica']:.2f}")
        print(f"  Quices   (10%) : {info_mod['nota_quices']:.2f}")
        print(f"  Nota final     : {info_mod['nota_final']:.2f}")
        print(f"  Estado         : {'APROBADO' if info_mod['aprobado'] else 'REPROBADO'}")


def aprobar_campers():
    """
    Cambia el estado de campers de 'Inscrito' a 'Aprobado'
    despues de que hayan pasado la prueba inicial.
    """
    datos = cargar_datos()

    print("\n--- APROBAR CAMPERS ---")

    campers_inscritos = {
        doc: info for doc, info in datos["campers"].items()
        if info["estado"] == "Inscrito"
    }

    if not campers_inscritos:
        print("No hay campers en estado Inscrito.")
        return

    print("\nCampers inscritos:")
    for doc, info in campers_inscritos.items():
        print(f"  Documento de Identidad: {doc}  -  {info['nombre']} {info.get('apellidos', '')}")

    documento = input("\nIngrese el Documento de Identidad (o 'todos' para aprobar a todos): ").strip()

    if documento.lower() == "todos":
        confirmacion = input(f"Desea aprobar a {len(campers_inscritos)} campers? (s/n): ").strip().lower()
        if confirmacion == "s":
            for doc in campers_inscritos.keys():
                datos["campers"][doc]["estado"] = "Aprobado"
            guardar_datos(datos)
            print(f"{len(campers_inscritos)} campers aprobados correctamente.")
        else:
            print("Operacion cancelada.")
        return

    if documento not in campers_inscritos:
        print("Documento de Identidad no encontrado o el camper no esta en estado Inscrito.")
        return

    datos["campers"][documento]["estado"] = "Aprobado"
    guardar_datos(datos)
    print("Camper aprobado correctamente.")


def ver_campers_en_riesgo():
    """Muestra todos los campers con riesgo alto."""
    datos = cargar_datos()

    print("\n--- CAMPERS EN RIESGO ALTO ---")

    campers_riesgo = {
        doc: info for doc, info in datos["campers"].items()
        if info.get("riesgo") == "Alto"
    }

    if not campers_riesgo:
        print("No hay campers en riesgo alto.")
        return

    print(f"\nTotal de campers en riesgo: {len(campers_riesgo)}")
    print("="*60)

    for doc, info in campers_riesgo.items():
        print(f"\nDocumento de Identidad : {doc}")
        print(f"Nombre                 : {info['nombre']} {info.get('apellidos', '')}")
        print(f"Ruta                   : {info.get('ruta_asignada', 'Sin asignar')}")
        print(f"Nota final             : {info.get('nota_final', 0):.2f}")
        print(f"Estado                 : {info.get('estado')}")

        modulos_reprobados = [
            mod_info["nombre"]
            for mod_info in info.get("modulos", {}).values()
            if not mod_info.get("aprobado", True)
        ]

        if modulos_reprobados:
            print(f"Modulos reprobados     : {', '.join(modulos_reprobados)}")


def crear_matricula_modulo():
    """
    Crea una matricula para asignar campers aprobados a un modulo especifico
    con trainer, ruta, fechas y salon de entrenamiento.
    """
    datos = cargar_datos()

    print("\n--- CREAR MATRICULA DE MODULO ---")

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
        print("Esta ruta no tiene modulos.")
        return

    print(f"\nModulos de la ruta '{nombre_ruta}':")
    for id_mod, info_mod in modulos.items():
        print(f"  {id_mod}: {info_mod['nombre']}")

    id_modulo = input("\nIngrese el ID del modulo: ").strip()

    if id_modulo not in modulos:
        print("Modulo no encontrado.")
        return

    modulo = modulos[id_modulo]

    fecha_inicio = input("Fecha de inicio (DD/MM/AAAA): ").strip()
    fecha_fin = input("Fecha de finalizacion (DD/MM/AAAA): ").strip()
    salon = input("Salon de entrenamiento: ").strip()

    modulo["fecha_inicio"] = fecha_inicio
    modulo["fecha_fin"] = fecha_fin
    modulo["salon"] = salon

    guardar_datos(datos)

    print(f"\nMatricula del modulo creada correctamente.")
    print(f"  Modulo   : {modulo['nombre']}")
    print(f"  Ruta     : {nombre_ruta}")
    print(f"  Trainer  : {ruta.get('trainer_asignado', 'Sin asignar')}")
    print(f"  Inicio   : {fecha_inicio}")
    print(f"  Fin      : {fecha_fin}")
    print(f"  Salon    : {salon}")


def evaluar_rendimiento_ruta():
    """
    Evalua el rendimiento de cada camper en una ruta.
    Si la nota es menor a 60, el camper queda en riesgo alto.
    """
    datos = cargar_datos()

    print("\n--- EVALUAR RENDIMIENTO DE RUTA ---")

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
    campers_ruta = ruta.get("campers_asignados", [])

    if not campers_ruta:
        print("No hay campers asignados a esta ruta.")
        return

    print(f"\nEVALUACION DE RENDIMIENTO - RUTA: {nombre_ruta}")
    print("="*60)

    campers_bajo_rendimiento = []

    for doc in campers_ruta:
        if doc not in datos["campers"]:
            continue

        camper = datos["campers"][doc]
        nota_final = camper.get("nota_final", 0)

        print(f"\nDocumento de Identidad : {doc}")
        print(f"Nombre                 : {camper['nombre']} {camper.get('apellidos', '')}")
        print(f"Nota final             : {nota_final:.2f}")
        print(f"Riesgo                 : {camper.get('riesgo', 'Bajo')}")

        if nota_final < 60:
            print("BAJO RENDIMIENTO - Generando llamado de atencion")
            campers_bajo_rendimiento.append(camper["nombre"])
            camper["riesgo"] = "Alto"

    if campers_bajo_rendimiento:
        print(f"\n{len(campers_bajo_rendimiento)} camper(s) en bajo rendimiento:")
        for nombre in campers_bajo_rendimiento:
            print(f"  - {nombre}")
        guardar_datos(datos)
    else:
        print("\nTodos los campers tienen buen rendimiento.")


def matricular_camper_pre_registrado():
    """
    Matricula un camper que se pre-registro desde el menu principal.
    El coordinador asigna: ID, Trainer, Ruta, Fecha inicio, Fecha fin y Salon.
    """
    datos = cargar_datos()

    print("\n" + "="*50)
    print("--- MATRICULAR CAMPER PRE-REGISTRADO ---")
    print("="*50)

    # Cargar pre-registros
    archivo_preregistros = "pre_registros.json"
    if not os.path.exists(archivo_preregistros):
        print("No hay pre-registros disponibles.")
        return

    with open(archivo_preregistros, "r", encoding="utf-8") as f:
        pre_registros = json.load(f)

    if not pre_registros:
        print("No hay pre-registros disponibles.")
        return

    print("\nPRE-REGISTROS DISPONIBLES:")
    print("-"*50)
    for doc, info in pre_registros.items():
        print(f"\nDocumento de Identidad : {doc}")
        print(f"Nombre                 : {info['nombre']} {info['apellidos']}")
        print(f"Direccion              : {info['direccion']}")
        print(f"Acudiente              : {info['acudiente']}")
        print(f"Telefono celular       : {info['telefono_celular']}")
        print("-"*50)

    documento = input("\nIngrese el Documento de Identidad a matricular: ").strip()

    if documento not in pre_registros:
        print("Documento de Identidad no encontrado en pre-registros.")
        return

    pre_reg = pre_registros[documento]

    # Mostrar rutas disponibles
    if not datos["rutas"]:
        print("No hay rutas registradas. Por favor cree una ruta primero.")
        return

    print("\nRUTAS DISPONIBLES:")
    for nombre_ruta, info_ruta in datos["rutas"].items():
        disponibles = info_ruta["capacidad"] - len(info_ruta.get("campers_asignados", []))
        print(f"  - {nombre_ruta}  (Disponibles: {disponibles}/{info_ruta['capacidad']})")

    ruta_asignada = input("\nRuta a asignar: ").strip()

    if ruta_asignada not in datos["rutas"]:
        print("Ruta no encontrada.")
        return

    ruta = datos["rutas"][ruta_asignada]

    if len(ruta.get("campers_asignados", [])) >= ruta["capacidad"]:
        print("La ruta ha alcanzado su capacidad maxima.")
        return

    # Mostrar trainers disponibles para esa ruta
    especialidad_requerida = ruta.get("especialidad", ruta_asignada)
    trainers_compatibles = {
        id_t: info_t for id_t, info_t in datos["trainers"].items()
        if especialidad_requerida in info_t["especialidades"]
    }

    if trainers_compatibles:
        print(f"\nTRAINERS CON ESPECIALIDAD EN '{especialidad_requerida}':")
        for id_t, info_t in trainers_compatibles.items():
            print(f"  - {id_t}  {info_t['nombre']}")
        trainer_asignado = input("\nID del Trainer a asignar: ").strip()
        if trainer_asignado not in trainers_compatibles:
            print("Trainer no encontrado o no compatible. Se asignara 'Sin asignar'.")
            trainer_asignado = None
    else:
        print(f"\nNo hay trainers con especialidad en '{especialidad_requerida}'.")
        trainer_asignado = None

    # Pedir fechas y salon
    fecha_inicio = input("Fecha de inicio (DD/MM/AAAA): ").strip()
    fecha_fin = input("Fecha de fin (DD/MM/AAAA): ").strip()
    salon = input("Salon: ").strip()

    # Crear el camper en el sistema principal
    datos["campers"][documento] = {
        "nombre": pre_reg["nombre"],
        "apellidos": pre_reg["apellidos"],
        "direccion": pre_reg["direccion"],
        "acudiente": pre_reg["acudiente"],
        "telefono_celular": pre_reg["telefono_celular"],
        "telefono_fijo": "N/A",
        "estado": "Cursando",
        "riesgo": "Bajo",
        "ruta_asignada": ruta_asignada,
        "trainer_asignado": trainer_asignado,
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_fin,
        "salon": salon,
        "modulos": {},
        "nota_final": 0
    }

    # Agregar a la ruta
    if "campers_asignados" not in ruta:
        ruta["campers_asignados"] = []
    ruta["campers_asignados"].append(documento)

    # Actualizar trainer si existe
    if trainer_asignado and trainer_asignado in datos["trainers"]:
        if "rutas_asignadas" not in datos["trainers"][trainer_asignado]:
            datos["trainers"][trainer_asignado]["rutas_asignadas"] = []
        if ruta_asignada not in datos["trainers"][trainer_asignado]["rutas_asignadas"]:
            datos["trainers"][trainer_asignado]["rutas_asignadas"].append(ruta_asignada)

    # Guardar datos
    guardar_datos(datos)

    # Eliminar del pre-registro
    del pre_registros[documento]
    with open(archivo_preregistros, "w", encoding="utf-8") as f:
        json.dump(pre_registros, f, indent=4, ensure_ascii=False)

    print("\n" + "="*50)
    print("MATRICULA COMPLETADA EXITOSAMENTE")
    print("="*50)
    print(f"Camper          : {pre_reg['nombre']} {pre_reg['apellidos']}")
    print(f"Documento de Identidad       : {documento}")
    print(f"Ruta            : {ruta_asignada}")
    print(f"Trainer         : {trainer_asignado or 'Sin asignar'}")
    print(f"Fecha inicio    : {fecha_inicio}")
    print(f"Fecha fin       : {fecha_fin}")
    print(f"Salon           : {salon}")
    print(f"Estado          : Cursando")

