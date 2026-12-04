"""GestorCursos: administra cursos y matrículas (agrega Curso y Matricula)."""

from modelos.curso import Curso
from modelos.matricula import Matricula
from servicios.curso_repositorio import CursoRepositorio
from servicios.docente_repositorio import DocenteRepositorio
from servicios.matricula_repositorio import MatriculaRepositorio


class GestorCursos:
    """Coordina cursos, docentes y matrículas con sus repositorios MySQL."""

    def __init__(self, gestor_estudiantes):
        self.__estudiantes = gestor_estudiantes
        self.__repo_docentes = DocenteRepositorio()
        self.__repo_cursos = CursoRepositorio()
        self.__repo_matriculas = MatriculaRepositorio()
        self.__cursos = self.__repo_cursos.listar_todos()
        self.__matriculas = self.__cargar_matriculas()

    def __cargar_matriculas(self):
        matriculas = []
        for curso in self.__cursos:
            matriculas += self.__repo_matriculas.listar_por_curso(curso.get_codigo())
        return matriculas

    # ---------- docentes ----------
    def registrar_docente(self, docente):
        self.__repo_docentes.guardar(docente)

    def listar_docentes(self):
        return self.__repo_docentes.listar_todos()

    # ---------- cursos ----------
    def crear_curso(self, codigo, nombre, creditos, cupo, id_docente=None):
        docente = None
        if id_docente:
            docente = self.__repo_docentes.buscar_por_id(id_docente)
            if docente is None:
                raise ValueError("No existe un docente con esa identificación")
        curso = Curso(codigo, nombre, creditos, cupo, docente)
        self.__repo_cursos.guardar(curso)
        self.__cursos.append(curso)

    def buscar_curso(self, codigo):
        for curso in self.__cursos:
            if curso.get_codigo() == codigo:
                return curso
        return None

    def listar_cursos(self):
        return list(self.__cursos)

    def asignar_docente(self, codigo, id_docente):
        curso = self.buscar_curso(codigo)
        if curso is None:
            raise ValueError("No existe un curso con ese código")
        docente = self.__repo_docentes.buscar_por_id(id_docente)
        if docente is None:
            raise ValueError("No existe un docente con esa identificación")
        self.__repo_cursos.asignar_docente(codigo, id_docente)
        curso.asignar_docente(docente)

    def cursos_de_docente(self, id_docente):
        return [
            curso
            for curso in self.__cursos
            if curso.get_docente()
            and curso.get_docente().get_identificacion() == id_docente
        ]

    # ---------- matrículas ----------
    def matricular(self, id_estudiante, codigo_curso):
        estudiante = self.__estudiantes.buscar(id_estudiante)
        if estudiante is None:
            raise ValueError("No existe un estudiante con esa identificación")
        curso = self.buscar_curso(codigo_curso)
        if curso is None:
            raise ValueError("No existe un curso con ese código")
        if (
            self.__repo_cursos.contar_matriculados(codigo_curso)
            >= curso.get_cupo_maximo()
        ):
            raise ValueError("El curso no tiene cupos disponibles")
        matricula = Matricula(estudiante, curso)
        self.__repo_matriculas.guardar(matricula)  # ValueError si ya está matriculado
        self.__matriculas.append(matricula)
        return matricula

    def buscar_matricula(self, id_estudiante, codigo_curso):
        for matricula in self.__matriculas:
            if (
                matricula.get_estudiante().get_identificacion() == id_estudiante
                and matricula.get_curso().get_codigo() == codigo_curso
            ):
                return matricula
        return None

    def registrar_nota(self, id_estudiante, codigo_curso, actividad, nota):
        matricula = self.buscar_matricula(id_estudiante, codigo_curso)
        if matricula is None:
            raise ValueError("El estudiante no está matriculado en ese curso")
        nota = round(nota, 1)  # la BD guarda un decimal
        self.__repo_matriculas.agregar_calificacion(
            id_estudiante, codigo_curso, actividad, nota
        )
        matricula.agregar_calificacion(actividad, nota)
        self.__actualizar_promedio_general(id_estudiante)

    def __actualizar_promedio_general(self, id_estudiante):
        promedios = [
            m.promedio()
            for m in self.matriculas_de_estudiante(id_estudiante)
            if m.get_calificaciones()
        ]
        if promedios:
            general = round(sum(promedios) / len(promedios), 2)
            self.__estudiantes.actualizar_promedio(id_estudiante, general)

    def matriculas_de_curso(self, codigo_curso):
        return [
            m for m in self.__matriculas if m.get_curso().get_codigo() == codigo_curso
        ]

    def matriculas_de_estudiante(self, id_estudiante):
        return [
            m
            for m in self.__matriculas
            if m.get_estudiante().get_identificacion() == id_estudiante
        ]
