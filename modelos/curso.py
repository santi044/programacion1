"""Curso: asociación con Docente (el docente es opcional)."""


class Curso:
    """Un curso puede existir sin docente asignado."""

    def __init__(self, codigo, nombre, creditos, cupo_maximo, docente=None):
        self.set_codigo(codigo)
        self.set_nombre(nombre)
        self.set_creditos(creditos)
        self.set_cupo_maximo(cupo_maximo)
        self.__docente = None
        if docente is not None:
            self.asignar_docente(docente)

    def get_codigo(self):
        return self.__codigo

    def set_codigo(self, codigo):
        if not codigo or not codigo.strip():
            raise ValueError("El código del curso no puede estar vacío")
        self.__codigo = codigo

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del curso no puede estar vacío")
        self.__nombre = nombre

    def get_creditos(self):
        return self.__creditos

    def set_creditos(self, creditos):
        if not isinstance(creditos, int) or creditos <= 0:
            raise ValueError("Los créditos deben ser un entero positivo")
        self.__creditos = creditos

    def get_cupo_maximo(self):
        return self.__cupo_maximo

    def set_cupo_maximo(self, cupo_maximo):
        if not isinstance(cupo_maximo, int) or cupo_maximo <= 0:
            raise ValueError("El cupo máximo debe ser un entero positivo")
        self.__cupo_maximo = cupo_maximo

    def get_docente(self):
        return self.__docente

    def asignar_docente(self, docente):
        self.__docente = docente
        docente.agregar_curso(self)  # mantiene la lista del docente al día

    def mostrar_info(self):
        docente = self.__docente.get_nombre() if self.__docente else "Sin docente"
        return (
            f"Curso: {self.__nombre} | Créditos: {self.__creditos} | "
            f"Cupo: {self.__cupo_maximo} | Docente: {docente}"
        )
