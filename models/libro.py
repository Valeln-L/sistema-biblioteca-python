class Libro:
    def __init__(self, id, titulo, autor, isbn, anio, disponible=True):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.anio = anio
        self.disponible = disponible

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"""
            ID: {self.id}
            Título: {self.titulo}
            Autor: {self.autor}
            ISBN: {self.isbn}
            Año: {self.anio}
            Estado: {estado}
               """)


    def prestar(self):
        if not self.disponible:
            print("El libro ya está prestado")
            return
        self.disponible = False
        print("Libro prestado con éxito")

    def devolver(self):
        if self.disponible:
            print("El libro ya estaba disponible")
            return
        self.disponible = True
        print("Libro devuelto con éxito")

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "isbn": self.isbn,
            "anio": self.anio,
            "disponible": self.disponible
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["titulo"],
            data["autor"],
            data["isbn"],
            data["anio"],
            data["disponible"]
        )
  
        

    