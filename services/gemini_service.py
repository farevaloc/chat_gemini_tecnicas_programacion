import requests
import json
from config import GEMINI_API_KEY, GEMINI_API_URL, GEMINI_MODEL
from domain.tutor_rules import obtener_prompt_sistema

# Construir URL para la API de Gemini
def construir_url():
    url = f'{GEMINI_API_URL}/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}'
    return url

# Construir payload
def construir_payload(mensaje_usuario, historial=None):
    prompt_sistema = obtener_prompt_sistema()
    contents = []
    contents.append({'role': 'user', 'parts': [{'text': prompt_sistema}]})
    contents.append({'role': 'model', 'parts': [{'text': 'Sigue las instrucciones.'}]})
    if historial is not None and len(historial) > 0:
        historial_reciente = historial[-5:]
        for mensaje in historial_reciente:
            contents.append(mensaje)
    contents.append({'role': 'user', 'parts': [{'text': mensaje_usuario}]})
    payload = {
        'contents': contents,
        'generationConfig': {
            'temperature': 0.5,
            'maxOutputTokens': 1024,
        }
    }
    return payload

# Extraer formato respuesta api
def extraer_respuesta(datos):
    try:
        candidates = datos.get("candidates", [])
        if len(candidates) > 0:
            content = candidates[0].get("content", {})
            parts = content.get("parts", [])
            if len(parts) > 0:
                texto = parts[0].get("text", "")
                return texto
        return None
    except Exception as error:
        print(f'Error al extraer respuesta: {error}')
        return None

# Enviar mensaje a la API de Gemini
def enviar_mensaje(mensaje_usuario, historial=None):
    url = construir_url()
    payload = construir_payload(mensaje_usuario, historial)
    headers = {
        'Content-Type': 'application/json'
    }
    try:
        print(f'Pensando...')
        response = requests.post(url, headers=headers, data=json.dumps(payload), timeout=30)
        if response.status_code == 200:
            datos = response.json()
            respuesta = extraer_respuesta(datos)
            if respuesta:
                return(True, respuesta)
            else:
                return (False, 'No se extrajo la respuesta de la API')
        elif response.status_code == 404:
            return (False, 'El recurso solicitado no existe en el servidor.')
        elif response.status_code == 400:
            return(False, 'Error de petición')
        elif response.status_code == 500:
            return(False, 'Error en el servidor de Gemini')
        else:
            return(False, f'Error desconocido: {response.status_code}')
    except requests.exceptions.Timeout:
        return(False, 'Tiempo de espera agotado')
    except requests.exceptions.ConnectionError:
        return(False, 'Error de conexión, verificar internet')
    except Exception as error:
        return(False, f'Error desconocido: {error}')






























