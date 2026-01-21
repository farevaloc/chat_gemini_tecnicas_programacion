import os
# Variable de la API de Gemini
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
# URL de la API de Gemini
GEMINI_API_URL = 'https://generativelanguage.googleapis.com/v1beta/models'
# Modelo de lenguaje de Gemini
GEMINI_MODEL = 'gemini-3-flash-preview'
# Nombre del archivo de historial
HISTORIAL_ARCHIVO = 'historial.json'

# Definición del mensaje de bienvenida
MENSAJE_BIENVENIDA = """
╔══════════════════════════════════════════════════════════╗
║   🚀 BIENVENIDO AL SISTEMA DE GESTIÓN DE CONSOLA         ║
║          v1.0 - Panel de Control Principal               ║
╚══════════════════════════════════════════════════════════╝
¡Hola! Soy tu asistente virtual. Para comenzar, por favor 
utiliza alguno de los siguientes comandos disponibles:
📂 COMANDOS DE NAVEGACIÓN
────────────────────────────────────────────────────────────
  /ayuda     ➜  Muestra esta lista de comandos.
  /historial ➜  Visualiza las conversaciones guardadas.
  /limpiar   ➜  Borra el rastro de la sesión actual.
  /salir     ➜  Finaliza el programa de forma segura.
────────────────────────────────────────────────────────────
"""
# Mensaje de ayuda
MENSAJE_AYUDA = """
┌──────────────────────────────────────────────────────────┐
│              📖 GUÍA RÁPIDA DE COMANDOS                  │
└──────────────────────────────────────────────────────────┘
 ¿Necesitas asistencia? Aquí tienes el manual de uso:
  COMANDO       ACCIÓN
  ───────────   ──────────────────────────────────────────
  /ayuda     |  Despliega este panel de asistencia.
  /historial |  Recupera los registros de mensajes previos.
  /limpiar   |  Reinicia la consola y borra el registro.
  /salir     |  Cierra la aplicación y guarda cambios.
  ───────────   ──────────────────────────────────────────
💡 CONSEJO: Escribe el comando exactamente como aparece, 
incluyendo la barra diagonal (/).
"""
# Mensaje de despedida
MENSAJE_DESPEDIDA = """
          ________________________________________
         /                                        \\
        |    ✅ SESIÓN FINALIZADA CON ÉXITO        |
         \\________________________________________/
  El programa se ha cerrado correctamente. Gracias por 
  confiar en nosotros para gestionar tu información.
  ✨ ¡Que tengas un excelente resto de día!
  ────────────────────────────────────────────────────
  [ Proceso terminado ]
"""

