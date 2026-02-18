import tkinter as tk

root = tk.Tk()
root.title("No puedes escapar")
root.geometry("300x150")

def evitar_cierre():
    nueva = tk.Toplevel()
    nueva.title("Intento fallido")
    tk.Label(nueva, text="Nice try bro").pack()

root.protocol("WM_DELETE_WINDOW", evitar_cierre)
tk.Label(root, text="Intenta cerrarme noob...").pack(expand=True)
root.mainloop()
