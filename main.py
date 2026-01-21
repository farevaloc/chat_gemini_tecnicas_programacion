try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from config import MENSAJE_BIENVENIDA, MENSAJE_AYUDA, MENSAJE_DESPEDIDA
from domain.validators import *
from persistence.history_store import *
from services.gemini_service import *

def procesar_comando(comando):
    if comando == 'ayuda':
        print(MENSAJE_AYUDA)
        return True
    elif comando == 'historial':
        mostrar_historial()
        return True
    elif comando == 'limpiar':
        limpiar_historial()
        print('Historial borrado con éxito')
        return True
    elif comando == 'salir':
        print(MENSAJE_DESPEDIDA)
        return False
    else:
        print('Comando no reconocido')
        return True

def procesar_pregunta(pregunta):
    historial = preparar_historial_gemini_api()
    exito, respuesta = enviar_mensaje(pregunta, historial)
    if exito:
        print("\n" + "─" * 60)
        print("🤖 TUTOR:")
        print("─" * 60)
        print(respuesta)
        print("─" * 60 + "\n")
        historial_actual = cargar_historial()
        agregar_mensaje(historial_actual, 'user', pregunta)
        historial_actual = cargar_historial()
        agregar_mensaje(historial_actual, 'model', respuesta)
    else:
        print(f'Error: {respuesta}')


def main():
    print(MENSAJE_BIENVENIDA)
    continuar = True
    while continuar:
        try:
            mensaje_usuario = input('Tú: ')
            mensaje_usuario = limpiar_texto(mensaje_usuario)
            if validar_entrada_vacia(mensaje_usuario):
                print(f'No puedo responder mensajes vacíos, escribe algo.')
                continue
            if es_comando_especial(mensaje_usuario):
                tipo_comando = obtener_tipo_comando(mensaje_usuario)
                # debo llamar a una funcion que tenga el proceso de todos los comandos
                continuar = procesar_comando(tipo_comando)
            else:
                procesar_pregunta(mensaje_usuario)
        except Exception as Error:
            print(f'Error: {Error}')

if __name__ == '__main__':
    main()