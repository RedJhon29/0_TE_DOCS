# Git y flujo de trabajo — Thimpson Express

> Documento de gobierno · E00 · v2.5.0 · 2026-12-17

## Propósito
Definir el flujo de Git, ramas, commits y revisiones para los 8 repositorios. Objetivo: historial trazable, `main` siempre desplegable.

## Ramas
- `main`: estable y desplegable. Sin commits directos; solo merges por PR aprobada.
- `feature/<etapa>-<descripcion-corta>`: nueva funcionalidad (ej. `feature/e00-gobierno-docs`).
- `fix/<etapa>-<descripcion-corta>`: corrección.
- `hotfix/<descripcion-corta>`: corrección urgente sobre producción.
- `release/<version>`: preparación de liberación (cuando aplique).

Reglas: ramas cortas, vida breve, rebase/actualización frecuente desde `main`; borrar tras merge.

## Conventional Commits (obligatorio)
Formato: `tipo(alcance): resumen en español`

Tipos permitidos:
- `feat`: funcionalidad nueva.
- `fix`: corrección de defecto.
- `docs`: documentación.
- `style`: formato (sin cambio lógico).
- `refactor`: refactor sin cambiar comportamiento.
- `test`: pruebas.
- `chore`: mantenimiento/herramientas.
- `build`/`ci`: build o integración continua.

Ejemplos:
- `docs(e00): agregar mapa de plataformas y matriz de entornos`
- `feat(api): agregar endpoint de creación de pedidos`

## Pull Requests
- Una PR = un propósito. Referenciar etapa/tarea (E00, T-00.x).
- Plantilla obligatoria (`.github/pull_request_template.md`).
- Revisión de al menos 1 par antes de merge (CEO/arquitecto para cambios de contrato/gobierno).
- CI en verde antes de merge (lint, phpstan, tests cuando existan).
- Squash merge preferido para mantener historial limpio; mensaje final en Conventional Commit.

## Protecciones de `main` (política)
- Requerir PR + revisión + checks en verde.
- Prohibir force-push sobre `main`.
- Resolver conversaciones antes de merge.

## Versionado y releases
- SemVer para releases (`MAJOR.MINOR.PATCH`); corpus/docs usa la versión del corpus (hoy v2.5.0).
- Tag anotado por release: `vX.Y.Z`.
- Cambios de contrato breaking → nueva versión de API (`/api/v2`) y ADR.

## Qué no se commitea
- Secretos, `.env`, llaves, tokens, dumps con datos reales, `vendor/`, `node_modules/`, archivos temporales.
- Datos personales en fixtures/logs.

## Trazabilidad
- Cada commit de código debe actualizar `memory/PROJECT_MEMORY.md` y la bitácora de la etapa en el mismo commit (AGENTS.md).
- Decisiones arquitectónicas: ADR nuevo (nunca editar uno existente en silencio).
