import json
from modelos.Tarea import Tarea

class GestorTareas:
    def __init__(self, archivo="tareas.json"):
        self.archivo = archivo
        self.tareas = []
        self.cargar()

    def agregar(self, texto, fecha=None):
        self.tareas.append(Tarea(texto, False, fecha))
        self.guardar()

    def marcar_hecha(self, index):
        self.tareas[index].hecha = not self.tareas[index].hecha
        self.guardar()

    def editar(self, index , texto_nuevo , fecha_nueva):
        self.tareas[index].texto = texto_nuevo
        self.tareas[index].fecha = fecha_nueva
        self.guardar()

    def eliminar(self, index):
        del self.tareas[index]
        self.guardar()

    def guardar(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(
                [t.to_dict() for t in self.tareas],
                f,
                indent=4,
                ensure_ascii=False
            )

    def cargar(self):
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.tareas = [Tarea.from_dict(d) for d in data]
        except FileNotFoundError:
            self.tareas = []