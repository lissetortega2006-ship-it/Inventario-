# Sistema de Gestión de Inventarios Mejorado

##  Descripción

Este proyecto implementa un Sistema de Gestión de Inventarios en Python, desarrollado bajo un enfoque orientado a objetos.

El sistema permite:

 Añadir productos
 Eliminar productos
 Actualizar productos
 Buscar productos por nombre
 Listar el inventario completo

La información se almacena en un archivo de texto (`inventario.txt`), permitiendo la persistencia de datos incluso después de cerrar el programa.

---

##  Almacenamiento en Archivo

El sistema guarda automáticamente los cambios realizados en el inventario dentro del archivo `inventario.txt`.

Cada vez que se:
- Añade un producto
- Elimina un producto
- Actualiza un producto

El archivo se actualiza automáticamente.

Al iniciar el programa, los productos existentes en el archivo se cargan automáticamente para reconstruir el inventario.

---

##  Manejo de Excepciones

El sistema implementa manejo robusto de errores utilizando `try-except` para capturar:

- `FileNotFoundError` (si el archivo no existe)
- `PermissionError` (si no hay permisos de escritura)
- Errores inesperados durante la manipulación de archivos

Si el archivo `inventario.txt` no existe, el sistema lo crea automáticamente.

---

##  Estructura del Proyecto


