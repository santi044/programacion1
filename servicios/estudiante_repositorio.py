"""Repositorio de estudiantes: aquí vive todo el SQL de esa tabla."""

from mysql.connector import IntegrityError

from database.consultas import abrir_cursor
from modelos.estudiante import Estudiante

COLUMNAS = "id, nombre, email, codigo, programa, promedio"


class EstudianteRepositorio:
    """Guarda y recupera objetos Estudiante de MySQL."""

    def guardar(self, est):
        sql = f"INSERT INTO estudiantes ({COLUMNAS}) VALUES (%s,%s,%s,%s,%s,%s)"
        valores = (
            est.get_identificacion(),
            est.get_nombre(),
            est.get_email(),
            est.get_codigo(),
            est.get_programa(),
            est.get_promedio(),
        )
        try:
            with abrir_cursor(confirmar=True) as cur:
                cur.execute(sql, valores)
        except IntegrityError as error:
            raise ValueError(
                "Ya existe un estudiante con esa identificación"
            ) from error

    def buscar_por_id(self, id_est):
        sql = f"SELECT {COLUMNAS} FROM estudiantes WHERE id = %s"
        with abrir_cursor() as cur:
            cur.execute(sql, (id_est,))
            fila = cur.fetchone()
        return Estudiante(*fila) if fila else None

    def listar_todos(self):
        sql = f"SELECT {COLUMNAS} FROM estudiantes ORDER BY nombre"
        with abrir_cursor() as cur:
            cur.execute(sql)
            filas = cur.fetchall()
        return [Estudiante(*fila) for fila in filas]

    def actualizar_promedio(self, id_est, promedio):
        sql = "UPDATE estudiantes SET promedio = %s WHERE id = %s"
        with abrir_cursor(confirmar=True) as cur:
            cur.execute(sql, (promedio, id_est))

    def eliminar(self, id_est):
        """Borra el estudiante y sus matrículas (las notas caen en cascada)."""
        with abrir_cursor(confirmar=True) as cur:
            cur.execute("DELETE FROM matriculas WHERE estudiante_id = %s", (id_est,))
            cur.execute("DELETE FROM estudiantes WHERE id = %s", (id_est,))
            return cur.rowcount > 0
