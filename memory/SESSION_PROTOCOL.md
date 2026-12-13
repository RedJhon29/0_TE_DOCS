# Protocolo de sesión — Thimpson Express

## Al iniciar
0. Leer `R11_Blueprint_Ingenieria_Extensibilidad.html` (estructura y reglas) y, si el prompt es manual,
   copiar la plantilla de `R06_Playbook_Prompts.html`.
1. Leer `memory/PROJECT_MEMORY.md`.
2. Leer `memory/OPEN_QUESTIONS.md`.
3. Leer la etapa en curso y su bitácora.
4. Confirmar el prompt a ejecutar (construcción / endurecimiento / auditoría).

## Durante
- Anotar decisiones en `memory/DECISIONS_LOG.md`.
- Anotar desvíos y lecciones en `memory/LESSONS_LEARNED.md`.
- Una etapa por sesión. Un prompt por sesión.

## Al cerrar
1. Actualizar `memory/PROJECT_MEMORY.md`.
2. Actualizar la bitácora de la etapa.
3. Actualizar `R01_Matriz_Trazabilidad.html` si cambió el alcance.
4. Ejecutar `python tools/build_docs.py` si se tocó documentación.
5. Commit atómico con mensaje Conventional Commits.

## Regla
Nunca cerrar una sesión dejando el repositorio en estado no desplegable.
