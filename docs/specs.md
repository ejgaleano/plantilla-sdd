# Spec Driven Development (SDD)

> Flujo requirements → design → tasks → code. No se escribe código hasta que
> un humano aprueba el spec.

## Estructura

Cada feature con `"sdd": true` tiene su carpeta en cuanto sale de `pending`:

```
specs/<feature-name>/
├── requirements.md   # QUÉ (notación EARS)
├── design.md         # CÓMO (decisiones técnicas)
└── tasks.md          # PASOS (checklist)
```

`<feature-name>` es el campo `name` de `feature_list.json`. Las plantillas
están en `specs/_plantilla/`.

## Estados

| Estado | Significado |
|---|---|
| `pending` | Sin spec. Actúa el `spec_author`. |
| `spec_ready` | Spec escrito. Espera aprobación humana. No se toca código. |
| `in_progress` | Spec aprobado. Trabaja el `implementer`. |
| `done` | Tests verdes y `reviewer` aprobó. |
| `blocked` | Atascado. La razón está en `progress/current.md`. |

## La puerta de aprobación humana

El flujo automático se detiene **una sola vez**: cuando el `spec_author`
termina, deja la feature en `spec_ready` y para. El humano lee el spec y
responde "aprobado" o pide cambios. Solo entonces el `leader` pasa a
`in_progress` y lanza al `implementer`.

```
pending → [spec_author] → spec_ready → ⏸ HUMANO → in_progress → [implementer → reviewer] → done
```

## requirements.md — EARS estricto

| Patrón | Plantilla |
|---|---|
| Ubicuo | `El sistema DEBE <acción>.` |
| Evento | `CUANDO <disparador>, el sistema DEBE <acción>.` |
| Estado | `MIENTRAS <estado>, el sistema DEBE <acción>.` |
| Opcional | `DONDE <característica opcional>, el sistema DEBE <acción>.` |
| No deseado | `SI <evento no deseado> ENTONCES el sistema DEBE <acción>.` |

- Cada requisito tiene un id estable: `R1`, `R2`…
- Cada requisito es verificable con al menos un test.
- Un solo `DEBE` por requisito. Si hay dos, se parte.
- Nada de "podría", "puede" o "soporta". Solo `DEBE` / `NO DEBE`.

## design.md

Se escribe **antes** del código: archivos que se crean o cambian, firmas
nuevas, excepciones y al menos una alternativa descartada con su razón.

## tasks.md

Pasos en orden, cada uno con `[ ]` y los `R<n>` que cubre. El `implementer`
los marca `[x]`. El `reviewer` rechaza si queda alguno sin justificar.

## Trazabilidad

- Cada `R<n>` tiene al menos un test.
- El `implementer` deja el mapa en `progress/impl_<name>.md`:

```markdown
## Trazabilidad
- R1 → `test_...`
- R2 → `test_...`
```

## Relación con el arnés Linear + GitHub

SDD gobierna **cómo se diseña y construye**. Linear + GitHub gobierna
**cómo se rastrea y se cierra**. Orden para una feature no trivial:

```
/create-issue → /start-issue → (spec_author → ⏸ HUMANO → implementer → reviewer) → PR + CI → /close-issue
```
