# Convenciones de Git para Thimpson Express

## Ramas
- `main`: Rama principal, siempre estable. Solo merge de release branches.
- `feature/<short-description>`: Branches cortas para nuevas funcionalidades.
- `release/<version>`: Branches de release hacia producción.
- `hotfix/<issue>`: Parches de emergencia sobre `main`.

## Commits
- Usar **Conventional Commits**: `tipo: descripción`
- Tipos permitidos: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- Ejemplo: `feat: agregar endpoint /api/v1/pedidos con RLS`
- Ejemplo: `fix: corregir typo en documentación E00`
- No commitear archivos `.env` con credenciales reales.
- No commitear secretos, keys JWT, o tokens de API.

## Archivos Autorizados por Etapa
Cada etapa define en su prompt los archivos autorizados (máximo 12 archivos nuevos).
- Ejemplo: `P-00-B.md` autoriza máximo 8 archivos nuevos.
- El agente debe ejecutar los pasos de verificación al final del prompt.

## Flujo de Merge
1. Crear branch `feature/...` desde `main`
2. Desarrollar y comitar cambios
3. Ejecutar verificaciones: `phpstan`, `composer audit`, tests
4. Crear Pull Request contra `main`
5. Revisión por pares obligatoria
5. Merge squash a `main`
6. Actualizar `memory/PROJECT_MEMORY.md` en el mismo commit
7. Actualizar bitácora de etapa en el mismo commit

## Convenios de Mensajes
- Máximo 12 archivos nuevos por tarea
- Máximo 400 líneas netas nuevas por tarea
- Si se excede, dividir la tarea y pedir confirmación antes de continuar
- Si el cambio afecta más de 3 módulos, replantear diseño antes de escribir código