import tkinter as tk
import random

root = tk.Tk()
root.withdraw()


def crear_ventanas():
    ventana = tk.Toplevel()
    ventana.title("Ups")
    ventana.geometry(f"200x100+{random.randint(0,800)}+{random.randint(0, 500)}")
    tk.Label(ventana, text="No me cierres :3").pack()
    ventana.after(500, crear_ventanas)

crear_ventanas()
root.mainloop()
