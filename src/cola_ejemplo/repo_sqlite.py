from cola_ejemplo.modelos import Trabajo, Estado
import sqlite3


class RepoSqlite:
    def __init__(self, ruta_a_db= ":memory:"):
        self._ruta_a_db = ruta_a_db
        self._conexion = sqlite3.connect(self._ruta_a_db)
        self.crear_tabla_trabajos()
    

    def str_a_estado(str_estado):
        if str_estado == "pendiente":
            return Estado.PENDIENTE
        elif str_estado == "en_curso":
            return Estado.EN_CURSO
        elif str_estado == "terminado":
            return Estado.TERMINADO
        

    
    def crear_tabla_trabajos(self):
        sentencia_sql = """
        CREATE TABLE IF NOT EXISTS trabajos (
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            estado TEXT NOT NULL
        );
        """

        self._conexion.execute(sentencia_sql)
        

    def crear(self, nombre: str) -> Trabajo:
        sentencia_sql = "INSERT INTO trabajos (nombre, estado) VALUES (?, ?)"

        cursor = self._conexion.execute(
            sentencia_sql,
            (nombre, Estado.PENDIENTE.value),
        )

        self._conexion.commit()
        nuevo_id = cursor.lastrowid
        return Trabajo(id=nuevo_id, nombre=nombre, estado=Estado.PENDIENTE)


    def guardar(self, trabajo: Trabajo):
        sentencia_sql = "UPDATE trabajos SET nombre = ?, estado = ? WHERE id = ?"

        self._conexion.execute(
            sentencia_sql,
            (trabajo.nombre, trabajo.estado.value, trabajo.id),
        )

        self._conexion.commit()
        return trabajo


    def leer_todo(self) -> list[Trabajo]:
        sentencia_sql = "SELECT id, nombre, estado FROM trabajos"
        cursor = self._conexion.execute(sentencia_sql)
        resultados = cursor.fetchall()
        trabajos = list()

        for resultado in resultados:
            trabajo = Trabajo(resultado[0], resultado[1], resultado[2])
            trabajos.append(trabajo)

        return trabajos