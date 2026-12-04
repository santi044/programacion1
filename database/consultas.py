"""Utilidad para ejecutar SQL con commit/rollback y cierre automático."""

from contextlib import contextmanager

from database.conexion import obtener_conexion


@contextmanager
def abrir_cursor(confirmar=False):
    """Entrega un cursor; hace commit si confirmar=True y siempre cierra."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        yield cursor
        if confirmar:
            conexion.commit()
    except Exception:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()
