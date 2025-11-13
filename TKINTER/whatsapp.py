import requests
from random import randint
from dotenv import load_dotenv
from os import getenv

ACCOUNT_SID = getenv("WS_SID")
AUTH_TOKEN = getenv("WS_TOKEN")
TWILIO_WHATSAPP_NUMBER = getenv("WS_NUMBER")


# ============== ENVIAR CODIGO POR WHATSAPP ==============
def enviarCodeWhatsApp(numeroTelefono):
    code = str(randint(100000, 999999))
    mensaje = f"¡Hola!,\nTu código de verificación es: {code}\nGracias por registrarte en nuestra clínica."

    enviarWhatsApp(numeroTelefono, mensaje)
    return code


# ============== ENVIAR AVISO POR WHATSAPP ==============
def enviarAvisoWhatsApp(numeroTelefono, nombreUsuario):
    mensaje = f"¡Hola {nombreUsuario}!,\nTu turno ha sido aceptado.\nPorfavor preséntate a la clínica."
    enviarWhatsApp(numeroTelefono, mensaje)


# ============== FUNCION INTERNA ==============
def enviarWhatsApp(numeroTelefono, mensaje):
    url = f"https://api.twilio.com/2010-04-01/Accounts/{ACCOUNT_SID}/Messages.json"

    datos = {
        "From": TWILIO_WHATSAPP_NUMBER,
        "To": f"whatsapp:{numeroTelefono}",
        "Body": mensaje,
    }

    try:
        respuesta = requests.post(url, data=datos, auth=(ACCOUNT_SID, AUTH_TOKEN))

        if respuesta.status_code == 201:
            print(f"Mensaje enviado a {numeroTelefono}")
            return True
        else:
            print(f"Error al enviar mensaje: {respuesta.text}")
            return False
    except Exception as e:
        print(f"Error en la conexión: {e}")
        return False
