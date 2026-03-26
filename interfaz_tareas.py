import tkinter as tk
from tkinter import messagebox

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Panel de Tareas")
ventana.geometry("400x400")

# Variable para controlar el tema (claro/oscuro)
tema_claro = True

# Lista donde guardaremos las tareas
tareas = []

# Función para cambiar el tema
def cambiar_tema():
    global tema_claro
    if tema_claro:
        ventana.config(bg="black")
        lista_tareas.config(bg="gray20", fg="white")
        tema_claro = False
    else:
        ventana.config(bg="white")
        lista_tareas.config(bg="white", fg="black")
        tema_claro = True

# Función para agregar una tarea
def agregar_tarea():
    tarea = entrada_tarea.get()
    if tarea != "":
        tareas.append(tarea)
        lista_tareas.insert(tk.END, tarea)
        entrada_tarea.delete(0, tk.END)
    else:
        messagebox.showwarning("Aviso", "Escribe una tarea antes de agregar.")

# Función para eliminar la tarea seleccionada
def eliminar_tarea():
    seleccion = lista_tareas.curselection()
    if seleccion:
        indice = seleccion[0]
        lista_tareas.delete(indice)
        tareas.pop(indice)
    else:
        messagebox.showwarning("Aviso", "Selecciona una tarea para eliminar.")

# Campo de texto para escribir nuevas tareas
entrada_tarea = tk.Entry(ventana, width=30)
entrada_tarea.pack(pady=10)

# Botón para agregar tarea
btn_agregar = tk.Button(ventana, text="➕ Agregar", command=agregar_tarea)
btn_agregar.pack(pady=5)

# Lista donde se mostrarán las tareas
lista_tareas = tk.Listbox(ventana, width=40, height=10)
lista_tareas.pack(pady=10)

# Botón para eliminar tarea
btn_eliminar = tk.Button(ventana, text="🗑️ Eliminar", command=eliminar_tarea)
btn_eliminar.pack(pady=5)

# Botón para cambiar tema
btn_tema = tk.Button(ventana, text="🌞/🌙 Cambiar Tema", command=cambiar_tema)
btn_tema.pack(pady=5)

# Iniciar la aplicación
ventana.mainloop()