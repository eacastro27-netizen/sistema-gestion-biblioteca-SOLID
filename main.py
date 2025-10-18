from repositories.repositorio_libros import RepositorioLibros
from views.vista_consola import VistaConsola
from controllers.controlador_biblioteca import ControladorBiblioteca

def main():
    vista = VistaConsola()
    repositorio = RepositorioLibros()
    controlador = ControladorBiblioteca(vista, repositorio)

    while True:
        vista.mostrar_mensaje("\n--- MENÚ ---")
        vista.mostrar_mensaje("1. Buscar libro")
        vista.mostrar_mensaje("2. Alquilar libro")
        vista.mostrar_mensaje("3. Mostrar libros disponibles")
        vista.mostrar_mensaje("4. Salir")

        opcion = vista.solicitar_entrada("Seleccione una opción: ").strip()

        if opcion == "1":
            controlador.buscar_libro()
        elif opcion == "2":
            controlador.alquilar_libro()
        elif opcion == "3":
            controlador.listar_libros()
        elif opcion == "4" or opcion.lower() == 'salir':
            vista.mostrar_mensaje("Saliendo...")
            break
        else:
            vista.mostrar_mensaje("Opción no válida.")

if __name__ == "__main__":
    main()
