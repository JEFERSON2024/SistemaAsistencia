import sqlite3
from datetime import datetime

def registrar_asistencia(empleado_id, turno_id):
    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()
    fecha = datetime.now().strftime("%Y-%m-%d")
    hora = datetime.now().strftime("%H:%M:%S")
    cursor.execute("INSERT INTO Asistencias (empleado_id, turno_id, fecha, hora) VALUES (?, ?, ?, ?)", 
                   (empleado_id, turno_id, fecha, hora))
    conexion.commit()
    conexion.close()

def obtener_asistencias():
    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT A.id, E.nombre, T.descripcion, A.fecha, A.hora 
        FROM Asistencias A
        JOIN Empleados E ON A.empleado_id = E.id
        JOIN Turnos T ON A.turno_id = T.id
        ORDER BY A.fecha DESC
    """)
    datos = cursor.fetchall()
    conexion.close()
    return datos
