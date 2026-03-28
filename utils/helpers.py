from datetime import datetime
import calendar

def mostrar_calendario(anio, mes):
    print(calendar.month(anio, mes))

def formatear_fecha(fecha):
    return datetime.strptime(fecha, "%Y-%m-%d")