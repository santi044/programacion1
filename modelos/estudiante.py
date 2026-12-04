from modelos.persona import Persona


class Estudiante(Persona):
    def __init__(
        self, identificacion, nombre, email, codigo, programa="", promedio=0.0
    ):
        super().__init__(identificacion, nombre, email)
        self.set_codigo(codigo)
        self.set_programa(programa)
        self.set_promedio(promedio)

    def get_codigo(self):
        return self.__codigo

    def set_codigo(self, codigo):
        if not codigo or not codigo.strip():
            raise ValueError("El código no puede estar vacío")
        self.__codigo = codigo

    def get_programa(self):
        return self.__programa

    def set_programa(self, programa):
        self.__programa = programa or ""

    def get_promedio(self):
        return self.__promedio

    def set_promedio(self, promedio):
        if not 0.0 <= promedio <= 5.0:
            raise ValueError("El promedio debe estar entre 0.0 y 5.0")
        self.__promedio = float(promedio)

    def mostrar_info(self):
        return (
            f"Estudiante: {self.get_nombre()} | {self.__codigo} | "
            f"{self.__programa} | Promedio: {self.__promedio:.1f}"
        )
