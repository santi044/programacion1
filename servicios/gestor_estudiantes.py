"""GestorEstudiantes: AGREGA objetos Estudiante (agregación)."""

from servicios.estudiante_repositorio import EstudianteRepositorio


class GestorEstudiantes:
    """Administra la lista de estudiantes y la mantiene sincronizada con MySQL."""

    def __init__(self, repositorio=None):
        self.__repositorio = repositorio or EstudianteRepositorio()
        self.__estudiantes = self.__repositorio.listar_todos()

    def registrar(self, estudiante):
        self.__repositorio.guardar(estudiante)  # lanza ValueError si ya existe
        self.__estudiantes.append(estudiante)

    def buscar(self, identificacion):
        for estudiante in self.__estudiantes:
            if estudiante.get_identificacion() == identificacion:
                return estudiante
        return None

    def listar(self):
        return list(self.__estudiantes)

    def eliminar(self, identificacion):
        estudiante = self.buscar(identificacion)
        if estudiante is None:
            raise ValueError("No existe un estudiante con esa identificación")
        self.__repositorio.eliminar(identificacion)
        self.__estudiantes.remove(estudiante)

    def actualizar_promedio(self, identificacion, promedio):
        estudiante = self.buscar(identificacion)
        if estudiante is None:
            raise ValueError("No existe un estudiante con esa identificación")
        estudiante.set_promedio(promedio)  # valida 0.0 - 5.0
        self.__repositorio.actualizar_promedio(identificacion, promedio)
