"""Repositorio de cursos."""

from mysql.connector import IntegrityError

from database.consultas import abrir_cursor
from modelos.curso import Curso
from servicios.docente_repositorio import DocenteRepositorio

COLUMNAS = "codigo, nombre, creditos, cupo_maximo, docente_id"


class CursoRepositorio:
    """Guarda y recupera objetos Curso (con su docente) de MySQL."""

    def __init__(self):
        self.__docentes = DocenteRepositorio()

    def guardar(self, curso):
        docente = curso.get_docente()
        sql = f"INSERT INTO cursos ({COLUMNAS}) VALUES (%s,%s,%s,%s,%s)"
        valores = (
            curso.get_codigo(),
            curso.get_nombre(),
            curso.get_creditos(),
            curso.get_cupo_maximo(),
            docente.get_identificacion() if docente else None,
        )
        try:
            with abrir_cursor(confirmar=True) as cur:
                cur.execute(sql, valores)
        except IntegrityError as error:
            raise ValueError(
                "El curso ya existe o el docente no está registrado"
            ) from error

    def __construir(self, fila):
        codigo, nombre, creditos, cupo, docente_id = fila
        docente = self.__docentes.buscar_por_id(docente_id) if docente_id else None
        return Curso(codigo, nombre, creditos, cupo, docente)

    def buscar_por_codigo(self, codigo):
        sql = f"SELECT {COLUMNAS} FROM cursos WHERE codigo = %s"
        with abrir_cursor() as cur:
            cur.execute(sql, (codigo,))
            fila = cur.fetchone()
        return self.__construir(fila) if fila else None

    def listar_todos(self):
        sql = f"SELECT {COLUMNAS} FROM cursos ORDER BY nombre"
        with abrir_cursor() as cur:
            cur.execute(sql)
            filas = cur.fetchall()
        return [self.__construir(fila) for fila in filas]

    def asignar_docente(self, codigo, id_docente):
        sql = "UPDATE cursos SET docente_id = %s WHERE codigo = %s"
        try:
            with abrir_cursor(confirmar=True) as cur:
                cur.execute(sql, (id_docente, codigo))
        except IntegrityError as error:
            raise ValueError("El docente no está registrado") from error

    def contar_matriculados(self, codigo):
        sql = "SELECT COUNT(*) FROM matriculas WHERE curso_codigo = %s"
        with abrir_cursor() as cur:
            cur.execute(sql, (codigo,))
            return cur.fetchone()[0]
