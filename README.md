# Ejercicio de OPP, TDD con Pytest y entornos virtuales 
## Prerrequisito
Python 3.12.1 
pytest 9.1.1
## Instalación y Configuración:
1. **Crea un entorno virtual:**
   En Windows:
   ```bash
   python -m venv venv
   ```

    En Mac / Linux:
    ```bash
    python3 -m venv .venv
    ```

2.  **Activarlo:**
    En Windows (PowerShell):
    ```bash
    venv\Scripts\Activate.ps1
    ```

    En Windows (Símbolo del sistema / CMD):
    ```bash
    venv\Scripts\activate.bat
    ```

    En Mac / Linux:
    ```bash
    source .venv/bin/activate
    ```

3. **Instalar las dependencias usando tu nuevo requirements.txt**
    ```bash
    pip install -r requirements.txt
    ```

## Ejecución y Pruebas:

Dentro del entorno virtual (venv) en la terminal ejecuta
1. **Ejecutar archivo main.py que esta dentro del src**
    ```bash
    python src/main.py
    ```

2. **Ejecutat suite de pruebas automatizada**
    ```bash
    pytest
    ```

## Diagrama de Arquitectura Mermaid

```mermaid
classDiagram
    class Libro {
        +str titulo
        +str autor
        +int anio_publicacion
    }

    class Biblioteca {
        -list libros
        +agregar_libro(libro: Libro) None
        +buscar_por_autor(autor: str) list
        +mostrar_inventario() None
        +__len__() int
    }

    Biblioteca "1" o-- "0..*" Libro : agrega / contiene