#imports
import tkinter as tk
import os
import json


class To_Do_List(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.tareas = []
        self.master = master
        self.pack()
        self.crear_widgets()
        self.cargar_tareas()

    def crear_widgets(self):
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

        self.confirmar = tk.Button(self.frame_superior, text="confirmar", command=self.agregar_tarea)
        self.confirmar.pack(pady=15)

        self.textoT = tk.Label(self, text="Lista de Tareas")
        self.textoT.pack(pady=10)

        self.listbox = tk.Listbox(self, width=50, bg="lightgray")
        self.listbox.pack(pady=10)

        self.btn_hecha = tk.Button(self, text="Marcar como hecha", command=self.marcar_hecha)
        self.btn_hecha.pack(pady=5)

        self.btn_editar = tk.Button(self, text="Editar tarea", command=self.editar_tarea)
        self.btn_editar.pack(pady=5)

        self.btn_borrar = tk.Button(self, text="Eliminar Tarea", command=self.quitar_tarea)
        self.btn_borrar.pack(pady=5)
    
    def actualizar_listbox(self):
        self.listbox.delete(0, tk.END)
        for i,tarea in enumerate(self.tareas):
            if tarea["hecha"]:
                texto = f"[✔] {tarea['texto']} {tarea["fecha"]}"
                self.listbox.insert(tk.END, texto)
                self.listbox.itemconfig(i, bg="lightgreen")
            else:
                texto = f"[ ] {tarea['texto']} {tarea["fecha"]}"
                self.listbox.insert(tk.END, texto)

    def agregar_tarea(self):
        tarea = self.asignarTarea.get()
        fecha = self.agregar_fecha.get()
        if tarea:
            if fecha:
                self.tareas.append({
                    "texto": tarea,
                    "hecha": False,
                    "fecha": fecha
                })
            else:
                self.tareas.append({
                    "texto": tarea,
                    "hecha": False,
                    "fecha": None
                })
            self.asignarTarea.delete(0, tk.END)
            self.agregar_fecha.delete(0, tk.END)
            self.actualizar_listbox()
            self.guardar_tareas()
    
    def marcar_hecha(self):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            self.tareas[index]["hecha"] = not self.tareas[index]["hecha"]
            self.actualizar_listbox()
            self.guardar_tareas()
    
    def editar_tarea(self):
        selection = self.listbox.curselection()
        if not selection:
            return
        index = selection[0]

        ventana = tk.Toplevel(self.master)
        ventana.title("Editar Tarea")
        ventana.geometry("500x200")

        texto = tk.Label(ventana, text="Edita la tarea :")
        texto.pack()

        editar = tk.Entry(ventana)
        editar.pack()
        editar.insert(0, self.tareas[index]["texto"])

        fecha = tk.Label(ventana, text="Edita la fecha :")
        fecha.pack()

        editar_f = tk.Entry(ventana)
        editar_f.pack()
        editar_f.insert(0, self.tareas[index]["fecha"])

        def guardar():
            nuevo_texto = editar.get()
            nueva_fecha = editar_f.get()
            if nuevo_texto:
                self.tareas[index]["texto"] = nuevo_texto
            if nueva_fecha:
                self.tareas[index]["fecha"] = nueva_fecha

            self.actualizar_listbox()
            self.guardar_tareas()    
            ventana.destroy()

        btn_guardar = tk.Button(ventana, text="Guardar", command=guardar)
        btn_guardar.pack()



    def quitar_tarea(self):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            self.listbox.delete(index)
            self.tareas.pop(index)
            self.guardar_tareas()

    def guardar_tareas(self):
        with open("tareas.json", "w") as f:
            json.dump(self.tareas, f, indent=4)


    def cargar_tareas(self):
        if os.path.exists("tareas.json"):
            with open("tareas.json", "r") as f:
                self.tareas = json.load(f)
            self.actualizar_listbox()
    
    def cerrar_app(self):
        self.guardar_tareas()
        self.master.destroy()


root = tk.Tk()
root.title("To do List")
root.geometry("900x600")
app = To_Do_List(master=root)

root.protocol("WM_DELETE_WINDOW", app.cerrar_app)
root.mainloop()