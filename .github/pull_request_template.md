# Pull Request Template — Thimpson Express

## Descripción
Breve descripción de los cambios realizados en este Pull Request.

## Tipo de Cambio
¿Qué tipo de cambio introducen? Marque la casilla correspondiente.

- [ ] **feat**: Nueva funcionalidad
- [ ] **fix**: Corrección de bug
- [ ] **docs**: Actualización de documentación
- [ ] **style**: Formato, espacios en blanco, punto medio (no afecta el significado del código)
- [ ] **refactor**: Refactorización de código existente
- [ ] **test**: Adición de pruebas o corrección de pruebas existentes
- [ ] **chore**: Tareas de mantenimiento

## Checklist Obligatorio

### Código
- [ ] `phpstan analyse --level=8` pasa sin errores
- [ ] `composer audit` sin vulnerabilidades nuevas
- [ ] Pruebas unitarias/integración aplicables: `php artisan test` o `vendor/bin/phpunit` pasa
- [ ] No hay secretos ni credenciales en el diff
- [ ] Código sigue convenciones PSR-12 + Laravel Pint
- [ ] Si agrega nuevas tablas/columnas: migration incluye `tenant_id` y `softDeletes()` cuando corresponde

### Convenciones
- [ ] Commits con formato Conventional Commits
- [ ] Archivos nuevos autorizados en el prompt de la etapa (máx. 12)
- [ ] Líneas netas nuevas máx. 400 por tarea
- [ ] No hay merge commits en el diff
- [ ] Branch name follows convention: `feature/...` o `fix/...`

### Legal y Cumplimiento
- [ ] Revisado marco legal nicaragüense si toca datos personales (Ley 787)
- [ ] Si toca API/BD: revisado R03 Diccionario de Datos
- [ ] Si toca nuevos endpoints: coherente con OpenAPI/R02
- [ ] Review de RLS/tenancy si aplica

### Accesibilidad y Usabilidad
- [ ] Si toca frontend: revisado contraste, esquinas cuadradas, paleta `#FBB03B`, negro, teal `#0B1F22`
- [ ] Si toca prompts: verificado protocolo de 14 bloques

## Descripción Detallada
Por favor describa qué cambios realiza y por qué. Incluya:
- El problema que resuelve o la funcionalidad que agrega
- El enfoque tomado y por qué
- Cualquier decisión arquitectónica relevante
- Cómo probar los cambios

## Checklist Adicional (opcional pero recomendado)

### Nuevos Endpoints
- [ ] Endpoint documentado en OpenAPI (`docs/openapi.yaml`)
- [ ] Endpoint cataloga en R02_Contratos_API.html
- [ ] Superficie contractual coherente con R02

### Base de Datos
- [ ] Migración nueva agregada (no destructive)
- [ ] Migración incluye `if not exists` o manejo adecuado
- [ ] Se actualizó `docs/index.json` si toca `endpoints`
- [ ] `VERSIONES.md` actualizado si toca versión

### Frontend/UI
- [ ] Paleta de colores consistente (`#FBB03B`, negro, teal `#0B1F22`)
- [ ] Esquinas cuadradas (no redondeadas a menos que sea diseño intencional)
- [ ] Componentes responsivos

## Revisiones Solicitadas
@nombre-del-revisor

## Comentarios Adicionales
(Cualquier otro comentario relevante)