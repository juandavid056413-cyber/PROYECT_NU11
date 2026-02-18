# rol_camper.py
# Funciones exclusivas del rol Camper:
# - Ver su propia informacion y notas
from utils import cargar_datos

def menu_rol_camper():
    while True:
        print("\n" + "-"*50)
        print("--- MENU CAMPER ---")
        print("-"*50)
        print("1. Ver mi informacion y notas")
        print("2. Volver al menu principal")
        print("-"*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ver_mi_informacion()
        elif opcion == "2":
            break
        else:
            print("Opcion invalida.")


def ver_mi_informacion():
    """El camper puede consultar su propia informacion y notas ingresando su documento."""
    datos = cargar_datos()

    print("\n--- MI INFORMACION ---")
    documento = input("Ingrese su Documento de Identidad: ").strip()

    if documento not in datos["campers"]:
        print("Documento de Identidad no encontrado.")
        return

    camper = datos["campers"][documento]

    print("\n" + "="*50)
    print("INFORMACION PERSONAL")
    print("="*50)
    print(f"Documento de Identidad : {documento}")
    print(f"Nombre                 : {camper['nombre']} {camper.get('apellidos', '')}")
    print(f"Direccion              : {camper['direccion']}")
    print(f"Acudiente              : {camper['acudiente']}")
    print(f"Telefono celular       : {camper.get('telefono_celular', 'N/A')}")
    print(f"Telefono fijo          : {camper.get('telefono_fijo', 'N/A')}")
    print(f"Estado                 : {camper['estado']}")
    print(f"Riesgo                 : {camper['riesgo']}")
    print(f"Ruta asignada          : {camper.get('ruta_asignada', 'Sin asignar')}")
    print(f"Trainer asignado       : {camper.get('trainer_asignado', 'Sin asignar')}")

    modulos = camper.get("modulos", {})
    if modulos:
        print("\n" + "="*50)
        print("NOTAS POR MODULO")
        print("="*50)
        for id_mod, info_mod in modulos.items():
            print(f"\nModulo : {info_mod['nombre']}")
            print(f"  Teorica  (30%) : {info_mod['nota_teorica']:.2f}")
            print(f"  Practica (60%) : {info_mod['nota_practica']:.2f}")
            print(f"  Quices   (10%) : {info_mod['nota_quices']:.2f}")
            print(f"  Nota final     : {info_mod['nota_final']:.2f}")
            print(f"  Estado         : {'APROBADO' if info_mod['aprobado'] else 'REPROBADO'}")
        print(f"\nNota final general : {camper.get('nota_final', 0):.2f}")
    else:
        print("\nNo tiene notas registradas aun.")
