
import sqlite3
import tkinter as tk
from tkinter import messagebox



conexion = sqlite3.connect("fundigame.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS juegos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    genero TEXT NOT NULL,
    precio REAL NOT NULL
)
""")

conexion.commit()



def agregar_juego():
    nombre = entry_nombre.get()
    genero = entry_genero.get()
    precio = entry_precio.get()

    if not nombre or not genero or not precio:
        messagebox.showerror(
            "Error",
            "Complete todos los campos"
        )
        return

    try:
        precio = float(precio)

        cursor.execute(
            """
            INSERT INTO juegos(nombre, genero, precio)
            VALUES (?, ?, ?)
            """,
            (nombre, genero, precio)
        )

        conexion.commit()

        messagebox.showinfo(
            "Éxito",
            "Juego agregado correctamente"
        )

        entry_nombre.delete(0, tk.END)
        entry_genero.delete(0, tk.END)
        entry_precio.delete(0, tk.END)

        mostrar_juegos()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Precio inválido"
        )


def mostrar_juegos():

    lista_juegos.delete(0, tk.END)

    cursor.execute("SELECT * FROM juegos")

    juegos = cursor.fetchall()

    for juego in juegos:
        lista_juegos.insert(
            tk.END,
            f"{juego[0]} - {juego[1]} | "
            f"{juego[2]} | "
            f"${juego[3]:,.0f}"
        )




ventana = tk.Tk()
ventana.title("FundiGame")
ventana.geometry("700x500")
ventana.config(bg="#202020")

titulo = tk.Label(
    ventana,
    text="FundiGame",
    font=("Arial", 20, "bold"),
    bg="#202020",
    fg="white"
)
titulo.pack(pady=10)

# Nombre
tk.Label(
    ventana,
    text="Nombre",
    bg="#202020",
    fg="white"
).pack()

entry_nombre = tk.Entry(ventana, width=40)
entry_nombre.pack()

# Género
tk.Label(
    ventana,
    text="Género",
    bg="#202020",
    fg="white"
).pack()

entry_genero = tk.Entry(ventana, width=40)
entry_genero.pack()

# Precio
tk.Label(
    ventana,
    text="Precio",
    bg="#202020",
    fg="white"
).pack()

entry_precio = tk.Entry(ventana, width=40)
entry_precio.pack()

# Botón
btn_agregar = tk.Button(
    ventana,
    text="Agregar Juego",
    command=agregar_juego,
    bg="#4CAF50",
    fg="white",
    width=20
)

btn_agregar.pack(pady=10)

# Lista
lista_juegos = tk.Listbox(
    ventana,
    width=80,
    height=15
)

lista_juegos.pack(pady=10)

mostrar_juegos()

ventana.mainloop()

conexion.close()
