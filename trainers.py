# trainers.py
from utils import cargar_datos, guardar_datos

def menu_trainers():
    while True:
        print("\n" + "-"*50)
        print("👨‍🏫 ROL: TRAINER - GESTIÓN DE TRAINERS")
        print("-"*50)
        print("1. ➕ Registrar Trainer")
        print("2. 👀 Ver Trainers")
        print("3. ✏️  Actualizar Trainer")
        print("4. 🗑️  Eliminar Trainer")
        print("5. 🎯 Asignar Trainer a Ruta")
        print("6. ⬅️  Volver al menú principal")
        print("-"*50)

        opcion = input("Seleccione una opción: ").strip()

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
            print("❌ Opción inválida.")

def registrar_trainer():
    datos = cargar_datos()

    print("\n--- REGISTRO DE TRAINER ---")

    id_trainer = input("ID del trainer: ").strip()

    if id_trainer in datos["trainers"]:
        print("❌ Ese ID ya existe.")
        return

    nombre = input("Nombre completo: ").strip()
    
    # Horario
    print("\n⏰ Horario (formato 24 horas)")
    hora_inicio = input("Hora de inicio (ej: 6 para 6AM): ").strip()
    hora_fin = input("Hora de fin (ej: 14 para 2PM): ").strip()
    
    try:
        hora_inicio = int(hora_inicio)
        hora_fin = int(hora_fin)
        if not (0 <= hora_inicio < 24 and 0 <= hora_fin < 24 and hora_inicio < hora_fin):
            print("❌ Horario inválido.")
            return
    except ValueError:
        print("❌ Debe ingresar números válidos.")
        return

    # Especialidades
    print("\n🎯 Especialidades disponibles:")
    print("1. NodeJS")
    print("2. Java")
    print("3. NetCore")
    
    especialidades = []
    print("\nIngrese los números de las especialidades (separados por comas):")
    especialidades_input = input("Ejemplo: 1,2 para NodeJS y Java: ").strip()
    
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
        print("❌ Debe seleccionar al menos una especialidad.")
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
    print("✅ Trainer registrado exitosamente.")

def ver_trainers():
    datos = cargar_datos()

    print("\n" + "="*50)
    print("--- LISTA DE TRAINERS ---")
    print("="*50)

    if not datos["trainers"]:
        print("⚠️  No hay trainers registrados.")
        return

    for id_trainer, info in datos["trainers"].items():
        print(f"\n👨‍🏫 ID: {id_trainer}")
        print(f"📛 Nombre: {info['nombre']}")
        print(f"⏰ Horario: {info['horario']['inicio']}:00 - {info['horario']['fin']}:00")
        print(f"🎯 Especialidades: {', '.join(info['especialidades'])}")
        print(f"📚 Rutas asignadas: {len(info.get('rutas_asignadas', []))}")
        if info.get('rutas_asignadas'):
            print(f"   → {', '.join(info['rutas_asignadas'])}")
        print(f"✅ Disponible: {'Sí' if info.get('disponible', True) else 'No'}")
        print("-" * 50)

def actualizar_trainer():
    datos = cargar_datos()

    print("\n--- ACTUALIZAR TRAINER ---")
    id_trainer = input("Ingrese el ID del trainer a actualizar: ").strip()

    if id_trainer not in datos["trainers"]:
        print("❌ Trainer no encontrado.")
        return

    trainer = datos["trainers"][id_trainer]

    print("\n📝 Deje en blanco si no desea cambiar el dato.")

    nombre = input(f"Nombre ({trainer['nombre']}): ").strip()
    
    if nombre:
        trainer["nombre"] = nombre

    print("\n¿Desea actualizar el horario? (s/n): ", end="")
    if input().strip().lower() == "s":
        try:
            hora_inicio = input(f"Hora inicio ({trainer['horario']['inicio']}): ").strip()
            hora_fin = input(f"Hora fin ({trainer['horario']['fin']}): ").strip()
            
            if hora_inicio:
                trainer["horario"]["inicio"] = int(hora_inicio)
            if hora_fin:
                trainer["horario"]["fin"] = int(hora_fin)
        except ValueError:
            print("⚠️  Horario no actualizado por error en el formato.")

    guardar_datos(datos)
    print("✅ Trainer actualizado correctamente.")

def eliminar_trainer():
    datos = cargar_datos()

    print("\n--- ELIMINAR TRAINER ---")
    id_trainer = input("Ingrese el ID del trainer a eliminar: ").strip()

    if id_trainer not in datos["trainers"]:
        print("❌ Trainer no encontrado.")
        return

    # Verificar si tiene rutas asignadas
    trainer = datos["trainers"][id_trainer]
    if trainer.get("rutas_asignadas"):
        print(f"⚠️  Este trainer tiene {len(trainer['rutas_asignadas'])} ruta(s) asignada(s).")
        print("Primero debe reasignar las rutas a otro trainer.")
        return

    confirmacion = input("⚠️  ¿Está seguro que desea eliminar este trainer? (s/n): ").strip().lower()

    if confirmacion == "s":
        del datos["trainers"][id_trainer]
        guardar_datos(datos)
        print("✅ Trainer eliminado correctamente.")
    else:
        print("❌ Operación cancelada.")

def asignar_trainer_a_ruta():
    """Asigna un trainer a una ruta según sus especialidades y disponibilidad"""
    datos = cargar_datos()

    print("\n--- ASIGNAR TRAINER A RUTA ---")
    
    # Mostrar rutas disponibles
    print("\n📚 Rutas disponibles:")
    if not datos["rutas"]:
        print("⚠️  No hay rutas registradas.")
        return

    for nombre_ruta, info_ruta in datos["rutas"].items():
        trainer_actual = info_ruta.get("trainer_asignado", "Sin asignar")
        print(f"  • {nombre_ruta} - Trainer: {trainer_actual}")

    nombre_ruta = input("\nIngrese el nombre de la ruta: ").strip()

    if nombre_ruta not in datos["rutas"]:
        print("❌ Ruta no encontrada.")
        return

    ruta = datos["rutas"][nombre_ruta]
    
    # Obtener especialidad requerida de la ruta
    especialidad_requerida = ruta.get("especialidad", nombre_ruta)
    
    # Mostrar trainers compatibles
    print(f"\n👨‍🏫 Trainers con especialidad en '{especialidad_requerida}':")
    trainers_compatibles = {}
    
    for id_t, info_t in datos["trainers"].items():
        if especialidad_requerida in info_t["especialidades"]:
            trainers_compatibles[id_t] = info_t
            disponibilidad = "✅ Disponible" if info_t.get("disponible", True) else "⚠️  Ocupado"
            print(f"  • {id_t} - {info_t['nombre']} - {disponibilidad}")
            print(f"    Horario: {info_t['horario']['inicio']}:00 - {info_t['horario']['fin']}:00")

    if not trainers_compatibles:
        print(f"⚠️  No hay trainers con especialidad en '{especialidad_requerida}'.")
        return

    id_trainer = input("\nIngrese el ID del trainer: ").strip()

    if id_trainer not in trainers_compatibles:
        print("❌ Trainer no encontrado o no tiene la especialidad requerida.")
        return

    # Asignar
    trainer = datos["trainers"][id_trainer]
    
    # Remover asignación anterior si existe
    if ruta.get("trainer_asignado") and ruta["trainer_asignado"] in datos["trainers"]:
        old_trainer = datos["trainers"][ruta["trainer_asignado"]]
        if nombre_ruta in old_trainer.get("rutas_asignadas", []):
            old_trainer["rutas_asignadas"].remove(nombre_ruta)

    # Nueva asignación
    ruta["trainer_asignado"] = id_trainer
    
    if "rutas_asignadas" not in trainer:
        trainer["rutas_asignadas"] = []
    
    if nombre_ruta not in trainer["rutas_asignadas"]:
        trainer["rutas_asignadas"].append(nombre_ruta)

    # Actualizar campers de la ruta
    for id_camper in ruta.get("campers_asignados", []):
        if id_camper in datos["campers"]:
            datos["campers"][id_camper]["trainer_asignado"] = id_trainer

    guardar_datos(datos)
    print(f"✅ Trainer '{trainer['nombre']}' asignado exitosamente a la ruta '{nombre_ruta}'.")
