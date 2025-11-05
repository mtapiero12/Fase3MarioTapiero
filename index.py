# Autoria: Mario Tapiero Sogamoso
# Programa: Ingenieria de sistemas
# Semestre: 5

import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from collections import deque

# Clase principal
class EstructuraDatosUsuario:
    def __init__(self, tipo_id, num_id, nombre, edad, estrato, tipo_atencion, fecha):
        self.tipo_id = tipo_id
        self.num_id = num_id
        self.nombre = nombre
        self.edad = edad
        self.estrato = estrato
        self.tipo_atencion = tipo_atencion
        self.fecha = fecha
        self.valor_copago = self.calcular_copago()

    def calcular_copago(self):
        if self.tipo_atencion == "Medicina General":
            return {1:0, 2:0, 3:10000, 4:15000, 5:20000, 6:30000}[self.estrato]
        else:
            return {1:0, 2:0, 3:0, 4:5000, 5:10000, 6:20000}[self.estrato]

# Estructuras
pila = []
cola = deque()
lista = []

# Funciones
def registrar():
    try:
        tipo_id = combo_tipo_id.get()
        num_id = int(entry_num_id.get())
        nombre = entry_nombre.get()
        edad = int(entry_edad.get())
        estrato = int(combo_estrato.get())
        tipo_atencion = var_tipo_atencion.get()
        fecha = entry_fecha.get()

        if not all([tipo_id, num_id, nombre, edad, estrato, tipo_atencion, fecha]):
            messagebox.showwarning("Campos vacíos", "Por favor complete todos los campos.")
            return

        usuario = EstructuraDatosUsuario(tipo_id, num_id, nombre, edad, estrato, tipo_atencion, fecha)

        estructura = combo_estructura.get()
        if estructura == "Pila":
            pila.append(usuario)
        elif estructura == "Cola":
            cola.append(usuario)
        elif estructura == "Lista":
            if any(u.num_id == num_id for u in lista):
                messagebox.showerror("Duplicado", "Ya existe un usuario con ese número de ID.")
                return
            lista.append(usuario)
        else:
            messagebox.showerror("Error", "Seleccione una estructura de datos")
            return

        entry_copago.config(state="normal")
        entry_copago.delete(0, tk.END)
        entry_copago.insert(0, usuario.valor_copago)
        entry_copago.config(state="readonly")

        # Actualizar tabla automáticamente si coincide con la estructura seleccionada
        if combo_ver_estructura.get() == estructura:
            mostrar_estructura()

        messagebox.showinfo("Éxito", f"Usuario registrado en {estructura}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def limpiar():
    entry_num_id.delete(0, tk.END)
    entry_nombre.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    combo_tipo_id.set("")
    combo_estrato.set("")
    var_tipo_atencion.set("")
    entry_fecha.set_date("")
    entry_copago.config(state="normal")
    entry_copago.delete(0, tk.END)
    entry_copago.config(state="readonly")

def salir():
    ventana.destroy()

def reporte():
    total_pila = sum(u.valor_copago for u in pila)
    total_cola = len(cola)
    promedio_lista = sum(u.edad for u in lista) / len(lista) if lista else 0
    messagebox.showinfo("Reporte", f"Pila: Total copagos ${total_pila}\nCola: Cantidad {total_cola}\nLista: Promedio edad {int(promedio_lista)}")

def eliminar():
    estructura = combo_estructura.get()

    # Confirmación antes de eliminar (Punto 9 corregido)
    confirmar = messagebox.askyesno("Confirmar eliminación", "¿Está seguro de eliminar el registro?")
    if not confirmar:
        return

    if estructura == "Pila" and pila:
        pila.pop()
        messagebox.showinfo("Eliminar", "Último registro eliminado de la Pila")
    elif estructura == "Cola" and cola:
        cola.popleft()
        messagebox.showinfo("Eliminar", "Primer registro eliminado de la Cola")
    elif estructura == "Lista" and lista:
        id_buscado = entry_num_id.get()
        for i, u in enumerate(lista):
            if str(u.num_id) == id_buscado:
                lista.pop(i)
                messagebox.showinfo("Eliminar", f"Registro con ID {id_buscado} eliminado de la Lista")
                break
        else:
            messagebox.showwarning("Eliminar", "No se encontró el ID en la lista.")
    else:
        messagebox.showwarning("Eliminar", "No hay registros o estructura no seleccionada")

    # Actualizar tabla si coincide con la estructura seleccionada
    if combo_ver_estructura.get() == estructura:
        mostrar_estructura()

def mostrar_estructura(event=None):
    seleccion = combo_ver_estructura.get()
    if not seleccion:
        return

    # Limpiar el frame anterior si ya había una tabla
    for widget in frame_tabla.winfo_children():
        widget.destroy()

    # Crear tabla
    columns = ("Tipo ID", "Número ID", "Nombre", "Edad", "Estrato", "Tipo Atención", "Copago", "Fecha")
    tree = ttk.Treeview(frame_tabla, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=100, anchor="center")
    tree.pack(fill="both", expand=True)

    # Scrollbar vertical
    scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    # Escoger la estructura
    if seleccion == "Pila":
        datos = pila
    elif seleccion == "Cola":
        datos = cola
    elif seleccion == "Lista":
        datos = lista
    else:
        datos = []

    # Insertar datos
    for u in datos:
        tree.insert("", "end", values=(u.tipo_id, u.num_id, u.nombre, u.edad, u.estrato, u.tipo_atencion, u.valor_copago, u.fecha))

# Ventana principal
ventana = tk.Tk()
ventana.title("EPS Salvando Vidas – Control de Usuarios")
ventana.geometry("900x700")

# Formulario
frame_form = tk.Frame(ventana, padx=10, pady=10)
frame_form.pack()

tk.Label(frame_form, text="Estructura").grid(row=0, column=0)
combo_estructura = ttk.Combobox(frame_form, values=["Pila", "Cola", "Lista"])
combo_estructura.grid(row=0, column=1)
combo_estructura.set("Pila")  # ← predeterminado

tk.Label(frame_form, text="Tipo ID").grid(row=1, column=0)
combo_tipo_id = ttk.Combobox(frame_form, values=["CC", "CE", "NUIP", "PAS"])
combo_tipo_id.grid(row=1, column=1)

tk.Label(frame_form, text="Número ID").grid(row=2, column=0)
entry_num_id = tk.Entry(frame_form)
entry_num_id.grid(row=2, column=1)

tk.Label(frame_form, text="Nombre").grid(row=3, column=0)
entry_nombre = tk.Entry(frame_form)
entry_nombre.grid(row=3, column=1)

tk.Label(frame_form, text="Edad").grid(row=4, column=0)
entry_edad = tk.Entry(frame_form)
entry_edad.grid(row=4, column=1)

tk.Label(frame_form, text="Estrato").grid(row=5, column=0)
combo_estrato = ttk.Combobox(frame_form, values=[1,2,3,4,5,6])
combo_estrato.grid(row=5, column=1)

tk.Label(frame_form, text="Tipo Atención").grid(row=6, column=0)
var_tipo_atencion = tk.StringVar()
tk.Radiobutton(frame_form, text="Medicina General", variable=var_tipo_atencion, value="Medicina General").grid(row=6, column=1)
tk.Radiobutton(frame_form, text="Examen Laboratorio", variable=var_tipo_atencion, value="Examen Laboratorio").grid(row=6, column=2)

tk.Label(frame_form, text="Valor Copago").grid(row=7, column=0)
entry_copago = tk.Entry(frame_form, state="readonly")
entry_copago.grid(row=7, column=1)

# Fecha Registro (DateEntry + Spinbox)
tk.Label(frame_form, text="Fecha Registro").grid(row=8, column=0)
frame_fecha = tk.Frame(frame_form)
frame_fecha.grid(row=8, column=1, columnspan=2)

entry_fecha = DateEntry(frame_fecha, date_pattern="dd/mm/yyyy", width=12)
entry_fecha.pack(side="left", padx=5)
spin_anio = tk.Spinbox(frame_fecha, from_=2000, to=2100, width=5)
spin_anio.pack(side="left")

def actualizar_fecha():
    dia, mes, _ = entry_fecha.get_date().day, entry_fecha.get_date().month, entry_fecha.get_date().year
    anio = int(spin_anio.get())
    nueva_fecha = f"{dia:02d}/{mes:02d}/{anio}"
    entry_fecha.set_date(nueva_fecha)

spin_anio.config(command=actualizar_fecha)

# Botones principales
frame_botones = tk.Frame(ventana, pady=10)
frame_botones.pack()
tk.Button(frame_botones, text="Registrar", width=15, command=registrar).grid(row=0, column=0, padx=10)
tk.Button(frame_botones, text="Limpiar", width=15, command=limpiar).grid(row=0, column=1, padx=10)

# Sección Datos de usuarios
frame_datos = tk.Frame(ventana, pady=10)
frame_datos.pack()
tk.Label(frame_datos, text="Datos de usuarios").grid(row=0, column=0, sticky="w")
combo_ver_estructura = ttk.Combobox(frame_datos, values=["Pila", "Cola", "Lista"])
combo_ver_estructura.grid(row=1, column=0, pady=5)
combo_ver_estructura.set("Pila")  # ← predeterminado
combo_ver_estructura.bind("<<ComboboxSelected>>", mostrar_estructura)

# Aquí aparecerá la tabla en la misma ventana
frame_tabla = tk.Frame(ventana, pady=10)
frame_tabla.pack(fill="both", expand=True)

# Botones finales
frame_final = tk.Frame(ventana, pady=20)
frame_final.pack()
tk.Button(frame_final, text="Reporte", width=15, command=reporte).grid(row=0, column=0, padx=10)
tk.Button(frame_final, text="Eliminar", width=15, command=eliminar).grid(row=0, column=1, padx=10)
tk.Button(frame_final, text="Salir", width=15, command=salir).grid(row=0, column=2, padx=10)

# Mostrar tabla de "Pila" al iniciar
mostrar_estructura()

ventana.mainloop()
