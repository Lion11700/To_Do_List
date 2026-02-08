import tkinter as tk
from tkinter import messagebox
from servicios.gestor_tareas import GestorTareas
from datetime import datetime

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("To Do App")
        self.geometry("900x600")

        self.filtro = tk.StringVar(value="todas")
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

        self.frame_filtros = tk.Frame(self)
        self.frame_filtros.pack(pady=5)

        tk.Button(self.frame_filtros, text="Todas", command=lambda: self.cambiar_filtro("todas")).pack(side="left", padx=5)

        tk.Button(self.frame_filtros, text="Pendientes", command=lambda: self.cambiar_filtro("pendientes")).pack(side="left", padx=5)

        tk.Button(self.frame_filtros, text="Hechas", command=lambda: self.cambiar_filtro("hechas")).pack(side="left", padx=5)


        self.listbox = tk.Listbox(self, width=50, bg="lightgray")
        self.listbox.pack(pady=10)
        self.listbox.bind("<Double-Button-1>", self.marcar)

        frame_acciones = tk.Frame(self)
        frame_acciones.pack(pady=10)

        self.btn_hecha = tk.Button(frame_acciones, text="Marcar como hecha", command=self.marcar)
        self.btn_hecha.pack(side="left", padx=5)

        self.btn_editar = tk.Button(frame_acciones, text="Editar tarea", command=self.editar)
        self.btn_editar.pack(side="left", padx=5)

        self.btn_borrar = tk.Button(frame_acciones, text="Eliminar Tarea", command=self.eliminar)
        self.btn_borrar.pack(side="left", padx=5)
        

        self.actualizar()

    def actualizar(self):

        self.listbox.delete(0, tk.END)

        for t in self.gestor.tareas:
            if self.filtro.get() == "pendientes" and t.hecha:
                continue
            if self.filtro.get() == "hechas" and not t.hecha:
                continue

            estado = "✔" if t.hecha else "✗"
            fecha = f" ({t.fecha})" if t.fecha else ""
            self.listbox.insert(tk.END, f"{estado} {t.texto}{fecha}")
            index = self.listbox.size() - 1

            if t.hecha:
                self.listbox.itemconfig(index, fg="green")
    

    def fecha_valida(self, fecha_str):
        try:
            datetime.strptime(fecha_str, "%d/%m/%Y")
            return True
        except ValueError:
            return False

    def fecha_no_pasada(self, fecha_str):
        fecha = datetime.strptime(fecha_str, "%d/%m/%Y").date()
        return fecha >= datetime.today().date()

    def agregar(self):
        texto = self.asignarTarea.get()
        fecha_raw = self.agregar_fecha.get().strip()
        fecha = fecha_raw if fecha_raw else None

        if fecha:
            if not self.fecha_valida(fecha) or not self.fecha_no_pasada(fecha):
                messagebox.showerror("Fecha inválida", "La fecha debe ser válida y no pasada")
                return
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
            nueva_fecha_raw = editar_f.get().strip()
            nueva_fecha = nueva_fecha_raw if nueva_fecha_raw else None

            if nueva_fecha:
                if not self.fecha_valida(nueva_fecha) or not self.fecha_no_pasada(nueva_fecha):
                    messagebox.showerror("Fecha inválida", "La fecha debe ser válida y no pasada")
                    return
            if nuevo_texto:
                self.gestor.editar(sel[0], nuevo_texto, nueva_fecha)
                self.actualizar()
                ventana.destroy()

        btn_guardar = tk.Button(ventana, text="Guardar", command=guardar)
        btn_guardar.pack()
        self.actualizar()


    def marcar(self, event=None):
        sel = self.listbox.curselection()
        if sel:
            self.gestor.marcar_hecha(sel[0])
            self.actualizar()

    def eliminar(self):
        sel = self.listbox.curselection()
        if sel:
            self.gestor.eliminar(sel[0])
            self.actualizar()

    def cambiar_filtro(self, filtro):
        self.filtro.set(filtro)
        self.actualizar()