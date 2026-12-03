"""Calificacion: parte de una Matricula (composición)."""


class Calificacion:
    """Nota de una actividad, validada entre 0.0 y 5.0."""

    def __init__(self, actividad, nota):
        self.set_actividad(actividad)
        self.set_nota(nota)

    def get_actividad(self):
        return self.__actividad

    def set_actividad(self, actividad):
        if not actividad or not actividad.strip():
            raise ValueError("La actividad no puede estar vacía")
        self.__actividad = actividad

    def get_nota(self):
        return self.__nota

    def set_nota(self, nota):
        if isinstance(nota, bool) or not isinstance(nota, (int, float)):
            raise ValueError("La nota debe ser un número")
        if not 0.0 <= nota <= 5.0:
            raise ValueError("La nota debe estar entre 0.0 y 5.0")
        self.__nota = float(nota)

    def mostrar_info(self):
        return f"{self.__actividad}: {self.__nota:.1f}"
