from src.libro import Libro
from src.biblioteca import Biblioteca

if __name__ == "__main__":
    # Entorno de ejecución / Sandbox manual
    libro_1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    
    mi_biblioteca = Biblioteca()
    mi_biblioteca.agregar_libro(libro_1)
    
    print("--- Inventario Actual ---")
    mi_biblioteca.mostrar_inventario()

    print("\n--- Resultados de Búsqueda ---")
    buscar = "gabriel garcía márquez"
    resultados_busqueda = mi_biblioteca.buscar_por_autor(buscar)
    print(resultados_busqueda)