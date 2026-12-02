# AGENTS.md — Mapa para agentes de IA

> Este archivo es un **mapa**, no un reglamento. Lee solo lo que necesites
> cuando lo necesites.

## 1. Antes de empezar (obligatorio)

1. Ejecuta `./init.sh`. Si falla, **para** y resuelve el entorno.
2. Lee `progress/current.md` para saber en qué quedó la última sesión.
3. Lee `feature_list.json`. Toda feature con `"sdd": true` pasa por
   Spec Driven Development (ver `docs/specs.md`).
4. Si usas el arnés Linear + GitHub, la feature necesita un issue:
   `/create-issue` → `/start-issue` (ver §6).

## 2. Mapa del repositorio

| Archivo / carpeta | Qué contiene | Cuándo leerlo |
|---|---|---|
| `feature_list.json` | Features y su estado SDD | Siempre, al empezar |
| `progress/current.md` | Estado de la sesión actual | Siempre, al empezar |
| `progress/history.md` | Bitácora de sesiones anteriores | Si necesitas contexto |
| `specs/<feature>/` | `requirements.md` + `design.md` + `tasks.md` | Antes de implementar |
| `specs/_plantilla/` | Plantillas de los tres archivos | Al redactar un spec |
| `docs/architecture.md` | Qué es "un buen trabajo" aquí | Antes de implementar |
| `docs/conventions.md` | Estilo, nombres, estructura | Antes de escribir código |
| `docs/specs.md` | Proceso SDD y su relación con Linear/GitHub | Antes de tocar un spec |
| `docs/verification.md` | Cómo demostrar que funciona | Antes de declarar `done` |
| `CHECKPOINTS.md` | Criterios objetivos de estado final | Para autoevaluarte |
| `.claude/agents/` | Roles `leader`, `spec_author`, `implementer`, `reviewer` | Si orquestas |
| `.claude/skills/` | Skills del arnés Linear/GitHub | Al gestionar issues |
| `scripts/` | Validador del arnés, cliente Linear, gates | Lo usan `init.sh` y los skills |
| `src/` | Código de la aplicación | Para implementar |
| `tests/` | Tests automáticos | Para verificar |

## 3. Reglas duras

- **Una sola feature a la vez.**
- **Sin spec aprobado no hay código.** El `spec_author` escribe el spec, un
  humano lo aprueba y solo entonces se toca `src/`.
- **La puerta humana no se salta.** El flujo se detiene en `spec_ready`.
- **Sin tests verdes no hay `done`.** Se verifica con `./init.sh`.
- **Cada `R<n>` tiene al menos un test.** Trazabilidad obligatoria.
- **No se inventa lógica de negocio.** Lo que no se deriva del spec o de la
  conversación con el humano se marca `# TODO(negocio)`.
- **Documenta mientras trabajas** en `progress/current.md`.

## 4. Flujo de trabajo

```
pending → [spec_author] → spec_ready → ⏸ HUMANO → in_progress → [implementer → reviewer] → done
```

## 5. Cierre de sesión

1. `./init.sh` en verde.
2. Si la feature terminó, el reviewer la aprobó y queda `done`.
3. Mueve el resumen de `progress/current.md` al final de `progress/history.md`.
4. Deja `progress/current.md` con la plantilla vacía.
5. Si hay issue en Linear, corre `/close-issue`.

## 6. Arnés Linear + GitHub (opcional)

Ver "Harness Rules" en `CLAUDE.md` y `docs/specs.md`.

## 7. Si te bloqueas

- Relee `docs/`.
- Si una herramienta no hace lo que esperas, **no improvises un atajo**.
  Anota el bloqueo en `progress/current.md`, marca la feature `blocked` y para.
