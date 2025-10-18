class ControladorBiblioteca:
    def __init__(self, vista, repositorio):
        self.vista = vista
        self.repositorio = repositorio

    def buscar_libro(self):
        termino = self.vista.solicitar_entrada("Ingrese el título (o parte) del libro: ").strip()
        if termino == "":
            self.vista.mostrar_mensaje("Término vacío. Intenta de nuevo.")
            return
        libros = self.repositorio.buscar_por_titulo(termino)
        self.vista.mostrar_libros(libros)

    def listar_libros(self):
        libros = self.repositorio.listar()
        self.vista.mostrar_libros(libros)

    def alquilar_libro(self):
        entrada = self.vista.solicitar_entrada("Ingrese el ID del libro a alquilar: ").strip()
        if not entrada.isdigit():
            self.vista.mostrar_mensaje("ID inválido. Debe ser un número.")
            return
        id_libro = int(entrada)
        libro = self.repositorio.obtener_por_id(id_libro)
        if libro:
            try:
                libro.alquilar()
                self.vista.mostrar_mensaje(f"Has alquilado '{libro.titulo}'.")
            except Exception as e:
                self.vista.mostrar_mensaje(str(e))
        else:
            self.vista.mostrar_mensaje("Libro no encontrado.")
