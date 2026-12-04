import mysql.connector
from mysql.connector import Error

try:
    from database.config_local import CONFIG_BD
except ImportError as e:
    raise ImportError(
        "Falta database/config_local.py: copia config_local.example.py "
        "y escribe tu contraseña de MySQL"
    ) from e


def obtener_conexion():
    try:
        return mysql.connector.connect(**CONFIG_BD)
    except Error as e:
        raise ConnectionError(f"No se pudo conectar: {e}") from e
