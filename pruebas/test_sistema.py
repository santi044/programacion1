"""Pruebas unitarias del SGA. Ejecutar desde la raíz: pytest pruebas/ -v"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from modelos.calificacion import Calificacion
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula
from modelos.persona import Persona


def crear_estudiante():
    return Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01")


def crear_docente():
    return Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO")


def test_estudiante_valido():
    est = crear_estudiante()
    assert est.get_nombre() == "Ana Ruiz"
    assert est.get_codigo() == "ING-SIS-01"


def test_persona_es_abstracta():
    with pytest.raises(TypeError):
        Persona("1", "Ana", "ana@correo.com")  # pylint: disable=abstract-class-instantiated


def test_nombre_vacio_lanza_error():
    with pytest.raises(ValueError):
        Estudiante("EST002", "   ", "ana@correo.com", "ING-SIS-02")


def test_email_invalido_lanza_error():
    with pytest.raises(ValueError):
        Docente("DOC002", "Dr. Perez", "correo-sin-arroba", "BD")


@pytest.mark.parametrize("nota", [6.0, -0.1])
def test_calificacion_invalida(nota):
    with pytest.raises(ValueError):
        Calificacion("Parcial", nota)


def test_promedio_correcto():
    mat = Matricula(crear_estudiante(), "IS-101")
    mat.agregar_calificacion("Parcial", 4.0)
    mat.agregar_calificacion("Final", 5.0)
    assert mat.promedio() == 4.5


def test_composicion_matricula_crea_calificaciones():
    mat = Matricula(crear_estudiante(), "IS-101")
    mat.agregar_calificacion("Taller", 3.5)
    notas = mat.get_calificaciones()
    assert len(notas) == 1
    assert isinstance(notas[0], Calificacion)


def test_mostrar_info_polimorfismo():
    assert crear_estudiante().mostrar_info() != crear_docente().mostrar_info()


def test_asociacion_curso_docente():
    doc = crear_docente()
    curso = Curso("IS-101", "Programación I", 3, 30)
    assert curso.get_docente() is None  # el curso existe sin docente
    curso.asignar_docente(doc)
    assert curso.get_docente() is doc
    assert curso in doc.get_cursos()


def test_promedio_estudiante_fuera_de_rango():
    with pytest.raises(ValueError):
        crear_estudiante().set_promedio(5.5)