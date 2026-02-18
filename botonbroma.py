import tkinter as tk
import random

root = tk.Tk()
root.title("Haz click si puedes")
root.geometry("400x300")

def mover_boton(event):
   x = random.randint(0, 300)
   y = random.randint(0, 200)
   button.place(x=x, y=y)

button = tk.Button(root, text="!haz click aqui!")
button.place(x=150, y=120)

button.bind("<Enter>", mover_boton)

root.mainloop()
