import tkinter as tk
from tkinter import ttk, messagebox
from database import conectar
from empleados import agregar_empleado, obtener_empleados
from turnos import agregar_turno, obtener_turnos
from asistencias import registrar_asistencia, obtener_asistencias

conectar()

ventana = tk.Tk()
ventana.title("Sistema de Control de Asistencia de Empleados")
ventana.geometry("700x500")

tabs = ttk.Notebook(ventana)
tabs.pack(fill="both", expand=True)

tab_empleados = ttk.Frame(tabs)
tabs.add(tab_empleados, text="Empleados")

tk.Label(tab_empleados, text="Nombre:").pack()
nombre_entry = tk.Entry(tab_empleados)
nombre_entry.pack()

tk.Label(tab_empleados, text="Cédula:").pack()
cedula_entry = tk.Entry(tab_empleados)
cedula_entry.pack()

def guardar_empleado():
    nombre = nombre_entry.get()
    cedula = cedula_entry.get()
    if nombre and cedula:
        try:
            agregar_empleado(nombre, cedula)
            messagebox.showinfo("Éxito", "Empleado agregado correctamente.")
            nombre_entry.delete(0, tk.END)
            cedula_entry.delete(0, tk.END)
            actualizar_tablas()
        except:
            messagebox.showerror("Error", "La cédula ya existe o hay un problema.")
    else:
        messagebox.showwarning("Atención", "Complete todos los campos.")

tk.Button(tab_empleados, text="Guardar Empleado", command=guardar_empleado).pack()

tab_turnos = ttk.Frame(tabs)
tabs.add(tab_turnos, text="Turnos")

tk.Label(tab_turnos, text="Descripción:").pack()
desc_entry = tk.Entry(tab_turnos)
desc_entry.pack()

tk.Label(tab_turnos, text="Hora Entrada (HH:MM):").pack()
entrada_entry = tk.Entry(tab_turnos)
entrada_entry.pack()

tk.Label(tab_turnos, text="Hora Salida (HH:MM):").pack()
salida_entry = tk.Entry(tab_turnos)
salida_entry.pack()

def guardar_turno():
    desc = desc_entry.get()
    entrada = entrada_entry.get()
    salida = salida_entry.get()
    if desc and entrada and salida:
        agregar_turno(desc, entrada, salida)
        messagebox.showinfo("Éxito", "Turno guardado correctamente.")
        desc_entry.delete(0, tk.END)
        entrada_entry.delete(0, tk.END)
        salida_entry.delete(0, tk.END)
        actualizar_tablas()
    else:
        messagebox.showwarning("Atención", "Complete todos los campos.")

tk.Button(tab_turnos, text="Guardar Turno", command=guardar_turno).pack()

tab_asistencias = ttk.Frame(tabs)
tabs.add(tab_asistencias, text="Asistencias")

empleado_cb = ttk.Combobox(tab_asistencias, state="readonly")
empleado_cb.pack()
turno_cb = ttk.Combobox(tab_asistencias, state="readonly")
turno_cb.pack()

def registrar():
    if empleado_cb.get() and turno_cb.get():
        emp_id = empleado_cb.current() + 1
        tur_id = turno_cb.current() + 1
        registrar_asistencia(emp_id, tur_id)
        messagebox.showinfo("Éxito", "Asistencia registrada correctamente.")
        actualizar_tablas()
    else:
        messagebox.showwarning("Atención", "Seleccione empleado y turno.")

tk.Button(tab_asistencias, text="Registrar Asistencia", command=registrar).pack()

tabla = ttk.Treeview(tab_asistencias, columns=("Empleado", "Turno", "Fecha", "Hora"), show="headings")
tabla.heading("Empleado", text="Empleado")
tabla.heading("Turno", text="Turno")
tabla.heading("Fecha", text="Fecha")
tabla.heading("Hora", text="Hora")
tabla.pack(fill="both", expand=True)

def actualizar_tablas():
    empleados = [e[1] for e in obtener_empleados()]
    turnos = [t[1] for t in obtener_turnos()]
    empleado_cb["values"] = empleados
    turno_cb["values"] = turnos

    for row in tabla.get_children():
        tabla.delete(row)
    for a in obtener_asistencias():
        tabla.insert("", tk.END, values=(a[1], a[2], a[3], a[4]))

actualizar_tablas()

ventana.mainloop()
