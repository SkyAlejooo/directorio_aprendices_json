# Directorio de Aprendices con JSON Rich en PyCharm

Este proyecto es un ejemplo de cómo crear y visualizar un directorio de aprendices utilizando archivos JSON enriquecidos y Python, trabajando en el entorno de desarrollo PyCharm.

## Estructura del Proyecto

- `directorio.json`: Archivo JSON que contiene la información de los aprendices.
- `main.py`: Script principal en Python para leer y mostrar el directorio.
- `README.md`: Este archivo de documentación.

## Ejemplo de archivo JSON enriquecido

```json
[
  {
    "nombre": "Juan Pérez",
    "email": "juan.perez@email.com",
    "telefono": "123456789",
    "cursos": ["Python", "Data Science"]
  },
  {
    "nombre": "Ana Gómez",
    "email": "ana.gomez@email.com",
    "telefono": "987654321",
    "cursos": ["JavaScript", "React"]
  }
]
```

## Visualización con Python y Rich

Puedes usar la librería [rich](https://rich.readthedocs.io/) para mostrar el directorio en la terminal con formato enriquecido.

### Instalación de dependencias

```bash
pip install rich
```

### Ejemplo de código en Python

```python
import json
from rich.table import Table
from rich.console import Console

with open('directorio.json', 'r', encoding='utf-8') as f:
    aprendices = json.load(f)

table = Table(title="Directorio de Aprendices")
table.add_column("Nombre", style="cyan")
table.add_column("Email", style="magenta")
table.add_column("Teléfono", style="green")
table.add_column("Cursos", style="yellow")

for aprendiz in aprendices:
    table.add_row(
        aprendiz["nombre"],
        aprendiz["email"],
        aprendiz["telefono"],
        ", ".join(aprendiz["cursos"])
    )

console = Console()
console.print(table)
```

## Uso en PyCharm

1. Abre el proyecto en PyCharm.
2. Asegúrate de tener el archivo `directorio.json` y el script Python.
3. Ejecuta el script para ver el directorio en la terminal integrada.

---

