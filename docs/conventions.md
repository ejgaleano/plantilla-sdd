# Convenciones de código

> Homogeneidad extrema: un agente predice mejor cuando el repositorio se
> parece a sí mismo en todas partes.

## Estilo Python

- Python 3.9+. PEP 8, líneas de máximo 100 caracteres.
- Comillas dobles. f-strings para interpolar.
- Imports: stdlib primero, luego locales. Uno por línea.
- JSON siempre con el módulo `json`, nunca concatenando strings.

## Nombres

| Tipo | Convención | Ejemplo |
|---|---|---|
| Módulos | `snake_case` | `text_utils.py` |
| Clases / excepciones | `PascalCase` | `InvalidInputError` |
| Funciones / variables | `snake_case` | `build_slug` |
| Constantes | `UPPER_SNAKE` | `MAX_LENGTH` |
| Privadas | prefijo `_` | `_atomic_write` |

## Estructura de un módulo

```python
"""Una línea con el propósito del módulo."""
from __future__ import annotations

import json

from src.errors import AppError
```

## Tests

- Un archivo por módulo: `tests/test_<modulo>.py`.
- Una clase `Test<Cosa>(unittest.TestCase)` por unidad lógica.
- Nombres descriptivos: `test_build_slug_raises_when_title_empty`.
- Lo que toca disco usa `tempfile.TemporaryDirectory()`.
- Lo que toca servicios externos se mockea en la capa de integración.
- La lógica pura no se mockea.

## Errores

```python
class AppError(Exception):
    """Base de los errores del dominio."""

class InvalidInputError(AppError):
    """La entrada no cumple el contrato."""
```

La capa de entrada captura `AppError`, escribe el mensaje en `stderr` y sale
con código 1. Nunca muestra stack traces al usuario.

## Comentarios

Por defecto no se escriben. Solo explican un *por qué* no obvio. Los
`# TODO(negocio)` son la excepción intencional.
