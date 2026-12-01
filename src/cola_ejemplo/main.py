from cola_ejemplo.repo_sqlite import RepoSqlite
from cola_ejemplo.servicio import Servicio


repo = RepoSqlite()
servicio = Servicio(repo)

servicio.encolar("limado")
servicio.encolar("torneado")
servicio.encolar("ensamblado")

print(repo.leer_todo())