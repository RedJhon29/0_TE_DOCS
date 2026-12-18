# Entornos y variables obligatorias — Thimpson Express

> Documento de gobierno · E00 · v2.5.0 · 2026-12-17

## Propósito
Definir la matriz de entornos y las variables de entorno obligatorias por servicio. Ningún secreto se versiona; este documento lista nombres y propósito (los valores viven fuera del repo).

## Matriz de entornos

| Aspecto | local | staging | production |
|---|---|---|---|
| Objetivo | Desarrollo y pruebas en máquina del equipo | Preproducción, datos de prueba, paridad con prod | Operación real (Ocotal → expansión) |
| API URL | `http://localhost:8080` (o puerto local) | `https://staging-api.<dominio>` | `https://api.<dominio>` |
| APP_URL (panel/web) | `http://localhost:8080` | URL staging del servicio | URL pública del servicio |
| BD | PostgreSQL local `thimpsonexpress` | PostgreSQL administrado (staging) | PostgreSQL administrado (prod) |
| Depuración | `APP_DEBUG=true` | `false` | `false` (prohibido en prod) |
| Logs | archivo/console, nivel debug | centralizados, nivel info | centralizados, nivel warning/info; sin PII |
| Correo/WhatsApp | sandbox/log | sandbox/cuenta prueba | credenciales reales (secret manager) |
| Datos | fixtures/semillas | datos sintéticos | datos reales (Ley 787) |
| Despliegue | manual | CI/CD a staging | CI/CD con aprobación; expand/contract |
| Acceso a secretos | `.env` local (ignorado) | secret manager CI | secret manager / vault |

## Variables de entorno obligatorias por servicio

> Regla: toda variable usada por un servicio DEBE estar listada aquí y en su `.env.example`. Prohibido hardcodear secretos.

### API Laravel (P2) — `2-ThimpsonExpressAPI`
| Variable | Oblig. | Propósito |
|---|---:|---|
| `APP_NAME` | sí | Nombre de la aplicación. |
| `APP_ENV` | sí | `local` \| `staging` \| `production`. |
| `APP_KEY` | sí | Clave de cifrado Laravel (generada). |
| `APP_DEBUG` | sí | Depuración (solo `true` en local). |
| `APP_URL` | sí | URL base de la API. |
| `APP_TIMEZONE` | sí | `UTC` (almacenamiento; presentación America/Managua). |
| `LOG_CHANNEL` | sí | Canal de logs. |
| `LOG_LEVEL` | sí | Nivel de log. |
| `DB_CONNECTION` | sí | `pgsql`. |
| `DB_HOST` | sí | Host PostgreSQL. |
| `DB_PORT` | sí | Puerto (5432). |
| `DB_DATABASE` | sí | `thimpsonexpress` (o la de entorno). |
| `DB_USERNAME` | sí | Usuario de BD (mínimo privilegio). |
| `DB_PASSWORD` | sí | Contraseña de BD (secreto). |
| `REDIS_HOST` | sí | Host Redis. |
| `REDIS_PASSWORD` | no | Contraseña Redis (vacío en local si no aplica). |
| `REDIS_PORT` | sí | Puerto Redis (6379). |
| `CACHE_STORE` | sí | `redis`. |
| `QUEUE_CONNECTION` | sí | `redis`. |
| `SESSION_DRIVER` | sí | Driver de sesión. |
| `BROADCAST_CONNECTION` | sí | `reverb` (tiempo real). |
| `REVERB_APP_ID` | sí | ID app Reverb. |
| `REVERB_APP_KEY` | sí | Llave pública Reverb. |
| `REVERB_APP_SECRET` | sí | Secreto Reverb. |
| `REVERB_HOST` | sí | Host Reverb. |
| `REVERB_PORT` | sí | Puerto Reverb. |
| `REVERB_SCHEME` | sí | `http`/`https`. |
| `FILESYSTEM_DISK` | sí | Disco de archivos. |
| `MAIL_MAILER` | sí | Driver de correo. |
| `MAIL_HOST` | sí | Host SMTP. |
| `MAIL_PORT` | sí | Puerto SMTP. |
| `MAIL_USERNAME` | no | Usuario SMTP (secreto). |
| `MAIL_PASSWORD` | no | Clave SMTP (secreto). |
| `MAIL_FROM_ADDRESS` | sí | Remitente. |
| `MAIL_FROM_NAME` | sí | Nombre remitente. |
| `WHATSAPP_CLOUD_API_TOKEN` | sí | Token WhatsApp Cloud API (secreto). |
| `WHATSAPP_PHONE_NUMBER_ID` | sí | ID número WhatsApp. |
| `WHATSAPP_VERIFY_TOKEN` | sí | Token verificación webhook. |
| `MAPS_API_KEY` | sí | Llave de mapas/geocodificación (secreto). |

### Panel Administrativo (P3) — `3-ThimpsonExpressPanelAdministrativo`
| Variable | Oblig. | Propósito |
|---|---:|---|
| `APP_NAME`, `APP_ENV`, `APP_KEY`, `APP_DEBUG`, `APP_URL` | sí | Básicas Laravel. |
| `DB_*` (las 6) | sí | Conexión PostgreSQL. |
| `REDIS_*`, `CACHE_STORE`, `QUEUE_CONNECTION`, `SESSION_DRIVER` | sí | Caché/colas/sesión. |
| `API_BASE_URL` | sí | URL base de P2 (`/api/v1`). |
| `API_TIMEOUT_SECONDS` | sí | Timeout de llamadas a API. |
| `BROADCAST_CONNECTION`/`REVERB_*` | sí | Tiempo real (mapa/estados). |
| `MAPS_API_KEY` | sí | Mapa operativo. |

### App Web Pública (P4) — `4-ThimpsonExpressAppWeb`
| Variable | Oblig. | Propósito |
|---|---:|---|
| `APP_NAME`, `APP_ENV`, `APP_KEY`, `APP_DEBUG`, `APP_URL` | sí | Básicas Laravel. |
| `DB_*` (las 6) | sí | Conexión PostgreSQL (sesiones/cms según diseño). |
| `REDIS_*`, `CACHE_STORE`, `QUEUE_CONNECTION`, `SESSION_DRIVER` | sí | Caché/colas/sesión. |
| `API_BASE_URL` | sí | URL base de P2 (`/api/v1`). |
| `BROADCAST_CONNECTION`/`REVERB_*` | sí | Seguimiento en tiempo real. |
| `MAPS_API_KEY` | sí | Mapas/seguimiento. |

### Panel de Negocios (P8) — `8-ThimpsonExpressPanelNegocios`
| Variable | Oblig. | Propósito |
|---|---:|---|
| `APP_NAME`, `APP_ENV`, `APP_KEY`, `APP_DEBUG`, `APP_URL` | sí | Básicas Laravel. |
| `DB_*` (las 6) | sí | Conexión PostgreSQL. |
| `REDIS_*`, `CACHE_STORE`, `QUEUE_CONNECTION`, `SESSION_DRIVER` | sí | Caché/colas/sesión. |
| `API_BASE_URL` | sí | URL base de P2 (`/api/v1`). |
| `BROADCAST_CONNECTION`/`REVERB_*` | sí | Estados/pedidos en tiempo real. |

### Apps móviles (P5, P6, P7) — React Native + Expo
| Variable | Oblig. | Propósito |
|---|---:|---|
| `API_BASE_URL` | sí | URL base de P2 (`/api/v1`). |
| `REVERB_HOST`/`REVERB_PORT`/`REVERB_APP_KEY`/`REVERB_SCHEME` | sí | Tiempo real. |
| `MAPS_API_KEY` | sí | Mapas/geolocalización. |
| `SENTRY_DSN` | no | Observabilidad (si se habilita). |
| `APP_ENV` | sí | `local` \| `staging` \| `production`. |

## Reglas
- `.env` nunca se commitea; solo `.env.example` con valores inertes.
- Rotación de secretos ante fuga; mínimo privilegio en credenciales de BD.
- `APP_DEBUG=false` y HTTPS obligatorio en staging/production.


## Cómo ejecutar linters/análisis (cuando exista código Laravel)

> Este repositorio (`0_TE_DOCS`) es documentación/herramientas; no hay `composer.json` ni esqueleto Laravel aquí.
> Los comandos siguientes aplican a los repos de aplicación (API/paneles) cuando tengan `composer.json`.

| Herramienta | Comando | Nota |
|---|---|---|
| Laravel Pint (formato PSR-12) | `./vendor/bin/pint` | Verificar sin cambiar: `./vendor/bin/pint --test` |
| PHPStan (análisis estático) | `./vendor/bin/phpstan analyse --memory-limit=1G` | Nivel configurado en `phpstan.neon` (nivel 8). |
| Pint + PHPStan (CI local) | `./vendor/bin/pint --test && ./vendor/bin/phpstan analyse --memory-limit=1G` | Ejecutar antes de PR. |

Requisito: PHP 8.5.12 parcheado y dependencias instaladas (`composer install`). No ejecutar Pint/PHPStan sobre código ajeno al repo.
