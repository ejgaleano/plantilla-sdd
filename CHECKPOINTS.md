# CHECKPOINTS — Evaluación del estado final

> En un sistema multi-agente no se evalúa el camino, se evalúa el destino.
> El `reviewer` recorre esta lista y rechaza si queda algo relevante sin cumplir.

## C1 — Arnés completo
- [ ] Existen `AGENTS.md`, `init.sh`, `feature_list.json`, `progress/current.md`.
- [ ] Existen los 4 docs de `docs/`.
- [ ] `./init.sh` termina con exit code 0.

## C2 — Estado coherente
- [ ] Como mucho una feature en `in_progress`.
- [ ] Toda feature `done` tiene tests que pasan.
- [ ] `progress/current.md` describe solo la sesión activa.

## C3 — Arquitectura respetada
- [ ] `src/` solo tiene los módulos previstos en `docs/architecture.md` o en un `design.md` aprobado.
- [ ] Toda dependencia externa está justificada en el spec que la introduce.
- [ ] No hay `print()` de depuración ni TODOs sin contexto.

## C4 — Verificación real
- [ ] Cada módulo de `src/` tiene su archivo de tests.
- [ ] Los tests no llaman servicios externos reales.
- [ ] La suite muestra más de 0 tests y todos verdes.

## C5 — Spec Driven Development
- [ ] Toda feature `spec_ready`, `in_progress` o `done` tiene `specs/<name>/` con los 3 archivos.
- [ ] `requirements.md` usa EARS estricto.
- [ ] Toda feature `done` tiene todas sus tareas en `[x]`.
- [ ] Cada `R<n>` tiene al menos un test.

## C6 — Arnés Linear + GitHub (si aplica)
- [ ] Todo commit no trivial lleva `Refs <KEY>-N` y ninguno usa `Closes/Fixes/Resolves`.
- [ ] `pre-commit install` está activo.
- [ ] Ningún secreto está en el código.
- [ ] Todo issue cerrado pasó por `/close-issue`.
