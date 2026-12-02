# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with
code in this repository.

## Proyecto

_Describe aquí en dos o tres frases qué hace este proyecto._

Este repositorio combina dos arneses:

- **Spec Driven Development (SDD)** para diseñar e implementar código: ver
  `docs/specs.md`, `feature_list.json` y `specs/`.
- **Linear + GitHub** (opcional) para rastrear y cerrar el trabajo.

**En esta sesión actúas como `leader`** (`.claude/agents/leader.md`):
orquestas y lanzas subagentes, no editas `src/` ni `tests/` directamente.

## Empezar aquí

Lee `AGENTS.md`, el mapa de navegación completo.

## Comandos

```bash
./init.sh                                          # entorno + arnés + specs + tests
python3 -m unittest discover -s tests -t . -v      # todos los tests
python3 -m unittest tests.test_validar_arnes -v    # un archivo de tests
python3 scripts/validar_arnes.py                   # solo feature_list.json + specs

# Arnés Linear + GitHub
python3 scripts/linear_client.py list
python3 scripts/linear_client.py get ABC-1
pre-commit run --all-files
```

## Skills

| Skill | Cuándo |
|---|---|
| `/create-issue <título>` | Crear un issue en Linear con criterios de aceptación. |
| `/start-issue ABC-1` | Antes de escribir código: lee el issue, crea la rama, lo mueve a In Progress. |
| `/close-issue ABC-1` | Para terminar: 3 gates (tests + CI + criterios), evidencia y Done. |
| `/fix-secret` | Cuando gitleaks bloquea un commit. |
| `/status` | Feature SDD en curso, issues, rama y CI. |

## Harness Rules

1. **No spec, no code.** Toda feature `"sdd": true` pasa por `spec_author` y
   aprobación humana antes de tocar `src/`.
2. **No code without issue** (si usas Linear): corre `/start-issue` primero.
3. **Refs, nunca Closes.** Los commits llevan `Refs <KEY>-N`. Nunca
   `Closes`, `Fixes` ni `Resolves`: cierran el issue saltándose los gates.
4. **Definition of Done mecánica.** Los issues se cierran con `/close-issue`.
5. **Sin secretos en el código.** Si gitleaks bloquea, sigue `/fix-secret`.
   Nunca `--no-verify`.
6. **No inventar lógica de negocio.** Lo no derivable se marca `# TODO(negocio)`.
7. **Evidencia siempre.** Cada cierre deja un comentario de auditoría.

## Secret Blocked Flow

1. Quita el secreto del código y léelo de una variable de entorno.
2. Documenta el nombre en `.env.example` (solo placeholder).
3. **Pide al usuario que ponga el valor real en `.env` y PARA.**
4. **Espera su confirmación explícita.**
5. Reintenta el commit.

El agente nunca lee, escribe ni crea `.env`.

## Formato de commit

```
<tipo>: <descripción corta>

<cuerpo opcional>

Refs ABC-123
```

Tipos: `feat`, `fix`, `docs`, `test`, `chore`, `refactor`.
