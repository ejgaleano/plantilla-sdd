# plantilla-sdd

Plantilla vacía para trabajar con agentes de IA (Claude Code) bajo
**Spec Driven Development (SDD)**: primero se escribe y aprueba la
especificación, después el código.

> El código de aplicación está vacío a propósito. Lo que trae este
> repositorio es el **arnés**: la estructura, las reglas y los controles que
> le permiten a un agente trabajar de forma autónoma y verificable.

**Presentación:** https://ejgaleano.github.io/plantilla-sdd/slides/
(reveal.js; tecla `S` abre las notas del orador).

## Qué trae

| Pieza | Para qué sirve |
|---|---|
| `AGENTS.md` | Mapa del repositorio para el agente. Es el punto de entrada. |
| `CLAUDE.md` | Instrucciones que Claude Code carga en cada sesión. |
| `feature_list.json` | Lista de features y su estado SDD. |
| `specs/<feature>/` | `requirements.md` (EARS) + `design.md` + `tasks.md`. |
| `specs/_plantilla/` | Plantillas de los tres archivos del spec. |
| `progress/` | Estado de la sesión actual e historial. |
| `docs/` | Arquitectura, convenciones, proceso SDD y verificación. |
| `CHECKPOINTS.md` | Criterios objetivos de "terminado". |
| `.claude/agents/` | Roles: `leader`, `spec_author`, `implementer`, `reviewer`. |
| `.claude/skills/` | `/create-issue`, `/start-issue`, `/close-issue`, `/fix-secret`, `/status`. |
| `scripts/` | Validador del arnés, cliente de Linear y gates de cierre. |
| `.github/workflows/` | CI (tests + gitleaks) y puente de fallos de CI hacia Linear. |
| `init.sh` | Verifica entorno, arnés, specs y tests. Se corre al empezar y antes de cerrar. |
| `slides/` | La presentación sobre SDD, servida con GitHub Pages. |

## El flujo

```
pending → [spec_author] → spec_ready → ⏸ APROBACIÓN HUMANA → in_progress → [implementer → reviewer] → done
```

Con el arnés opcional de Linear + GitHub:

```
/create-issue → /start-issue → (spec → ⏸ humano → código → revisión) → PR + CI → /close-issue
```

## Empezar

```bash
gh repo create mi-proyecto --template ejgaleano/plantilla-sdd --private --clone
cd mi-proyecto
./init.sh                     # debe terminar verde
claude                        # abre Claude Code en la raíz
```

Y pídele: **«implementa la siguiente feature pendiente»**.

`feature_list.json` trae una feature de ejemplo (`slugify`) en `pending`
para probar el ciclo completo. Bórrala cuando tengas la tuya.

1. **Fase 1, spec.** El `leader` lanza al `spec_author`, que escribe
   `specs/slugify/` y deja la feature en `spec_ready`. Luego para.
2. **Tú revisas** los tres archivos y respondes «aprobado» o pides cambios.
3. **Fase 2, código.** El `implementer` hace las tareas con sus tests y el
   `reviewer` verifica que cada requisito `R<n>` tenga al menos un test.

## Adaptarla a tu proyecto

1. Cambia `project` y `description` en `feature_list.json` y borra la feature de ejemplo.
2. Completa `docs/architecture.md` y `docs/conventions.md` con las reglas de tu dominio.
3. Ajusta el párrafo "Proyecto" de `CLAUDE.md`.
4. Si usas Linear, sigue la sección siguiente. Si no, el SDD funciona solo.

## Arnés Linear + GitHub (opcional)

1. `cp .env.example .env` y completa `LINEAR_API_KEY`, `LINEAR_TEAM_KEY` y `LINEAR_PROJECT_ID`.
2. `pip install pre-commit && pre-commit install` activa gitleaks y la regla `Refs <KEY>-N` en los commits.
3. En GitHub, agrega el secreto `LINEAR_API_KEY` y la variable `LINEAR_TEAM_KEY` (Settings → Secrets and variables → Actions).

Sin esos valores, el puente CI → Linear se omite y el resto sigue funcionando.

## Requisitos

- Python 3.9 o superior. Solo librería estándar.
- Bash (en Windows, Git Bash).
- Opcional: `gh`, `pre-commit`, cuenta de Linear.

## Créditos

La estructura del arnés SDD se inspira en
[betta-tech/harness-sdd](https://github.com/betta-tech/harness-sdd).
La notación de requisitos es EARS (Easy Approach to Requirements Syntax) y
el formato requirements/design/tasks sigue el estilo de Kiro.

El diseño de las diapositivas se basa en
[felirangelp/harness-driven-dev](https://github.com/felirangelp/harness-driven-dev)
(MIT). Su aviso de licencia está en `slides/LICENSE-estilos.txt`.

## Licencia

MIT. Ver `LICENSE`.
