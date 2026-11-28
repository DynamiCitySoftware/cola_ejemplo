from cola_ejemplo.modelos import Trabajo, Estado
import sqlite3


class AdministradorDeBaseDeDatos:
    def __init__(self, ruta_a_db= "cola_ejemplo_db"):
        self._ruta_a_db = ruta_a_db
        self._conexion = sqlite3.connect(self._ruta_a_db)
    

    def conectar(self):
        if self._conexion is None:
            self._conexion = sqlite3.connect(self._ruta_a_db)
        return self._conexion

    
    def crear_tabla_trabajos(self):
        sentencia_sql = """
        CREATE TABLE IF NOT EXISTS trabajos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            estado TEXT NOT NULL
        );
        """

        conexion = self.conectar()
        with conexion:
            conexion.execute(sentencia_sql)
        

    def guardar(self, nombre: str) -> Trabajo:
        conexion = self.conectar()
        sentencia_sql = "INSERT INTO trabajos (nombre, estado) VALUES (?, ?)"

        cur = conexion.execute(
            sentencia_sql,
            (nombre, Estado.PENDIENTE.value),
        )

        conexion.commit()
        nuevo_id = cur.lastrowid
        return Trabajo(id=nuevo_id, nombre=nombre, estado=Estado.PENDIENTE)


    def leer_todo(self):
        sentencia_sql = "SELECT * FROM trabajos"
        conexion = self.conectar()
        resultados = conexion.execute(sentencia_sql)
        return resultados