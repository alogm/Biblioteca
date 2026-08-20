class Libro:
    """Representa un libro en el sistema"""

    def __init__(self, nombre: str, autor: str, ano: int) -> None:
        self.__nombre: str = nombre
        self.__autor: str = autor
        self.__ano: int = ano

    @property
    def nombre(self) -> str:
        """Propiedad de nombre para la visualización"""
        return self.__nombre


    @property
    def autor(self) -> str:
        """Propiedad de autor para la visualización"""
        return self.__autor

    @property
    def ano(self) -> int:
        """Propiedad de año para la visualización"""
        return self.__ano

    def __str__(self) -> str:
        return f"'{self.nombre}' escrito por {self.autor} en {self.ano}"

    def __repr__(self) -> str:
        return f"Libro(nombre='{self.nombre}', autor='{self.autor}', ano={self.ano})"
