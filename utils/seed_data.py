from models.usuario import Usuario
from models.tarea import Tarea

def cargar_datos_iniciales(gestor):
    # Crear usuarios
    u1 = Usuario("Carlos Perez", "carlos@mail.com")
    u2 = Usuario("Ana Gomez", "ana@mail.com")
    u3 = Usuario("Luis Torres", "luis@mail.com")

    gestor.agregar_usuario(u1)
    gestor.agregar_usuario(u2)
    gestor.agregar_usuario(u3)

    # Crear tareas
    t1 = Tarea("Backend API", "Crear endpoints", "2026-04-10", u1)
    t2 = Tarea("Frontend UI", "Diseñar interfaz", "2026-04-05", u2)
    t3 = Tarea("Base de datos", "Modelar tablas", "2026-04-01", u3)

    t1.cambiar_estado("En Progreso")
    t2.cambiar_estado("Completada")

    gestor.crear_tarea(t1)
    gestor.crear_tarea(t2)
    gestor.crear_tarea(t3)