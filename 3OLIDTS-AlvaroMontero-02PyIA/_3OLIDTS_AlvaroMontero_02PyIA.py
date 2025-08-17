import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# =============================
# Ventana principal
# =============================
ventana = tk.Tk()
ventana.title("Practica 02 Python - Interfaz Mejorada")
ventana.geometry("520x400")
ventana.configure(bg="#2E2E2E")  # Fondo oscuro

# =============================
# Funciones
# =============================
def aceptar():
    nombre = tbNombre.get().strip()
    if nombre:
        messagebox.showinfo("Informacion", f"Hola {nombre}, bienvenido!")
    else:
        messagebox.showwarning("Advertencia", "Por favor ingresa tu nombre.")

def cancelar():
    tbNombre.delete(0, tk.END)

# =============================
# Estilos
# =============================
style = ttk.Style()
style.configure("TLabel", background="#2E2E2E", foreground="white", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
style.map("TButton",
          background=[("active", "#5DADE2")],
          foreground=[("active", "white")])

# =============================
# Widgets
# =============================
lblTitulo = ttk.Label(ventana, text="Formulario de Registro", font=("Segoe UI", 14, "bold"))
lblTitulo.place(x=150, y=40)

lblNombre = ttk.Label(ventana, text="Ingrese Nombre:")
lblNombre.place(x=100, y=120)

tbNombre = ttk.Entry(ventana, width=30, font=("Segoe UI", 11))
tbNombre.place(x=230, y=120)

btnAceptar = ttk.Button(ventana, text="Aceptar", command=aceptar)
btnAceptar.place(x=180, y=200)

btnCancelar = ttk.Button(ventana, text="Cancelar", command=cancelar)
btnCancelar.place(x=280, y=200)

# =============================
# Bucle principal
# =============================
ventana.mainloop()
