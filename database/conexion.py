import sqlite3
#Futura actualizacion
def conectar():

    try:
        conexion = sqlite3.connect("biblioteca.db")
        return conexion
    except sqlite3.Error as error:
        print("Error al conectar a la base de datos:", error)
        return None


def crear_tablas():
    
    conexion = conectar()

    if conexion is None:
        return

    try:
        cursor = conexion.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            isbn TEXT UNIQUE NOT NULL,
            anio INTEGER NOT NULL,
            disponible INTEGER NOT NULL
        )
        """)

        conexion.commit()
        print("Tablas creadas correctamente")

    except sqlite3.Error as error:
        print("Error al crear las tablas:", error)

    finally:
        conexion.close()
