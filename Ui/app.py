import tkinter as tk
from servicios.gestor_tareas import GestorTareas

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("To Do App")
        self.geometry("400x400")

        self.gestor = GestorTareas()

        self.entry_tarea = tk.Entry(self)
        self.entry_tarea.pack()

        self.entry_fecha = tk.Entry(self)
        self.entry_fecha.pack()

        self.listbox = tk.Listbox(self)
        self.listbox.pack(expand=True, fill="both")

        tk.Button(self, text="Agregar", command=self.agregar).pack()
        tk.Button(self, text="Hecha", command=self.marcar).pack()
        tk.Button(self, text="Eliminar", command=self.eliminar).pack()

        self.actualizar()

    def actualizar(self):
        self.listbox.delete(0, tk.END)
        for t in self.gestor.tareas:
            estado = "✔" if t.hecha else "✗"
            fecha = f" ({t.fecha})" if t.fecha else ""
            self.listbox.insert(tk.END, f"{estado} {t.texto}{fecha}")

    def agregar(self):
        texto = self.entry_tarea.get()
        fecha = self.entry_fecha.get() or None
        if texto:
            self.gestor.agregar(texto, fecha)
            self.entry_tarea.delete(0, tk.END)
            self.entry_fecha.delete(0, tk.END)
            self.actualizar()

    def marcar(self):
        sel = self.listbox.curselection()
        if sel:
            self.gestor.marcar_hecha(sel[0])
            self.actualizar()

    def eliminar(self):
        sel = self.listbox.curselection()
        if sel:
            self.gestor.eliminar(sel[0])
            self.actualizar()