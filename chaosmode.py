import tkinter as tk
import random

ventana = tk.Tk()
ventana.title(" SISTEMA COMPROMETIDO ")
ventana.geometry("600x400")
ventana.configure(bg="black")

texto = tk.Text(ventana, bg="black", fg="lime", insertbackground="lime")
texto.pack(fill="both", expand=True)

mensajes = [
    "Accediendo al sistema...",
    "Injectando malware...",
    "Descargando contraseñas...",
    "Acceso a camara concedido...",
    "subiendo datos a servidor externo...",
    "Sistema comprometido al 100%...",
]

def escribir_texto():
    mensaje = random.choice(mensajes)
    texto.insert("end", mensaje + "\n")
    texto.see("end")
    ventana.after(800, escribir_texto)

def vibrar():
    x = random.randint(0, 20)
    y = random.randint(0, 20)
    ventana.geometry(f"+{x}+{y}")
    ventana.after(50, vibrar)

def mover_boton(event):
    x = random.randint(0, 500)
    y = random.randint(0, 350)
    boton.place(x=x, y=y)

boton = tk.Button(ventana, text="DETENER ATAQUE",  bg="red", fg="white")
boton.place(x=250, y=300)
boton.bind("<Enter>", mover_boton)

escribir_texto()
vibrar()

ventana.mainloop()
  
