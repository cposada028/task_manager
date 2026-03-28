from tabulate import tabulate
from datetime import datetime
import calendar


class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.usuarios = []

    # =========================
    # 👤 GESTIÓN DE USUARIOS
    # =========================
    def agregar_usuario(self, usuario):
        if usuario not in self.usuarios:
            self.usuarios.append(usuario)
            print("✅ Usuario agregado.")
        else:
            print("⚠️ El usuario ya existe.")

    def listar_usuarios(self):
        if not self.usuarios:
            print("⚠️ No hay usuarios registrados.")
            return

        print("\n===== USUARIOS =====")
        for i, u in enumerate(self.usuarios):
            print(f"{i}. {u}")

    # =========================
    # 📝 GESTIÓN DE TAREAS
    # =========================
    def crear_tarea(self, tarea):
        self.tareas.append(tarea)
        print("✅ Tarea creada correctamente.")

    def listar_tareas(self):
        if not self.tareas:
            print("⚠️ No hay tareas registradas.")
            return

        print("\n===== LISTA DE TAREAS =====")
        for i, t in enumerate(self.tareas):
            print(f"{i}. {t}")

    # =========================
    # 🔍 FILTROS
    # =========================
    def filtrar_por_estado(self, estado):
        return [t for t in self.tareas if t.estado.lower() == estado.lower()]

    def filtrar_por_usuario(self, usuario):
        return [t for t in self.tareas if t.usuario == usuario]

    def filtrar_por_fecha_limite(self, fecha):
        return [t for t in self.tareas if str(t.fecha_limite.date()) == fecha]

    # =========================
    # ⚡ GENERADOR
    # =========================
    def tareas_vencidas(self):
        return (t for t in self.tareas if t.dias_restantes() < 0)

    # =========================
    # 📊 REPORTE GENERAL CON SEMÁFORO
    # =========================
    def resumen_general(self):
        if not self.tareas:
            print("⚠️ No hay tareas registradas.")
            return

        print("\n===== REPORTE GENERAL (SEMÁFORO DE TAREAS) =====\n")

        tabla = []
        hoy = datetime.now()

        for t in self.tareas:
            dias = t.dias_restantes()

            # 🚦 Lógica de semáforo
            if dias > 5:
                prioridad = "🟢 Verde"
            elif 2 <= dias <= 5:
                prioridad = "🟡 Amarillo"
            else:
                prioridad = "🔴 Rojo"

            tabla.append([
                t.titulo,
                t.usuario.nombre,
                t.estado,
                t.fecha_creacion.strftime("%Y-%m-%d"),
                t.fecha_limite.strftime("%Y-%m-%d"),
                dias,
                prioridad
            ])

        print(tabulate(
            tabla,
            headers=[
                "Tarea",
                "Responsable",
                "Estado",
                "Creación",
                "Fecha Límite",
                "Días Restantes",
                "Prioridad"
            ],
            tablefmt="fancy_grid"
        ))

        # =========================
        # 📅 CALENDARIO DEL MES
        # =========================
        print("\n===== CALENDARIO DEL MES =====\n")
        print(calendar.month(hoy.year, hoy.month))

        # =========================
        # 📈 RESUMEN NUMÉRICO
        # =========================
        pendientes = len(self.filtrar_por_estado("Pendiente"))
        en_progreso = len(self.filtrar_por_estado("En Progreso"))
        completadas = len(self.filtrar_por_estado("Completada"))

        print("\n===== RESUMEN =====")
        print(f"Pendientes: {pendientes}")
        print(f"En progreso: {en_progreso}")
        print(f"Completadas: {completadas}")
        print(f"Total de tareas: {len(self.tareas)}")

    # =========================
    # 📊 REPORTE DE LISTAS
    # =========================
    def reporte_tareas(self, lista_tareas):
        if not lista_tareas:
            print("⚠️ No hay tareas para mostrar.")
            return

        tabla = []

        for t in lista_tareas:
            tabla.append([
                t.titulo,
                t.estado,
                t.usuario.nombre,
                t.fecha_creacion.strftime("%Y-%m-%d"),
                t.fecha_limite.strftime("%Y-%m-%d"),
                t.dias_restantes()
            ])

        print("\n===== REPORTE DE TAREAS =====")
        print(tabulate(
            tabla,
            headers=["Título", "Estado", "Usuario", "Creación", "Fecha Límite", "Días Restantes"],
            tablefmt="grid"
        ))

    # =========================
    # 🔄 MODIFICACIONES
    # =========================
    def cambiar_estado_tarea(self, indice, nuevo_estado):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].cambiar_estado(nuevo_estado)
            print("✅ Estado actualizado.")
        else:
            print("⚠️ Índice inválido.")

    def eliminar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            tarea = self.tareas.pop(indice)
            print(f"🗑️ Tarea '{tarea.titulo}' eliminada.")
        else:
            print("⚠️ Índice inválido.")