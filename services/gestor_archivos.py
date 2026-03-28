import pickle
import os

class GestorArchivos:

    @staticmethod
    def guardar_binario(nombre_archivo, datos):
        with open(nombre_archivo, "wb") as f:
            pickle.dump(datos, f)

    @staticmethod
    def cargar_binario(nombre_archivo):
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "rb") as f:
                return pickle.load(f)
        return []

    @staticmethod
    def guardar_texto(nombre_archivo, tareas):
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            for t in tareas:
                f.write(f"{t.titulo}|{t.estado}|{t.usuario.nombre}\n")