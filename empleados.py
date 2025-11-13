import sqlite3
from database import conectar

def agregar_empleado(nombre, cedula):
    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO Empleados (nombre, cedula) VALUES (?, ?)", (nombre, cedula))
    conexion.commit()
    conexion.close()

def obtener_empleados():
    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM Empleados")
    datos = cursor.fetchall()
    conexion.close()
    return datos
