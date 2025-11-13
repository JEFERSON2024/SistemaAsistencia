import sqlite3
from database import conectar

def agregar_turno(descripcion, hora_entrada, hora_salida):
    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO Turnos (descripcion, hora_entrada, hora_salida) VALUES (?, ?, ?)", 
                   (descripcion, hora_entrada, hora_salida))
    conexion.commit()
    conexion.close()

def obtener_turnos():
    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM Turnos")
    datos = cursor.fetchall()
    conexion.close()
    return datos
