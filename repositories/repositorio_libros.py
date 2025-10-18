from models.libro import Libro

class RepositorioLibros:
    def __init__(self):
        self._libros = [
            Libro(1, "Cien años de soledad", "Gabriel García Márquez"),
            Libro(2, "Don Quijote de la Mancha", "Miguel de Cervantes"),
            Libro(3, "El Principito", "Antoine de Saint-Exupéry")
        ]

    def listar(self):
        return list(self._libros)

    def buscar_por_titulo(self, titulo: str):
        if titulo is None:
            return []
        termino = titulo.lower()
        return [libro for libro in self._libros if termino in libro.titulo.lower()]

    def obtener_por_id(self, id_libro: int):
        try:
            id_libro = int(id_libro)
        except (TypeError, ValueError):
            return None
        for libro in self._libros:
            if libro.id_libro == id_libro:
                return libro
        return None
