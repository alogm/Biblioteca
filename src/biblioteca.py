from src.libro import Libro
class Biblioteca:
    """Representa una biblioteca"""
    def __init__(self) -> None:
        self.__lista_libros: list[Libro] = []

    def agregar_libro(self, libro_agregado: Libro) -> None:
        """Agrega un nuevo libro a la biblioteca"""
        if not isinstance(libro_agregado, Libro):
            raise TypeError(" El libro debe de contener 'Nombre', 'Autor' y 'Año'")

        self.__lista_libros.append(libro_agregado)


    def mostrar_inventario(self) -> None:
        """Muestra todo el inventario"""
        for i in self.__lista_libros:
            print(i)

    def buscar_por_autor(self, nombre_autor: str) -> list[Libro]:
        """Busca el libro por autor"""
        libros_encontrados = []

        for libro in  self.__lista_libros:
            if libro.autor.lower() == nombre_autor.lower():
                libros_encontrados.append(libro)
        return libros_encontrados

    def __len__(self) -> int:
        """Calcula la cantidad de libros que se tienen"""
        return len(self.__lista_libros)
