# utils.py
import json
import os

def cargar_datos():
    """
    Carga los datos del archivo JSON.
    Si el archivo no existe, lo crea con la estructura base.
    """
    archivo = "datos.json"
    
    # Estructura base del JSON
    estructura_base = {
        "campers": {},
        "trainers": {},
        "coordinadores": {},
        "rutas": {}
    }
    
    # Si el archivo no existe, crearlo
    if not os.path.exists(archivo):
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(estructura_base, f, indent=4, ensure_ascii=False)
        return estructura_base
    
    # Cargar datos existentes
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
        
        # Asegurar que todas las claves existen
        for clave in estructura_base.keys():
            if clave not in datos:
                datos[clave] = estructura_base[clave]
        
        return datos
    
    except json.JSONDecodeError:
        print("⚠️  Error al leer el archivo JSON. Creando uno nuevo.")
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(estructura_base, f, indent=4, ensure_ascii=False)
        return estructura_base
    
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return estructura_base

def guardar_datos(datos):
    """
    Guarda los datos en el archivo JSON.
    """
    archivo = "datos.json"
    
    try:
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
        return True
    
    except Exception as e:
        print(f"❌ Error al guardar datos: {e}")
        return False

def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    """Pausa la ejecución hasta que el usuario presione Enter"""
    input("\nPresione Enter para continuar...")