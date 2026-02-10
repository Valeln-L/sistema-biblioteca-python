from biblioteca.biblioteca import Biblioteca
from models.libro import Libro


biblioteca = Biblioteca()

def pedir_int(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar un número entero válido")


def menu():
    while True:
        print("""
========= SISTEMA DE BIBLIOTECA =========
1. Agregar libro
2. Buscar libro por ID
3. Buscar libro por ISBN
4. Prestar libro
5. Devolver libro
6. Eliminar libro
7. Salir
""")

        opcion = pedir_int("Seleccione una opción: ")

        if opcion == 1:
            id = pedir_int("ID: ")
            titulo = input("Título: ")
            autor = input("Autor: ")
            isbn = pedir_int("ISBN: ")
            anio = pedir_int("Año: ")
            biblioteca.agregar_libro(Libro(id, titulo, autor, isbn, anio))

        elif opcion == 2:
            id = pedir_int("ID del libro: ")
            biblioteca.buscar_libro_id(id)

        elif opcion == 3:
            isbn = pedir_int("ISBN del libro: ")
            biblioteca.buscar_libro_isbn(isbn)

        elif opcion == 4:
            id = pedir_int("ID del libro a prestar: ")
            biblioteca.prestar_libro(id)

        elif opcion == 5:
            id = pedir_int("ID del libro a devolver: ")
            biblioteca.devolver_libro(id)

        elif opcion == 6:
            id = pedir_int("ID del libro a eliminar: ")
            biblioteca.eliminar_libro(id)

        elif opcion == 7:
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida")


menu()

    




