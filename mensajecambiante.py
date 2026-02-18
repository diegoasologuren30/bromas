import tkinter as tk
import random

root =  tk.Tk()
root.title("Sistema comprometido")
root.geometry("500x200")
root.configure(bg="black")

mensajes = [
    "Accediendo al sistema...",
    "Descargando archivos...",
    "Enviando datos...",
    "Accesso root concedido...",
    "ERROR 0XAF43..."
]

label = tk.Label(root, text="", fg="lime", bg="black", font=("Corier", 16))
label.pack(expand=True)

def actualizar():
    label.config(text=random.choice(mensajes))
    root.after(500, actualizar)

actualizar()
root.mainloop()
