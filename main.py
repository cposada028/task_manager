from models.usuario import Usuario
from models.tarea import Tarea
from services.gestor_tareas import GestorTareas
from services.gestor_archivos import GestorArchivos
from utils.seed_data import cargar_datos_iniciales


def menu():
    print("\n===== SISTEMA DE GESTIÓN DE TAREAS =====")
    print("1. Agregar usuario")
    print("2. Crear tarea")
    print("3. Ver todas las tareas")
    print("4. Filtrar tareas por estado")
    print("5. Cambiar estado de tarea")
    print("6. Reporte general")
    print("7. Ver tareas vencidas")
    print("8. Guardar y salir")


def main():
    gestor = GestorTareas()

    # =========================
    # 📂 CARGA DE DATOS
    # =========================
    gestor.tareas = GestorArchivos.cargar_binario("tareas.dat")

    # Si no hay datos, cargar datos de prueba
    if not gestor.tareas:
        cargar_datos_iniciales(gestor)

    while True:
        menu()
        opcion = input("Seleccione una opción: ").strip()

        # =========================
        # 👤 AGREGAR USUARIO
        # =========================
        if opcion == "1":
            nombre = input("Nombre: ")
            email = input("Email: ")
            usuario = Usuario(nombre, email)
            gestor.agregar_usuario(usuario)

        # =========================
        # 📝 CREAR TAREA
        # =========================
        elif opcion == "2":
            if not gestor.usuarios:
                print("⚠️ Primero debe crear usuarios.")
                continue

            titulo = input("Título: ")
            descripcion = input("Descripción: ")
            fecha = input("Fecha límite (YYYY-MM-DD): ")

            gestor.listar_usuarios()

            try:
                idx = int(input("Seleccione usuario: "))
                usuario = gestor.usuarios[idx]
            except (ValueError, IndexError):
                print("⚠️ Selección inválida.")
                continue

            tarea = Tarea(titulo, descripcion, fecha, usuario)
            gestor.crear_tarea(tarea)
            print("✅ Tarea creada correctamente.")

        # =========================
        # 📋 VER TODAS LAS TAREAS
        # =========================
        elif opcion == "3":
            gestor.reporte_tareas(gestor.tareas)

        # =========================
        # 🔍 FILTRAR POR ESTADO
        # =========================
        elif opcion == "4":
            estado = input("Estado (Pendiente, En Progreso, Completada): ")
            tareas_filtradas = gestor.filtrar_por_estado(estado)
            gestor.reporte_tareas(tareas_filtradas)

        # =========================
        # 🔄 CAMBIAR ESTADO
        # =========================
        elif opcion == "5":
            gestor.listar_tareas()

            try:
                idx = int(input("Seleccione índice de la tarea: "))
                nuevo_estado = input("Nuevo estado: ")
                gestor.cambiar_estado_tarea(idx, nuevo_estado)
            except ValueError:
                print("⚠️ Entrada inválida.")

        # =========================
        # 📊 REPORTE GENERAL
        # =========================
        elif opcion == "6":
            gestor.resumen_general()

        # =========================
        # ⚡ TAREAS VENCIDAS
        # =========================
        elif opcion == "7":
            vencidas = list(gestor.tareas_vencidas())
            gestor.reporte_tareas(vencidas)

        # =========================
        # 💾 GUARDAR Y SALIR
        # =========================
        elif opcion == "8":
            GestorArchivos.guardar_binario("tareas.dat", gestor.tareas)
            print("💾 Datos guardados correctamente. Saliendo...")
            break

        # =========================
        # ❌ OPCIÓN INVÁLIDA
        # =========================
        else:
            print("⚠️ Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()