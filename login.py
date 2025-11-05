# Autoria: Mario Tapiero Sogamoso
# Programa: Ingenieria de sistemas
# Semestre: 5

import tkinter as tk
from tkinter import messagebox
import subprocess

def verificar_contraseña():
    contraseña = entrada_contraseña.get()
    if contraseña == "unad":
        ventana.destroy()
        subprocess.run(["python", "index.py"])
    else:
        messagebox.showerror("Error", "Contraseña incorrecta")

def mostrar_acerca_de():
    messagebox.showinfo(
        "Acerca de",
        "EPS Salvando Vidas\nDesarrollo de Aplicación - Python Tkinter\n"
        "Estudiante: MARIO ANDERSON TAPIERO SOGAMOSO\nGrupo colaborativo: 301305_56"
    )

# Crear ventana de login
ventana = tk.Tk()
ventana.title("Login - Salvando Vidas")
ventana.geometry("350x180")

# Menú superior con solo "Acerca de"
menu_bar = tk.Menu(ventana)
menu_bar.add_command(label="Acerca de", command=mostrar_acerca_de)
ventana.config(menu=menu_bar)

# Campo de contraseña
tk.Label(ventana, text="Contraseña:").pack(pady=10)
entrada_contraseña = tk.Entry(ventana, show="*")
entrada_contraseña.pack(pady=5)

# Frame para botones centrados
frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=15)

tk.Button(frame_botones, text="Ingresar", width=12, command=verificar_contraseña).grid(row=0, column=0, padx=10)
tk.Button(frame_botones, text="Salir", width=12, command=ventana.quit).grid(row=0, column=1, padx=10)

ventana.mainloop()