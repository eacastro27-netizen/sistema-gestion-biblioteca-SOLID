class VistaConsola:
    def mostrar_mensaje(self, mensaje: str):
        print(mensaje)

    def mostrar_libros(self, libros):
        if not libros:
            print("No se encontraron libros.")
            return
        for libro in libros:
            print(libro)

    def solicitar_entrada(self, mensaje: str) -> str:
        try:
            return input(mensaje)
        except EOFError:
            return ''
