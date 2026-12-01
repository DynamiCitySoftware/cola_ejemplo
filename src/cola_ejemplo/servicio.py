from cola_ejemplo.modelos import Trabajo, Estado
from cola_ejemplo.repo_sqlite import RepoSqlite

class TrabajoNoExiste(ValueError):
    '''Regla que impide trabajar sobre un trabajo que no pudo obtenerse'''


class TransicionInvalida(ValueError):
    '''Regla que impide cambios de estado incompatibles'''


class Servicio:
    def __init__(self, repo: RepoSqlite):
        self.repo: RepoSqlite = repo


    def encolar(self, nombre: str):
        trabajo = self.repo.crear(nombre)
        return trabajo
        

    def iniciar(self, id_trabajo: int):
        trabajo = self._exigir(id_trabajo)

        if trabajo.estado != Estado.PENDIENTE:
            raise TransicionInvalida

        trabajo = Trabajo(id_trabajo, trabajo.nombre, Estado.EN_CURSO)
             
        self.repo.guardar(trabajo)
        return trabajo


    def terminar(self, id_trabajo: int):
        trabajo = self._exigir(id_trabajo)

        if trabajo.estado != Estado.EN_CURSO:
            raise TransicionInvalida

        trabajo = Trabajo(id_trabajo, trabajo.nombre, Estado.TERMINADO)
        self.repo.guardar(trabajo)
        return trabajo
    

    def _exigir(self, id_trabajo: int):
        trabajo = self.repo.obtener_trabajo_por_id(id_trabajo)

        if not trabajo:
            raise TrabajoNoExiste

        return trabajo
