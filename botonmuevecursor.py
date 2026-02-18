import tkinter as tk
import random

def vibrar():
  x = random.randint(0,20)
  y = random.randint(0,20)
  ventana.geometry(f"+{x}+{y}")
  ventana.after(50, vibrar)

ventana = tk.Tk()
ventana.title("error del sistema")
ventana.geometry("300x150")

tk.Label(ventana, text="Error critico detectado..").pack(pady=40)

vibrar()
ventana.mainloop()
