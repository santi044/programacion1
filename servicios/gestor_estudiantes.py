from database.conexion import obtener_conexion


class GestorEstudiantes:

    def agregar_estudiante(self, estudiante):

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        INSERT INTO estudiantes
        (
            identificacion,
            nombre,
            email,
            codigo,
            programa,
            promedio
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        valores = (
            estudiante.get_identificacion(),
            estudiante.get_nombre(),
            estudiante.get_email(),
            estudiante.get_codigo(),
            estudiante.get_programa(),
            estudiante.get_promedio()
        )

        cursor.execute(sql, valores)

        conexion.commit()

        cursor.close()
        conexion.close()

        print("✅ Estudiante guardado")
    def listar_estudiantes(self):

     conexion = obtener_conexion()
     cursor = conexion.cursor()

     sql = """
        SELECT
        identificacion,
        nombre,
        email,
        codigo,
        programa,
        promedio
     FROM estudiantes
     """

     cursor.execute(sql)

     estudiantes = cursor.fetchall()

     cursor.close()
     conexion.close()

     return estudiantes
    def buscar_estudiante(self, codigo):

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        SELECT *
        FROM estudiantes
        WHERE codigo = %s
        """

        cursor.execute(sql, (codigo, ))

        estudiante = cursor.fetchone()

        cursor.close()
        conexion.close()

        return estudiante
    def actualizar_promedio(
        self,
        codigo,
        nuevo_promedio
    ):

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        UPDATE estudiantes
        SET promedio = %s
        WHERE codigo = %s
        """

        cursor.execute(
            sql,
            (nuevo_promedio, codigo)
        )

        conexion.commit()

        cursor.close()
        conexion.close()

        print("✅ Promedio actualizado")