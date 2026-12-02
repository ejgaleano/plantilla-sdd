# Arquitectura — Qué significa "hacer un buen trabajo"

> Este documento define el estándar de calidad. El `reviewer` evalúa contra
> él. Si no está aquí ni en un `design.md` aprobado, no es un requisito.
>
> **Estado: plantilla.** La primera feature real confirma o cambia estas
> capas en su `design.md`. Actualiza este archivo cuando eso pase.

## Principios

1. **Capas pocas y explícitas.** Punto de partida sugerido:
   - **Dominio puro**: funciones sin I/O, testeables sin mocks.
   - **Integración**: el único lugar que habla con servicios externos
     (APIs, bases de datos, disco). Es lo que los tests mockean.
   - **Entrada**: CLI o script delgado que orquesta y no tiene lógica propia.

   No se agregan capas (servicios, repositorios, ORMs) sin una razón
   escrita en el `design.md` que la introduce.

2. **Solo librería estándar** salvo justificación en el spec. Si una
   dependencia entra, se declara en `requirements.txt`.

3. **Errores explícitos.** Excepciones con nombre del dominio, con una base
   común. Ninguna función devuelve `None` para indicar fallo.

4. **Lo mecánico se genera, lo de negocio se marca.** Lo que se deriva del
   spec se implementa completo. Lo que depende de una regla de negocio no
   documentada se deja como `# TODO(negocio)`, nunca inventado.

5. **Escrituras atómicas.** Todo archivo se escribe primero a un temporal y
   luego `os.replace()`.

## Qué NO hacer

- No usar `print()` para errores. Usa `sys.stderr` y un exit code distinto de 0.
- No mezclar I/O con lógica pura.
- No inventar reglas de negocio.
