import pytest
from src.libro import Libro
from src.biblioteca import Biblioteca


def test_agregar_libro_aumenta_inventario():
    mi_biblioteca = Biblioteca()
    mi_libro = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    mi_biblioteca.agregar_libro(mi_libro)
    assert len(mi_biblioteca) == 1


def test_agregar_libro_invalido_lanza_typeerror():
    # Arrange
    mi_biblioteca = Biblioteca()

    # Act & Assert combinados
    with pytest.raises(TypeError):
        mi_biblioteca.agregar_libro("El principito")
