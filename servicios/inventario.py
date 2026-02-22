# Clase encargada de gestionar los productos.
# Esta versión incluye almacenamiento en archivo y manejo de excepciones.

from modelos.producto import Producto

class Inventario:
    def __init__(self):
        """
        Constructor de la clase.
        Inicializa la lista de productos y carga automáticamente
        los datos almacenados en el archivo inventario.txt.
        """
        self.productos = []
        self.cargar_archivo()

   
    # MÉTODOS RELACIONADOS CON ARCHIVOS

    def cargar_archivo(self):
        """
        Carga los productos desde el archivo inventario.txt.
        Si el archivo no existe, lo crea automáticamente.
        Maneja posibles errores durante la lectura.
        """
        try:
            with open("inventario.txt", "r") as archivo:
                for linea in archivo:
                    datos = linea.strip().split(",")

                    # Validación básica por si el archivo está corrupto
                    if len(datos) == 4:
                        id, nombre, precio, cantidad = datos
                        producto = Producto(id, nombre, float(precio), int(cantidad))
                        self.productos.append(producto)

            print("Inventario cargado correctamente desde el archivo.")

        except FileNotFoundError:
            # Si el archivo no existe, se crea vacío
            open("inventario.txt", "w").close()
            print("El archivo inventario.txt no existía y fue creado automáticamente.")

        except Exception as e:
            print("Error al cargar el archivo:", e)

    def guardar_archivo(self):
        """
        Guarda todos los productos actuales en inventario.txt.
        Sobrescribe el contenido anterior.
        Maneja errores de escritura y permisos.
        """
        try:
            with open("inventario.txt", "w") as archivo:
                for p in self.productos:
                    archivo.write(
                        f"{p.get_id()},{p.get_nombre()},{p.get_precio()},{p.get_cantidad()}\n"
                    )

            print("Cambios guardados correctamente en inventario.txt.")

        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo.")

        except Exception as e:
            print("Error inesperado al guardar el archivo:", e)

   
    # MÉTODOS PRINCIPALES DEL INVENTARIO
 

    def agregar_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: Ya existe un producto con ese ID.")
                return

        self.productos.append(producto)
        self.guardar_archivo()
        print("Producto agregado exitosamente y guardado en el archivo.")

    def eliminar_producto(self, id):
        for p in self.productos:
            if p.get_id() == id:
                self.productos.remove(p)
                self.guardar_archivo()
                print("Producto eliminado exitosamente del inventario y del archivo.")
                return

        print("Producto no encontrado.")

    def actualizar_producto(self, id, cantidad=None, precio=None):
        for p in self.productos:
            if p.get_id() == id:

                if cantidad is not None:
                    p.set_cantidad(cantidad)

                if precio is not None:
                    p.set_precio(precio)

                self.guardar_archivo()
                print("Producto actualizado correctamente y cambios guardados.")
                return

        print("Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        resultados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def mostrar_inventario(self):
        if not self.productos:
            print("Inventario vacío.")
            return

        for p in self.productos:
            print(p)