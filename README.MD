# 📚 Sistema de Biblioteca en Python

Proyecto de consola desarrollado en Python que simula un sistema básico de gestión de una biblioteca.  
Permite administrar libros mediante un menú interactivo, aplicando Programación Orientada a Objetos (POO).

---

## 🚀 Funcionalidades

- Agregar libros
- Buscar libros por ID
- Buscar libros por ISBN
- Prestar libros
- Devolver libros
- Eliminar libros
- Guardar información usando archivo JSON

---

## 🧱 Estructura del proyecto

# 📚 Sistema de Biblioteca en Python

Proyecto de consola desarrollado en Python que simula un sistema básico de gestión de una biblioteca.  
Permite administrar libros mediante un menú interactivo, aplicando Programación Orientada a Objetos (POO).

---

## 🚀 Funcionalidades

- Agregar libros
- Buscar libros por ID
- Buscar libros por ISBN
- Prestar libros
- Devolver libros
- Eliminar libros
- Guardar información usando archivo JSON

---

## 🧱 Estructura del proyecto
Sistema_biblioteca/
├── main.py
├── biblioteca/
│ ├── init.py
│ └── biblioteca.py
├── models/
│ ├── init.py
│ └── libro.py
├── database/
│ ├── init.py
│ └── conexion.py
├── libros.json
└── README.md


---

## 🧠 Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos (POO)
- Manejo de archivos JSON
- Estructura modular por carpetas

---

## 💾 Persistencia de datos

Actualmente, el sistema guarda los libros en un archivo **JSON**, permitiendo mantener la información entre ejecuciones.

La carpeta `database` contiene una conexión preparada para **SQLite**, pensada para una futura versión del proyecto, pero **no implementada en esta entrega** para mantener la simplicidad.

---

## ▶️ Ejecución del programa

Desde la carpeta raíz del proyecto:

```bash
python main.py

