# SGA — Sistema de Gestión Académica

Proyecto final integrador de **Programación I** · Ingeniería de Sistemas · Universidad Libre, Seccional Pereira · Periodo 1-2026
Docente: Diana Carolina Romero Cárdenas

## Integrantes

- Santiago Fajardo

## Descripción

El SGA es un programa de consola (menú en terminal) que permite registrar y consultar **estudiantes, docentes, cursos y matrículas**, con calificaciones por actividad. Los datos se guardan en **MySQL** (base `sga_universidad`) para que persistan entre ejecuciones.

Está construido con Programación Orientada a Objetos en Python 3:

| Concepto | Dónde se aplica |
|---|---|
| Abstracción | `Persona` es una clase abstracta (no se puede instanciar) |
| Encapsulamiento | Atributos privados con getters y setters que validan (nombre vacío, correo sin `@`, nota fuera de 0.0–5.0) |
| Herencia | `Estudiante` y `Docente` heredan de `Persona` con `super().__init__()` |
| Polimorfismo | `mostrar_info()` se comporta distinto en `Estudiante` y `Docente` |
| Asociación | `Curso` — `Docente` (un docente dicta muchos cursos; el curso puede existir sin docente) |
| Agregación | `GestorEstudiantes` agrupa objetos `Estudiante`; `GestorCursos` agrupa `Curso` y `Matricula` |
| Composición | `Matricula` crea y posee sus `Calificacion` |

El diagrama de clases está en [`diagramas/`](diagramas/).

## Estructura del proyecto

```
sga-universidad-libre/
├── modelos/        # clases del dominio (sin SQL)
├── servicios/      # gestores y repositorios MySQL (patrón repositorio)
├── database/       # script SQL y conexión
├── pruebas/        # pruebas con pytest
├── diagramas/      # diagrama de clases UML
├── main.py         # menú de consola
└── README.md
```

## Requisitos

- Python 3.10 o superior
- MySQL Community Server (y MySQL Workbench o DBeaver para ejecutar el script)
- Librerías: `pip install mysql-connector-python pytest pylint black`

## Instalación y ejecución

1. **Clonar el repositorio**
   ```
   git clone https://github.com/santi044/programacion1.git
   cd programacion1
   ```
2. **Crear la base de datos:** abrir `database/sga_universidad.sql` en MySQL Workbench o DBeaver y ejecutarlo completo.
3. **Configurar la conexión:** copiar `database/config_local.example.py` como `database/config_local.py` y escribir allí el usuario y la contraseña de tu MySQL. Este archivo no se sube a GitHub.
4. **Ejecutar el sistema**
   ```
   python main.py
   ```

## Uso del menú

El menú principal tiene 5 opciones:

1. **Estudiantes:** registrar, listar, buscar y eliminar.
2. **Cursos:** registrar docentes, crear cursos, asignar docente y listar.
3. **Matrículas:** matricular un estudiante (con control de cupo), registrar calificaciones y ver el promedio.
4. **Reportes:** promedio general por estudiante, estudiantes de un curso y cursos de un docente.
5. **Salir**

El sistema valida las entradas y muestra un aviso en lugar de cerrarse cuando hay un error.

### Capturas del sistema
MENU PRINCIPAL
![alt text](image.png) 

ESTUDIANTES
![alt text](image-1.png)

CURSOS
![alt text](image-2.png)

MATRICULAS
![alt text](image-3.png)

REPORTES
![alt text](image-4.png)


## Pruebas y calidad de código

```
python -m pytest pruebas/ -v
python -m pylint modelos servicios main.py database/conexion.py database/consultas.py
```

Las pruebas cubren validaciones, abstracción, polimorfismo, asociación, composición y cálculo de promedios.