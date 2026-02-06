import tkinter as tk
from servicios.gestor_tareas import GestorTareas

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("To Do App")
        self.geometry("900x600")

        self.gestor = GestorTareas()

        self.frame_superior = tk.Frame(self)
        self.frame_superior.pack(pady=10)

        self.texto = tk.Label(self.frame_superior, text="Agregue una tarea aquí")
        self.texto.pack(side="top")

        self.asignarTarea = tk.Entry(self.frame_superior, width=30)
        self.asignarTarea.pack(padx=5, pady=10)

        self.texto = tk.Label(self.frame_superior, text="Agregue una fecha aquí(opcional)")
        self.texto.pack(padx=5, pady=10)

        self.agregar_fecha = tk.Entry(self.frame_superior, width=30)
        self.agregar_fecha.pack()

        self.confirmar = tk.Button(self.frame_superior, text="confirmar", command=self.agregar)
        self.confirmar.pack(pady=15)

        self.textoT = tk.Label(self, text="Lista de Tareas")
        self.textoT.pack(pady=10)

        self.listbox = tk.Listbox(self, width=50, bg="lightgray")
        self.listbox.pack(pady=10)

        self.btn_hecha = tk.Button(self, text="Marcar como hecha", command=self.marcar)
        self.btn_hecha.pack(pady=5)

        self.btn_editar = tk.Button(self, text="Editar tarea", command=self.editar)
        self.btn_editar.pack(pady=5)

        self.btn_borrar = tk.Button(self, text="Eliminar Tarea", command=self.eliminar)
        self.btn_borrar.pack(pady=5)

        self.actualizar()

    def actualizar(self):
        self.listbox.delete(0, tk.END)
        for t in self.gestor.tareas:
            estado = "✔" if t.hecha else "✗"
            fecha = f" ({t.fecha})" if t.fecha else ""
            self.listbox.insert(tk.END, f"{estado} {t.texto}{fecha}")

    def agregar(self):
        texto = self.asignarTarea.get()
        fecha = self.agregar_fecha.get()
        if texto:
            self.gestor.agregar(texto, fecha)
            self.asignarTarea.delete(0, tk.END)
            self.agregar_fecha.delete(0, tk.END)
            self.actualizar()
    def editar(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        
        ventana = tk.Toplevel(self)
        ventana.title("Editar Tarea")
        ventana.geometry("500x200")
        index = sel[0]

        texto = tk.Label(ventana, text="Edita la tarea :")
        texto.pack()
        editar_t = tk.Entry(ventana)
        editar_t.pack()
        editar_t.insert(0, self.gestor.tareas[index].texto)

        fecha = tk.Label(ventana, text="Edita la fecha :") 
        fecha.pack() 
        editar_f = tk.Entry(ventana)
        editar_f.pack()
        editar_f.insert(0, self.gestor.tareas[index].fecha or "")

        def guardar():
            nuevo_texto = editar_t.get()
            nueva_fecha = editar_f.get()
            
            if nuevo_texto:
                self.gestor.editar(sel[0], nuevo_texto, nueva_fecha)
                self.actualizar()
                ventana.destroy()

        btn_guardar = tk.Button(ventana, text="Guardar", command=guardar)
        btn_guardar.pack()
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