"""Repositorio de docentes."""

from mysql.connector import IntegrityError

from database.consultas import abrir_cursor
from modelos.docente import Docente

COLUMNAS = "id, nombre, email, especialidad, titulo"


class DocenteRepositorio:
    """Guarda y recupera objetos Docente de MySQL."""

    def guardar(self, doc):
        sql = f"INSERT INTO docentes ({COLUMNAS}) VALUES (%s,%s,%s,%s,%s)"
        valores = (
            doc.get_identificacion(),
            doc.get_nombre(),
            doc.get_email(),
            doc.get_especialidad(),
            doc.get_titulo(),
        )
        try:
            with abrir_cursor(confirmar=True) as cur:
                cur.execute(sql, valores)
        except IntegrityError as error:
            raise ValueError("Ya existe un docente con esa identificación") from error

    def buscar_por_id(self, id_doc):
        sql = f"SELECT {COLUMNAS} FROM docentes WHERE id = %s"
        with abrir_cursor() as cur:
            cur.execute(sql, (id_doc,))
            fila = cur.fetchone()
        return Docente(*fila) if fila else None

    def listar_todos(self):
        sql = f"SELECT {COLUMNAS} FROM docentes ORDER BY nombre"
        with abrir_cursor() as cur:
            cur.execute(sql)
            filas = cur.fetchall()
        return [Docente(*fila) for fila in filas]
