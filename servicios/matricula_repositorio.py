"""Repositorio de matrículas y sus calificaciones."""

from mysql.connector import IntegrityError

from database.consultas import abrir_cursor
from modelos.calificacion import Calificacion
from modelos.matricula import Matricula
from servicios.curso_repositorio import CursoRepositorio
from servicios.estudiante_repositorio import EstudianteRepositorio


class MatriculaRepositorio:
    """Guarda y recupera Matricula con sus Calificacion de MySQL."""

    def __init__(self):
        self.__estudiantes = EstudianteRepositorio()
        self.__cursos = CursoRepositorio()

    def guardar(self, matricula):
        """Inserta la matrícula y sus calificaciones; devuelve el id nuevo."""
        sql = "INSERT INTO matriculas (estudiante_id, curso_codigo) VALUES (%s,%s)"
        valores = (
            matricula.get_estudiante().get_identificacion(),
            matricula.get_curso().get_codigo(),
        )
        try:
            with abrir_cursor(confirmar=True) as cur:
                cur.execute(sql, valores)
                id_matricula = cur.lastrowid
                for nota in matricula.get_calificaciones():
                    self.__insertar_nota(cur, id_matricula, nota)
        except IntegrityError as error:
            raise ValueError(
                "Ya está matriculado en ese curso, o el estudiante/curso no existe"
            ) from error
        return id_matricula

    @staticmethod
    def __insertar_nota(cur, id_matricula, nota):
        cur.execute(
            "INSERT INTO calificaciones (matricula_id, actividad, nota) "
            "VALUES (%s,%s,%s)",
            (id_matricula, nota.get_actividad(), nota.get_nota()),
        )

    def agregar_calificacion(self, id_estudiante, codigo_curso, actividad, nota):
        """Valida la nota y la guarda en la matrícula existente."""
        calificacion = Calificacion(actividad, nota)  # lanza ValueError si es inválida
        with abrir_cursor(confirmar=True) as cur:
            cur.execute(
                "SELECT id FROM matriculas "
                "WHERE estudiante_id = %s AND curso_codigo = %s",
                (id_estudiante, codigo_curso),
            )
            fila = cur.fetchone()
            if fila is None:
                raise ValueError("El estudiante no está matriculado en ese curso")
            self.__insertar_nota(cur, fila[0], calificacion)

    def buscar(self, id_estudiante, codigo_curso):
        with abrir_cursor() as cur:
            cur.execute(
                "SELECT id FROM matriculas "
                "WHERE estudiante_id = %s AND curso_codigo = %s",
                (id_estudiante, codigo_curso),
            )
            fila = cur.fetchone()
            if fila is None:
                return None
            cur.execute(
                "SELECT actividad, nota FROM calificaciones WHERE matricula_id = %s",
                (fila[0],),
            )
            notas = cur.fetchall()
        matricula = Matricula(
            self.__estudiantes.buscar_por_id(id_estudiante),
            self.__cursos.buscar_por_codigo(codigo_curso),
        )
        for actividad, valor in notas:
            matricula.agregar_calificacion(actividad, float(valor))
        return matricula

    def listar_por_estudiante(self, id_estudiante):
        with abrir_cursor() as cur:
            cur.execute(
                "SELECT curso_codigo FROM matriculas WHERE estudiante_id = %s",
                (id_estudiante,),
            )
            codigos = [fila[0] for fila in cur.fetchall()]
        return [self.buscar(id_estudiante, codigo) for codigo in codigos]

    def listar_por_curso(self, codigo_curso):
        with abrir_cursor() as cur:
            cur.execute(
                "SELECT estudiante_id FROM matriculas WHERE curso_codigo = %s",
                (codigo_curso,),
            )
            ids = [fila[0] for fila in cur.fetchall()]
        return [self.buscar(id_est, codigo_curso) for id_est in ids]
