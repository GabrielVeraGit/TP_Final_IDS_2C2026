import os
from dotenv import load_dotenv
import socket
def obtener_ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # No se envían datos reales, solo sirve para identificar la interfaz activa
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return str(ip)

load_dotenv()


OMDB_API_KEY = os.getenv("OMDB_API_KEY", "")
OMDB_URL = "https://www.omdbapi.com/"

HOST_FRONTEND = os.getenv("HOST_FRONTEND", "localhost")
URL_FRONTEND = "http://"+ obtener_ip_local() +":"+os.getenv("PORT_APLICATIVO_FRONTEND", "5002")+"/cine_paradiso"

HORAS_LIMITE_CANCELACION = 2
MAX_ENTRADAS_POR_RESERVA = 10
MINUTOS_LIMITE_PAGO = 10
MINUTOS_ANTES_VALIDACION_QR = 60
MINUTOS_DESPUES_VALIDACION_QR = 30
MINUTOS_ENTRE_FUNCIONES = 15
DURACION_POR_DEFECTO_MIN = 120
TIMEOUT_OMDB_SEG = 10



