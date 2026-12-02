# Verificación — Cómo demostrar que funciona

> El agente no dice "funciona": lo demuestra con evidencia ejecutable.

## Nivel 1 — Tests unitarios (obligatorio)

Toda función pública de `src/` tiene tests del camino feliz y de al menos un
camino de error.

```bash
python3 -m unittest discover -s tests -t . -v
```

El `-t .` hace que `tests/` se importe como paquete desde la raíz, así los
tests pueden importar `src.*` y `scripts.*`.

## Nivel 2 — Integración (si hay CLI o servicios externos)

Se mockea un único punto: la capa de integración.

```python
from unittest.mock import patch

with patch("src.client._request", return_value=RESPUESTA_DE_EJEMPLO):
    ...
```

## Nivel 3 — Smoke test manual (recomendado)

Contra el sistema real, cuando exista acceso. El comando exacto se documenta
en el `design.md` de la feature.

## Nivel 4 — Trazabilidad (obligatorio si `"sdd": true`)

Cada `R<n>` mapea a un test concreto. El `reviewer` rechaza si falta alguno.

## Anti-patrones

- ❌ "Agregué la función, debería funcionar." Falta el test.
- ❌ Mockear lógica pura.
- ❌ Llamar servicios reales desde los tests automáticos.
- ❌ Marcar `done` sin `./init.sh` en verde.
- ❌ Rellenar un `# TODO(negocio)` con un valor inventado.

## Antes de cerrar

```bash
./init.sh
```

Si está en rojo, nada pasa a `done`. Anota el bloqueo en
`progress/current.md` y marca la feature `blocked`.
