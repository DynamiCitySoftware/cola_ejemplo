from cola_ejemplo.repo_sqlite import RepoSqlite
from cola_ejemplo.servicio import Servicio


repo = RepoSqlite()
servicio = Servicio(repo)

t_1 = servicio.encolar("limado")
t_2 = servicio.encolar("torneado")
t_3 = servicio.encolar("ensamblado")

print(repo.leer_todo())

servicio.iniciar(t_1.id)

print(repo.leer_todo())

servicio.terminar(t_1.id)

print(repo.leer_todo())
