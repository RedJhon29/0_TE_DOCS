# Matriz de Entornos del Ecosistema Thimpson Express

## Objetivo
Definir y documentar todos los entornos del sistema, sus variables de entorno, puertas de calidad y políticas de gestión.

## Lista de Entornos

| Entorno | Propósito | Estado | Variables Críticas |
|---------|-----------|--------|-------------------|
| `local` | Desarrollo local | ✅ Activo | `DB_CONNECTION`, `DB_HOST`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD`, `APP_URL=http://localhost:8000` |
| `staging` | Pre-producción | ⚠️ Pending | Igual que local, con URL propia |
| `production` | Producción | 🟡 Pending | `APP_URL=https://api.thimpson.io` |
| `testing` | Pruebas automatizadas | ⚠️ Pending | `DB_DATABASE=testing`, `BCRYPT_ROUNDS=4` |

## Variables de Entorno Obligatorias

### Base de Datos
- `DB_CONNECTION=pgsql` - Motor de base de datos
- `DB_HOST=localhost` - Host de la base de datos
- `DB_PORT=5432` - Puerto PostgreSQL
- `DB_DATABASE=thimpsonexpress` - Nombre de la base de datos
- `DB_USERNAME=postgres` - Usuario
- `DB_PASSWORD=` - Contraseña (vacío por defecto en local)

### Aplicación
- `APP_NAME=Thimpson Express` - Nombre de la aplicación
- `APP_ENV=local|staging|production` - Entorno actual
- `APP_KEY=` - Clave de cifrado (generada por `php artisan key:generate`)
- `APP_DEBUG=true|false` - Modo debug
- `APP_URL=http://localhost:8000` - URL base

### Multi-tenancy
- `TENANT_ID=uuid` - ID del tenant actual (en desarrollo/local)
- `TENANT_NAME=Nombre del Negocio` - Nombre descriptivo

### Seguridad
- `BCRYPT_ROUNDS=12` - Redondeos para hashing de contraseñas
- `LOG_LEVEL=debug|info|warning|error` - Nivel de logging

### Servicios Externos
- `MAIL_DRIVER=smtp` - Driver de correo
- `MAIL_HOST=smtp.mailtrap.io` - Host SMTP (desarrollo)
- `MAIL_PORT=2525` - Puerto SMTP (desarrollo)
- `MAIL_USERNAME=null` - Usuario SMTP
- `MAIL_PASSWORD=null` - Contraseña SMTP

## Puertas de Calidad

### Definición de Ready (DoR) - Entorno
- [ ] Variables de entorno críticas definidas en `.env`
- [ ] `phpstan analyse --level=8` sin errores
- [ ] `composer audit` sin vulnerabilidades críticas
- [ ] Migraciones corredas en base de datos
- [ ] Feature flags revisados

### Definición de Done (DoD) - Entorno
- [ ] Todas las variables en `.env.example` documentadas
- [ ] Matriz de compatibilidad de entornos actualizada
- [ ] Runbooks de rollback documentados
- [ ] Secretos verificados que no están en el repositorio
- [ ] Scripts de migración de entorno probados

## Migración de Entornos

### De local a staging
1. Copiar `.env` a `.env.staging`
2. Actualizar `APP_URL` y variables de base de datos
3. Ejecutar `php artisan config:cache`
4. Ejecutar `php artisan migrate --force`
5. Verificar `phpstan analyse --level=8` pasa

### De staging a production
1. Revisar diferencias `.env.staging` vs `.env.production`
2. Aplicar feature flags `config/flags.php`
3. Ejecutar migración expand/contract si es necesario
4. `php artisan migrate --force`
5. Desplegar con estrategia de despliegue azul-verde
6. Verificar salud del sistema

## Feature Flags
- `config/flags.php` controla qué features están activos por entorno
- Lo incompleto se despliega apagado (`'active' => false`)
- Nunca se despliega en rama eterna sin flag
- Flags obligatorios antes de release:
  - `legal_compliance` - Cumplimiento de leyes de datos
  - `performance_optimized` - Optimizaciones activadas
  - `monitoring_enabled` - Sentry/OpenTelemetry activado