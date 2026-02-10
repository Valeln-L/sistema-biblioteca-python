import json
from models.libro import Libro


class Biblioteca:
    def __init__(self):
        self.libros = []
        self.cargar_datos()

    def agregar_libro(self, libro):
        for l in self.libros:
            if l.id == libro.id:
                print("Ya existe un libro con ese ID")
                return
        self.libros.append(libro)
        self.guardar_datos()
        print("Libro agregado correctamente")

    def buscar_libro_id(self, id):
        for libro in self.libros:
            if libro.id == id:
                libro.mostrar_informacion()
                return
        print("Libro no encontrado")

    def buscar_libro_isbn(self, isbn):
        for libro in self.libros:
            if libro.isbn == isbn:
                libro.mostrar_informacion()
                return
        print("Libro no encontrado")

    def prestar_libro(self, id):
        for libro in self.libros:
            if libro.id == id:
                libro.prestar()
                self.guardar_datos()
                return
        print("Libro no encontrado")

    def devolver_libro(self, id):
        for libro in self.libros:
            if libro.id == id:
                libro.devolver()
                self.guardar_datos()
                return
        print("Libro no encontrado")

    def eliminar_libro(self, id):
        for libro in self.libros:
            if libro.id == id:
                self.libros.remove(libro)
                self.guardar_datos()
                print("Libro eliminado correctamente")
                return
        print("Libro no encontrado")

    # ---------------- JSON ----------------

    def guardar_datos(self):
        with open("libros.json", "w", encoding="utf-8") as archivo:
            json.dump(
                [libro.to_dict() for libro in self.libros],
                archivo,
                indent=4,
                ensure_ascii=False
            )

    def cargar_datos(self):
        try:
            with open("libros.json", "r", encoding="utf-8") as archivo:
                data = json.load(archivo)
                for item in data:
                    self.libros.append(Libro.from_dict(item))
        except FileNotFoundError:
            pass
