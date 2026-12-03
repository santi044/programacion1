from modelos.persona import Persona


class Docente(Persona):
    """Docente: dicta muchos cursos (1 docente -> * cursos)."""

    def __init__(self, identificacion, nombre, email, especialidad, titulo=""):
        super().__init__(identificacion, nombre, email)
        self.set_especialidad(especialidad)
        self.set_titulo(titulo)
        self.__cursos = []

    def get_especialidad(self):
        return self.__especialidad

    def set_especialidad(self, especialidad):
        if not especialidad or not especialidad.strip():
            raise ValueError("La especialidad no puede estar vacía")
        self.__especialidad = especialidad

    def get_titulo(self):
        return self.__titulo

    def set_titulo(self, titulo):
        self.__titulo = titulo or ""

    def get_cursos(self):
        return list(self.__cursos)

    def agregar_curso(self, curso):
        if curso not in self.__cursos:
            self.__cursos.append(curso)

    def mostrar_info(self):
        return (
            f"Docente: {self.get_nombre()} | {self.__especialidad} | "
            f"{self.__titulo} | Cursos: {len(self.__cursos)}"
        )
