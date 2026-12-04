"""Menú principal del Sistema de Gestión Académica (SGA)."""

from mysql.connector import Error as ErrorBD

from modelos.docente import Docente
from modelos.estudiante import Estudiante
from servicios.gestor_cursos import GestorCursos
from servicios.gestor_estudiantes import GestorEstudiantes


def pedir_texto(mensaje):
    return input(mensaje).strip()


def pedir_entero(mensaje):
    try:
        return int(input(mensaje))
    except ValueError as error:
        raise ValueError("Debe escribir un número entero") from error


def pedir_nota(mensaje):
    try:
        return float(input(mensaje).replace(",", "."))
    except ValueError as error:
        raise ValueError("La nota debe ser un número, por ejemplo 4.5") from error


def ejecutar(accion):
    """Corre una acción del menú sin que un error cierre el programa."""
    try:
        accion()
    except (ValueError, ConnectionError, ErrorBD) as error:
        print(f"⚠ {error}")


def mostrar_lista(titulo, elementos):
    print(f"\n--- {titulo} ---")
    if not elementos:
        print("(sin registros)")
    for elemento in elementos:
        print(elemento.mostrar_info())


def submenu(titulo, opciones):
    """Muestra un submenú en bucle hasta que el usuario elige 0."""
    while True:
        print(f"\n=== {titulo} ===")
        for numero, (texto, _) in enumerate(opciones, start=1):
            print(f"{numero}. {texto}")
        print("0. Volver")
        eleccion = input("Opción: ").strip()
        if eleccion == "0":
            return
        if not eleccion.isdigit() or not 1 <= int(eleccion) <= len(opciones):
            print("⚠ Opción inválida")
            continue
        ejecutar(opciones[int(eleccion) - 1][1])


class ConsolaSGA:
    """Interfaz de consola: solo pide datos y delega en los gestores."""

    def __init__(self):
        self.__estudiantes = GestorEstudiantes()
        self.__cursos = GestorCursos(self.__estudiantes)

    # ---------- estudiantes ----------
    def _registrar_estudiante(self):
        estudiante = Estudiante(
            pedir_texto("Identificación: "),
            pedir_texto("Nombre: "),
            pedir_texto("Email: "),
            pedir_texto("Código estudiantil: "),
            pedir_texto("Programa: "),
        )
        self.__estudiantes.registrar(estudiante)
        print("✅ Estudiante registrado")

    def _listar_estudiantes(self):
        mostrar_lista("Estudiantes", self.__estudiantes.listar())

    def _buscar_estudiante(self):
        estudiante = self.__estudiantes.buscar(pedir_texto("Identificación: "))
        print(estudiante.mostrar_info() if estudiante else "No existe ese estudiante")

    def _eliminar_estudiante(self):
        self.__estudiantes.eliminar(pedir_texto("Identificación: "))
        print("✅ Estudiante eliminado")

    def menu_estudiantes(self):
        submenu(
            "ESTUDIANTES",
            [
                ("Registrar estudiante", self._registrar_estudiante),
                ("Listar estudiantes", self._listar_estudiantes),
                ("Buscar estudiante", self._buscar_estudiante),
                ("Eliminar estudiante", self._eliminar_estudiante),
            ],
        )

    # ---------- docentes y cursos ----------
    def _registrar_docente(self):
        docente = Docente(
            pedir_texto("Identificación: "),
            pedir_texto("Nombre: "),
            pedir_texto("Email: "),
            pedir_texto("Especialidad: "),
            pedir_texto("Título: "),
        )
        self.__cursos.registrar_docente(docente)
        print("✅ Docente registrado")

    def _listar_docentes(self):
        mostrar_lista("Docentes", self.__cursos.listar_docentes())

    def _crear_curso(self):
        self.__cursos.crear_curso(
            pedir_texto("Código del curso: "),
            pedir_texto("Nombre: "),
            pedir_entero("Créditos: "),
            pedir_entero("Cupo máximo: "),
            pedir_texto("Id del docente (Enter si aún no tiene): ") or None,
        )
        print("✅ Curso creado")

    def _asignar_docente(self):
        self.__cursos.asignar_docente(
            pedir_texto("Código del curso: "), pedir_texto("Id del docente: ")
        )
        print("✅ Docente asignado")

    def _listar_cursos(self):
        mostrar_lista("Cursos", self.__cursos.listar_cursos())

    def menu_cursos(self):
        submenu(
            "CURSOS",
            [
                ("Registrar docente", self._registrar_docente),
                ("Listar docentes", self._listar_docentes),
                ("Crear curso", self._crear_curso),
                ("Asignar docente a curso", self._asignar_docente),
                ("Listar cursos", self._listar_cursos),
            ],
        )

    # ---------- matrículas ----------
    def _matricular(self):
        self.__cursos.matricular(
            pedir_texto("Id del estudiante: "), pedir_texto("Código del curso: ")
        )
        print("✅ Estudiante matriculado")

    def _registrar_nota(self):
        self.__cursos.registrar_nota(
            pedir_texto("Id del estudiante: "),
            pedir_texto("Código del curso: "),
            pedir_texto("Actividad: "),
            pedir_nota("Nota (0.0 a 5.0): "),
        )
        print("✅ Calificación registrada")

    def _ver_matricula(self):
        matricula = self.__cursos.buscar_matricula(
            pedir_texto("Id del estudiante: "), pedir_texto("Código del curso: ")
        )
        print(matricula.mostrar_info() if matricula else "No existe esa matrícula")

    def menu_matriculas(self):
        submenu(
            "MATRÍCULAS",
            [
                ("Matricular estudiante en curso", self._matricular),
                ("Registrar calificación", self._registrar_nota),
                ("Ver matrícula y promedio", self._ver_matricula),
            ],
        )

    # ---------- reportes ----------
    def _reporte_estudiantes(self):
        print("\n--- Estudiantes y promedio general ---")
        for estudiante in self.__estudiantes.listar():
            print(f"{estudiante.get_nombre()}: {estudiante.get_promedio():.2f}")

    def _reporte_curso(self):
        codigo = pedir_texto("Código del curso: ")
        curso = self.__cursos.buscar_curso(codigo)
        if curso is None:
            raise ValueError("No existe un curso con ese código")
        matriculas = self.__cursos.matriculas_de_curso(codigo)
        print(curso.mostrar_info())
        print(f"Matriculados: {len(matriculas)}/{curso.get_cupo_maximo()}")
        for matricula in matriculas:
            nombre = matricula.get_estudiante().get_nombre()
            print(f"  - {nombre} | promedio {matricula.promedio():.2f}")

    def _reporte_docente(self):
        cursos = self.__cursos.cursos_de_docente(pedir_texto("Id del docente: "))
        mostrar_lista("Cursos del docente", cursos)

    def menu_reportes(self):
        submenu(
            "REPORTES",
            [
                ("Estudiantes y promedio general", self._reporte_estudiantes),
                ("Estudiantes de un curso", self._reporte_curso),
                ("Cursos de un docente", self._reporte_docente),
            ],
        )

    # ---------- menú principal ----------
    def iniciar(self):
        opciones = {
            "1": self.menu_estudiantes,
            "2": self.menu_cursos,
            "3": self.menu_matriculas,
            "4": self.menu_reportes,
        }
        while True:
            print("\n===== SGA - Universidad Libre =====")
            print("1. Estudiantes\n2. Cursos\n3. Matrículas\n4. Reportes\n5. Salir")
            eleccion = input("Opción: ").strip()
            if eleccion == "5":
                print("¡Hasta pronto!")
                return
            if eleccion in opciones:
                opciones[eleccion]()
            else:
                print("⚠ Opción inválida")


def main():
    try:
        consola = ConsolaSGA()
    except (ConnectionError, ErrorBD) as error:
        print(f"No se pudo iniciar el sistema: {error}")
        return
    consola.iniciar()


if __name__ == "__main__":
    main()
