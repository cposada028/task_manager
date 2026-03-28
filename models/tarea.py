from datetime import datetime

class Tarea:
    ESTADOS = ["Pendiente", "En Progreso", "Completada"]

    def __init__(self, titulo, descripcion, fecha_limite, usuario):
        self.titulo = titulo.strip().capitalize()
        self.descripcion = descripcion.strip()
        self.fecha_creacion = datetime.now()
        self.fecha_limite = datetime.strptime(fecha_limite, "%Y-%m-%d")
        self.estado = "Pendiente"
        self.usuario = usuario

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado in self.ESTADOS:
            self.estado = nuevo_estado

    def dias_restantes(self):
        return (self.fecha_limite - datetime.now()).days

    def __str__(self):
        return f"{self.titulo} - {self.estado} - {self.usuario.nombre}"