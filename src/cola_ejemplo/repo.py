from cola_ejemplo.modelos import Trabajo, Estado
import uuid

class RepoMemoria:
    """Su función es guardar Trabajos en memoria, sin saber de reglas."""

    def __init__(self) -> None:
        self._por_id: dict[int, Trabajo] = {}
    
    def crear(self, nombre: str):
        id_trabajo = uuid.uuid4()
        return Trabajo(id_trabajo, nombre, Estado.PENDIENTE)

    def guardar(self, trabajo: Trabajo) -> None:
        self._por_id[trabajo.id] = trabajo

    def obtener_por_id(self, id_trabajo: int) -> Trabajo | None:
        return self._por_id.get(id_trabajo)

    def listar(self) -> list[Trabajo]:
        return list(self._por_id.values())

