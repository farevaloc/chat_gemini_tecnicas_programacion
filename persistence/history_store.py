import json
import os
from datetime import datetime
from config import HISTORIAL_ARCHIVO

# Función cargar historial
def cargar_historial():
    try:
        if os.path.exists(HISTORIAL_ARCHIVO):
            with open(HISTORIAL_ARCHIVO, 'r', encoding='utf-8') as archivo:
                historial = json.load(archivo)
                return historial
        else:
            return []
    except json.JSONDecodeError:
        print('Error al cargar historial por formato de archivo incorrecto')
        return []
    except Exception as error:
        print(f'Error al cargar historial: {error}')
        return []

# Función guardar historial
def guardar_historial(historial):
    try:
        # Proceso de guardado del historial
        with open(HISTORIAL_ARCHIVO, 'w', encoding='utf-8') as archivo:
            json.dump(historial, archivo, ensure_ascii=False, indent=2)
        return True
    except Exception as error:
        print(f'Error al guardar historial: {error}')
        return False

# Función para agregar mensaje al historial
def agregar_mensaje(historial, rol, contenido):
    # Crea un nuevo mensaje
    nuevo_mensaje = {
        'role': rol,
        'parts': [{'text': contenido}],
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    # Agrega el nuevo mensaje al historial
    historial.append(nuevo_mensaje)
    # Guarda el historial actualizado
    guardar_historial(historial)
    return historial

# Función para limpiar historial
def limpiar_historial():
    try:
        if os.path.exists(HISTORIAL_ARCHIVO):
            os.remove(HISTORIAL_ARCHIVO)
            print('Historial borrado con éxito')
        else:
            print('No hay historial para borrar')
        return True
    except Exception as error:
        print(f'Error al limpiar historial: {error}')
        return False

# Función para mostrar historial para el usuario
def mostrar_historial():
    historial = cargar_historial()
    if len(historial) == 0:
        print('No hay mensajes en el historial')
        return
    for mensaje in historial:
        rol = mensaje.get('role', 'Desconocido')
        texto = mensaje.get('parts', [{}])[0].get('text', 'Desconocido')
        timestamp = mensaje.get('timestamp', 'Desconocido')
        if rol == 'user':
            print(f'Tú [{timestamp}]: ')
            print(f'{texto}')
        else:
            print(f'Tutor IA [{timestamp}]: ')
            print(f'{texto}')

# Función para preparar historial para la API de Gemini
def preparar_historial_gemini_api():
    historial = cargar_historial()
    historial_gemini = []
    for mensaje in historial:
        nuevo_mensaje = {
            'role': mensaje.get('role'),
            'parts': mensaje.get('parts')
        }
        historial_gemini.append(nuevo_mensaje)
    return historial_gemini












