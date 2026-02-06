class Tarea:
    def __init__(self,texto,hecha= False,fecha= None):
        self.texto = texto
        self.fecha = fecha
        self.hecha = hecha

    def to_dict(self):
        return {
            "texto": self.texto,
            "fecha": self.fecha,
            "hecha": self.hecha
        }
    
    @staticmethod
    def from_dict(data):
        return Tarea(
            texto=data["texto"],
            fecha=data.get("fecha"),
            hecha=data.get("hecha", False)
        )