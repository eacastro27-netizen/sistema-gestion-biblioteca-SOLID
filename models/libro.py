class Libro:
    def __init__(self, id_libro: int, titulo: str, autor: str, disponible: bool = True):
        self.id_libro = int(id_libro)
        self.titulo = titulo
        self.autor = autor
        self.disponible = bool(disponible)

    def alquilar(self):
        if not self.disponible:
            raise ValueError(f"El libro '{self.titulo}' no está disponible.")
        self.disponible = False

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"[{self.id_libro}] {self.titulo} - {self.autor} ({estado})"
