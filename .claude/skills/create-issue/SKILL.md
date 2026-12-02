---
name: create-issue
description: Create a well-documented issue in Linear with objective, description, acceptance criteria, and technical notes
user-invocable: true
allowed-tools: Bash(python3 scripts/*)
argument-hint: "<TITLE> [details]"
---

# Create Issue

Create a well-documented issue in Linear following a standard template.

## Usage Examples

```
/create-issue Exportar el reporte mensual a CSV
/create-issue Validar el formato del correo en el registro
/create-issue Fix output-dir overwrite bug
```

## Language

Detect the language from the user's request:
- If the user writes in **Spanish**, use the Spanish template
- If the user writes in **English**, use the English template
- If unclear, check the `ISSUE_LANG` env var (default: `es`)

## Steps

1. **Parse the request**: Extract the title and any details the user provides.

2. **Build the description** using the template for the detected language:

### Spanish Template (default for this project)

```markdown
## Objetivo
Breve descripción de lo que logra este issue y por qué es importante.

## Descripción
Explicación detallada de la feature, bug o tarea. Incluye contexto
que ayude a entender el alcance y el enfoque.

## Criterios de Aceptación
- [ ] Primer criterio medible
- [ ] Segundo criterio medible
- [ ] Tercer criterio medible

## Notas Técnicas
- Archivos, componentes o áreas del código relevantes
- Dependencias o restricciones
- Enfoque sugerido (si aplica)
```

### English Template

```markdown
## Objective
Brief description of what this issue accomplishes and why it matters.

## Description
Detailed explanation of the feature, bug, or task. Include context
that helps understand the scope and approach.

## Acceptance Criteria
- [ ] First measurable criterion
- [ ] Second measurable criterion
- [ ] Third measurable criterion

## Technical Notes
- Relevant files, components, or areas of the codebase
- Dependencies or constraints
- Suggested approach (if applicable)
```

3. **Create the issue**:
   ```bash
   python3 scripts/linear_client.py create "<TITLE>" "<DESCRIPTION>"
   ```

4. **Confirm** to the user showing the issue ID, title, and URL.

## Template Rules

- **Objetivo/Objective**: Always include. One sentence explaining the "what" and "why".
- **Descripción/Description**: Always include. 2-3 sentences with context, scope, and approach.
- **Criterios de Aceptación/Acceptance Criteria**: Always include. Each criterion must be:
  - Specific and measurable (not vague like "funciona bien" / "works well")
  - Testable (can be verified as done or not done)
  - Written as `- [ ]` checkboxes (the harness gate 3 checks these)
- **Notas Técnicas/Technical Notes**: Include when relevant.

## Rules

- If the user gives a vague request, infer reasonable criteria from
  `feature_list.json` / `specs/` context.
- If the user only gives a title, generate the full description based on the
  project description in `feature_list.json` and `CLAUDE.md`.
- The issue is created in the team defined by `LINEAR_TEAM_KEY` env var.
- Every issue must have at least: Objetivo, Descripción, and Criterios de Aceptación.
