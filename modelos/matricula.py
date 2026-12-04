"""Matricula: une Estudiante y Curso y COMPONE sus Calificaciones."""

from modelos.calificacion import Calificacion


class Matricula:
    """Las calificaciones nacen y mueren con la matrícula (composición)."""

    def __init__(self, estudiante, curso):
        self.__estudiante = estudiante
        self.__curso = curso
        self.__calificaciones = []

    def get_estudiante(self):
        return self.__estudiante

    def get_curso(self):
        return self.__curso

    def get_calificaciones(self):
        return list(self.__calificaciones)

    def agregar_calificacion(self, actividad, nota):
        # La matrícula CREA la calificación: eso es la composición.
        self.__calificaciones.append(Calificacion(actividad, nota))

    def promedio(self):
        if not self.__calificaciones:
            return 0.0
        total = sum(c.get_nota() for c in self.__calificaciones)
        return total / len(self.__calificaciones)

    def mostrar_info(self):
        lineas = [
            f"Estudiante: {self.__estudiante.get_nombre()}",
            f"Curso: {self.__curso.get_nombre()}",
            "Calificaciones:",
        ]
        lineas += [f"  - {c.mostrar_info()}" for c in self.__calificaciones]
        lineas.append(f"Promedio: {self.promedio():.2f}")
        return "\n".join(lineas)
