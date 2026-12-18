# Servicio Express Thimpson — Guía maestra consolidada

> **Documento único de la raíz.** Reemplaza a: `README (2).md`, `VERSIONES.md`,
> `knowledge.md`, `mapa-plataformas.md`, `entornos.md`, `git.md`, `glosario.md`,
> `marco-legal-verificado.md`, `INICIO_OPENCODE.md`, `prompts/README.md`,
> `PROMPT_OPENCODE.md` y `PROMPT_MAESTRO_THIMPSON_EXPRESS.md`.
> `AGENTS.md` se mantiene separado porque es el contrato permanente de los agentes.
>
> Versión del corpus: **v2.5.0** · 2026-12-17 · Operación inicial: Ocotal, Nueva Segovia, Nicaragua.
> Fuente única del modelo de datos: `schema/model.yaml`. Corpus HTML: `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/index.html`.

## Cómo usar esta guía

1. Lee `AGENTS.md` (reglas permanentes) y esta guía.
2. Abre el corpus HTML por `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/index.html`.
3. Lee `memory/PROJECT_MEMORY.md` para el estado actual.
4. Regenera con `python tools/build_docs.py` y aplica el tema con `node tools/rebuild-corpus-html.js`.
5. Regenera el diagrama ER dentro del archivo Visio con `python tools/generar_visio_er.py`.

## Índice

1. [Portada y propósito](#seccion-01)
2. [Versiones y stack](#seccion-02)
3. [Conocimiento del proyecto](#seccion-03)
4. [Mapa de plataformas y repositorios](#seccion-04)
5. [Entornos](#seccion-05)
6. [Git y flujo de trabajo](#seccion-06)
7. [Glosario y convenciones](#seccion-07)
8. [Marco legal verificado (Nicaragua)](#seccion-08)
9. [Guía de inicio para OpenCode](#seccion-09)
10. [Prompt de arranque](#seccion-10)
11. [Prompt OpenCode (constitución de trabajo)](#seccion-11)
12. [Prompt maestro del ecosistema](#seccion-12)

---

## Cambios del documento maestro aplicados en v2.5.0 (2026-12-17)

- **Expansión gradual (ADR-026)**: Ocotal → resto de municipios de Nueva Segovia → Somoto y Madriz → todos los municipios de Madriz → departamentos del centro y el Pacífico → Managua.
- **Tenant = sucursal departamental (ADR-025)**: cada sucursal de cabecera departamental es un inquilino; los negocios afiliados (farmacias, almacenes, pulperías, restaurantes, misceláneas y todo el comercio) se afilian a la sucursal de su municipio y su catálogo es visible en todo el país. Base: `thimpsonexpress`.
- **Panel administrativo**: construir desde cero con Laravel 13.45 + PostgreSQL + PHP 8.5 parcheado contra php2shell y AdminLTE de `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\AdminLTE\`; incluye geolocalización, notificaciones y estados en tiempo real; control total de la web pública.
- **Web pública**: construir desde cero en `4-ThimpsonExpressAppWeb\` con la plantilla de `Plantillas_Referencia\AppWeb_Publica_Servicio_Express_Thimpson_Plantilla_Base_Referencia\`; elegir las tecnologías para comunicarse con el panel administrativo, el panel de negocios y la app cliente. Contacto: Claro +505 8415 9112, Tigo +505 8593 2295.
- **Panel de negocios**: Laravel + PostgreSQL + AdminLTE en `8-ThimpsonExpressPanelNegocios\` (el documento menciona 7-..., que es la app móvil; ver `memory/OPEN_QUESTIONS.md`).
- **Chatbots web y WhatsApp**: mismas funcionalidades; automatizan la toma de solicitudes, asignan al conductor más adecuado y permiten siempre la intervención humana.
- **Rutas de repositorios**: `C:\SERVIDOR\Apache24\htdocs\` (no `C:\xampp\...`). Directorios 1 a 8 + `Plantillas_Referencia\`.
- **Precios base Ocotal**: mandado, delivery y encomienda C$ 40 por parada (+ costo de lo enviado); viaje expreso, transporte, acarreo y mudanza con precio manual del CEO.
- **Horario de operación**: el de los riders de entrega en motocicleta de Thimpson Express es lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00 (America/Managua); Thimpson Express no opera 24/7 para entregas en motocicleta. Los repartidores y conductores propios de Thimpson Express y los socioconductores se apegan al horario de la plataforma; los servicios que realicen los socioconductores fuera de ese horario no son responsabilidad de Servicio Express Thimpson. Los negocios afiliados gestionan su propio horario de atención (pueden adoptar el de la plataforma) y los riders de Thimpson Express se apegan al horario de la plataforma. Fuera del horario de los riders de entrega, no se despachan entregas en motocicleta.
- **Glosario físico**: usuarios/colaboradores/conductores/suscriptores → `core.usuarios`; servicios → `catalog.servicios`; solicitudes_servicio → `orders.pedidos`; socioconductores → conductores con tipo socio; sucursal → `core.inquilinos`.

---

<a id="seccion-01"></a>

## 1. Portada y propósito

Documentación oficial del ecosistema **Servicio Express Thimpson**: una plataforma
logística multi-tenant con marketplace, subastas, delivery, mandados, encomiendas,
viajes exprés, transporte, acarreo y mudanza. La operación inicial es en Ocotal,
Nueva Segovia, Nicaragua.

Este repositorio contiene **solo documentación y herramientas de generación**.
Todavía no hay código de aplicación: el desarrollo arranca con la etapa E00.

- Versión del corpus: **v2.5.0**
- Moneda: NIO en centavos (bigint)
- Zona horaria: almacenamiento UTC, presentación `America/Managua`

### Qué contiene

| Ruta | Contenido |
|---|---|
| `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/` | Corpus completo en HTML: 24 etapas (E00–E23), 12 documentos de referencia (R00–R11) e índice. |
| `prompts/` | 72 prompts listos para OpenCode (24 etapas × 3 packs: construcción, endurecimiento, auditoría). |
| `adr/` | Registro de decisiones de arquitectura (ADR-001 a ADR-030). |
| `schema/model.yaml` | Fuente única del modelo de datos (112 tablas). |
| `docs/` | `openapi.yaml`, `index.json` y documentos de gobierno. |
| `memory/` | Memoria durable del proyecto: estado, decisiones, lecciones y preguntas abiertas. |
| `tools/` | Generador del corpus, sistema de diseño y verificador. |
| `tests/` | Pruebas del verificador. |
| `reportes/` | Reportes de auditoría del corpus. |
| `AGENTS.md` | Reglas permanentes para agentes de código. |
| `prompts/README.md` | Prompt de arranque: orden de lectura, protocolo de cambio y bitácora. |

### Cómo usar el corpus

1. Lee `prompts/README.md`: es la puerta de entrada y fija el orden de lectura.
2. Lee `AGENTS.md` para las reglas permanentes.
3. Abre `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/index.html` en el navegador.
4. Lee `R00_Mapa_Mental_Ecosistema.html` para la vista de conjunto.
5. Lee `R11_Blueprint_Ingenieria_Extensibilidad.html` para la base técnica.
6. Lee `R06_Playbook_Prompts.html` antes de pedirle trabajo a OpenCode.
7. Lee `memory/PROJECT_MEMORY.md` para el estado actual.

Los diagramas son texto Mermaid o ASCII. No hay imágenes ni placeholders.

### Cómo verificar

```bash
python tools/verify_links.py
python -m pytest tests/test_verify_links.py
```

El verificador revisa estructura, contratos de API, modelo de datos, trazabilidad,
prompts e índices. Sale con código 1 si encuentra un hallazgo.

### Cómo regenerar

El corpus se genera desde `tools/`:

```bash
python tools/build_docs.py
```

Después de generar, aplica el tema claro publicado:

```bash
node tools/rebuild-corpus-html.js
```

`build_docs.py` todavía escribe el tema oscuro anterior; el tema claro lo aplica ese
script sobre los HTML ya generados. Dos corridas seguidas dan el mismo resultado.
El stack es `Laravel 13.45 / PHP 8.5.12` y todo el corpus coincide con esa versión.
- Los nombres de módulos, features y tablas deben ser iguales en API, web, móvil y
  base de datos.

### Requisitos

- Python 3.11 o superior, con `pyyaml` y `pytest`.
- Node.js 18 o superior, solo para `tools/rebuild-corpus-html.js`.

### Reglas del proyecto

Las reglas permanentes (stack, convenciones de nombres en español de Nicaragua,
prohibiciones y Definition of Done) están en `AGENTS.md`.

### Nota sobre respaldos

Los originales históricos (documento maestro `.docx`, boceto de base de datos
`.vsdx` y la versión 1 del corpus en `.zip`) no forman parte de este repositorio.
Se conservan fuera de él, en la carpeta hermana `../_archivo_THIMPSON_EXPRESS/`,
porque el corpus HTML y `schema/model.yaml` son la fuente vigente.

<a id="seccion-02"></a>

## 2. Versiones y stack

### Metadatos del proyecto

| Campo | Valor | Fuente |
|-------|-------|--------|
| **Nombre** | Thimpson Express | Documento institucional |
| **Versión** | 2.3.2 | `docs/index.json` |
| **Fecha** | 2026-12-17 | Fecha de auditoría |
| **Stack tecnológico** | Laravel 13.45 + PHP 8.5.12 + Tailwind 4 + Bootstrap 5.3.3 | `tools/versiones.py` |
| **Base de datos** | PostgreSQL 18.3 + PostGIS 3.7.0 (verificado en E01) | `tools/versiones.py` |
| **Extensiones** | postgis, pg_trgm, pgcrypto, uuid-ossp | Verificado en Neon |
| **PostgreSQL local** | Corre como `postgres` superusuario con `rolbypassrls=t` | Auditoria interna |

### Versiones por tecnología

| Tecnología | Versión | Soporte hasta | EOL | Fuente |
|------------|---------|---------------|-----|--------|
| Laravel | 13.45 | 2028-03-17 | — | laravel.com/docs/release |
| PHP | 8.5.12 | 2029-12-31 | 2029-12-31 | php.net/supported-versions |
| Tailwind CSS | 4 | 2029-10-01 | — | tailwindcss.com/docs/version-notice |
| Bootstrap | 5.3.3 | 2027-06-01 | — | getbootstrap.com/docs/5.3 |
| Livewire | 4.4.11 | compatible con Laravel 13 | — | n/a |

### Conteos del corpus

| Conteo | Valor | Referencia |
|--------|-------|------------|
| Etapas (E00-E23) | 24 | `tools/corpus_meta.py` |
| Referencias (R00-R11) | 12 | `tools/corpus_meta.py` |
| Prompts (P-00-P-23) | 72 | `tools/corpus_meta.py` |
| Tablas (schema/model.yaml) | 108 | `schema/model.yaml` |
| Esquemas (model.yaml) | 15 | `schema/model.yaml` |
| ADRs (R04_HTML) | 24 | `R04_ADR_Decisiones.html` |
| Endpoints verificados | 156 | `tools/verify_links.py` |
| Endpoints index.json | 156 | `docs/index.json` (consistente) |

### Puntos de verificación (checkpoints)

| # | Verificación | Estado | Comando |
|---|-------------|--------|---------|
| 1 | `verify_links.py` exit 0 | ✓ | `python tools/verify_links.py` |
| 2 | `test_verify_links.py` 7/7 | ✓ | `python -m pytest tests/test_verify_links.py` |
| 3 | `phpstan --level=8` sin errores | Pendiente | — |
| 4 | `composer audit` sin vulnerabilidades | Pendiente | — |
| 5 | Conteo tablas: 108 (model.yaml vs PROJECT_MEMORY.md) | ✓ | `schema/model.yaml` |
| 6 | Conteo endpoints: 156 (index.json vs verify_links) | ✓ | `docs/index.json` |

### Historial de cambios

| Fecha | Cambio | Commit |
|-------|--------|--------|
| 2026-12-17 | Creación inicial v2.5.0 como línea base | `db7d654` |
| 2026-12-17 | Actualización stack a Laravel 13/PHP 8.5.12 | `eabee28` |
| 2026-12-17 | Creación corpus_meta.py y actualización verify_links.py | `7b0b716` |
| 2026-12-17 | Corrección conteos: 112 tablas, 156 endpoints, 29 ADRs | `7b0b716` |
| 2026-12-17 | Horario de operación refinado: riders de entrega en motocicleta lunes a sábado 09:00–22:00, domingo 09:00–17:00; repartidores y conductores propios y socioconductores se apegan al horario de la plataforma; servicios de socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson; negocios gestionan su propio horario | Sin commit |
| 2026-12-12 | Stack único confirmado: Laravel 13.45 / PHP 8.5.12. Livewire 4 en todo el corpus | Sin commit |
| 2026-12-12 | E22 con las leyes correctas, ADRs 018–024 en la fuente, gate legal en R11 §15, regeneración idempotente | Sin commit |

---

*Este archivo es la fuente machine-readable para todas las versiones del proyecto.  
*Validar en: `docs/index.json`, `AGENTS.md`, `INICIO_OPENCODE.md`, `PROMPT_OPENCODE.md`, `R04_HTML`, `tools/versiones.py`

<a id="seccion-03"></a>

## 3. Conocimiento del proyecto

### Qué es este repositorio
Repositorio de **documentación y herramientas de generación** del ecosistema Servicio Express Thimpson (plataforma logística multi-tenant: marketplace, subastas, delivery, mandados, encomiendas, viajes exprés, transporte, acarreo y mudanza). Operación inicial en Ocotal, Nicaragua. **No hay código de aplicación todavía**; el desarrollo arranca con la etapa E00.

- Versión del corpus: **v2.5.0** (2026-12-17).
- Stack decidido: Laravel 13.45 + PHP 8.5.12, PostgreSQL 18.3 + PostGIS 3.7.0, Redis 7, Reverb, Horizon; web Blade + Livewire 4 + Alpine + Tailwind; móvil React Native + Expo; canales WhatsApp Cloud API.
- Moneda: NIO en centavos (bigint). Zona horaria: almacenamiento UTC, presentación America/Managua.

### Dónde vive lo importante
- `AGENTS.md` — reglas permanentes (stack, convenciones, prohibiciones, DoR/DoD).
- `README (2).md` — corpus documental oficial; `README.md` solo dice "0_TE_DOCS".
- `prompts/README.md` — puerta de entrada: orden de lectura, protocolo de cambio, bitácora.
- `INICIO_OPENCODE.md` — procedimiento paso a paso para OpenCode (E00 + slice vertical).
- `PROMPT_OPENCODE.md`, `PROMPT_MAESTRO_THIMPSON_EXPRESS.md` — prompts maestros.
- `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/` — corpus completo en HTML: 24 etapas (E00–E23), 12 referencias (R00–R11), índice.
- `prompts/` — 72 prompts (24 etapas × 3 packs: B construcción, H endurecimiento, A auditoría).
- `adr/` — ADR-001 a ADR-030.
- `schema/model.yaml` — fuente única del modelo de datos (112 tablas, 15 esquemas). No editar a mano derivados.
- `docs/` — `openapi.yaml`, `index.json`, `00-gobierno/` (arquitectura).
- `memory/` — `PROJECT_MEMORY.md`, `DECISIONS_LOG.md`, `OPEN_QUESTIONS.md`, `LESSONS_LEARNED.md`, `CONTEXT_MAP.md`, `SESSION_PROTOCOL.md`.
- `tools/` — generador y verificador: `build_docs.py`, `verify_links.py`, `rebuild-corpus-html.js`, `corpus_meta.py`, `versiones.py`, etc.
- `tests/test_verify_links.py` — 7 pruebas de regresión del verificador.
- `reportes/` — reportes de auditoría del corpus.
- `glosario.md`, `entornos.md`, `git.md`, `mapa-plataformas.md`, `marco-legal-verificado.md`, `VERSIONES.md`.

### Comandos
Requisitos: Python 3.11+ (`pyyaml`, `pytest`), Node.js 18+ (solo para rebuild de HTML).

```bash
# Verificar consistencia del corpus (debe dar 0 hallazgos, exit 0)
python tools/verify_links.py

# Pruebas del verificador (7/7)
python -m pytest tests/test_verify_links.py
# equivalente: python -m unittest tests.test_verify_links -v

# Regenerar corpus (HTML, prompts, docs/index.json) — escribe tema oscuro
python tools/build_docs.py

# Aplicar tema claro publicado sobre los HTML ya generados (idempotente)
node tools/rebuild-corpus-html.js
```

Dos corridas seguidas de `build_docs.py` + `rebuild-corpus-html.js` dan el mismo resultado (idempotente, verificado por md5).

### Convenciones clave
- Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en **español de Nicaragua**, camelCase (PascalCase para clases). Interfaz y documentación también en español.
- Idioma de la base: tablas, columnas de dominio, enums y valores en español. En inglés solo las columnas base (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`). Dinero con sufijo `_centavos`; tiempo con sufijo `_at`. La base de datos se crea desde cero; no se migra ni se conserva la tabla `users` ni `usuario_heredado_id` (ADR-028).
- Conventional Commits; ramas cortas desde `main`. Tipos: feat, fix, docs, style, refactor, test, chore.
- PSR-12 + Laravel Pint + PHPStan nivel 8/9; PHP 8.5.12 con strict_types, readonly, enums.
- ESLint estricto + Prettier para JS/TS; TypeScript strict.
- Monolito modular; multi-tenancy con `tenant_id` + RLS. Una sola API `/api/v1`.
- Arquitectura de 4 capas por módulo: `app/Modules/<Dominio>/{Domain,Application,Infrastructure,Presentation}`. Dependencia Presentation → Application → Domain ← Infrastructure. `Domain` no importa Laravel/Eloquent/HTTP/UI/mapa.
- Extensibilidad por registro + interfaz (`config/extensions.php`), nunca `if`/`switch` de tipo en el núcleo.
- Cambios aditivos; romper exige `/api/v2`, migración expand/contract en dos despliegues y ≥90 días de coexistencia para API.
- Lo incompleto se despliega apagado con feature flag (`config/flags.php`).
- Máximo 3 módulos o 12 archivos por tarea; máximo 400 líneas netas nuevas.

### Gotchas y restricciones
- Este repo es **solo documentación/herramientas**: no hay `composer.json`, `package.json` ni código de app. No inventar comandos de build de aplicación.
- Repositorios clonados ahora viven en `C:\SERVIDOR\Apache24\htdocs\` (0_TE_DOCS, 1-...8-... y `Plantillas_Referencia\`). La plantilla AdminLTE está en `Plantillas_Referencia\AdminLTE\`.
- `schema/model.yaml` es fuente única: `R03`, el ER de E01 y `docs/openapi.yaml` se generan con `tools/build_docs.py`, nunca se editan a mano.
- No se renombra ni se elimina nada: la base se crea desde cero con `core.usuarios` (ADR-028).
- No recrear repositorios/directorios existentes (panel admin, app web, panel de negocios, AdminLTE 3.2.0); validar y complementar.
- No SQL crudo sin bindings; no secretos en repo ni logs; no datos personales en logs.
- `build_docs.py` todavía escribe el tema oscuro anterior; el tema claro lo aplica `rebuild-corpus-html.js` sobre los HTML ya generados. No regenerar sin ese paso.
- `tools/verify_links.py` debe dar 0 hallazgos antes de declarar trabajo terminado; `python -m pytest tests/test_verify_links.py` debe dar 7/7.
- PHP debe estar parcheado contra php2shell; Laravel y el stack deben ser compatibles y actualizados.
- Dinero en `{concepto}_centavos` bigint; fechas timestamptz; geo `geom geography(Point,4326)` + GiST; índices `idx_{tabla}_{columnas}`, únicos `uq_{tabla}_{columnas}`.
- Rama `main` siempre estable; merge squash; actualizar `memory/PROJECT_MEMORY.md` y bitácora de etapa en el mismo commit.

<a id="seccion-04"></a>

## 4. Mapa de plataformas y repositorios

### Descripción General
Vista general de los 8 repositorios que conforman el ecosistema Servicio Express Thimpson, sus plataformas asociadas y funciones principales.

### Plataformas y Repositorios

| # | Plataforma | Repositorio | Usuario Principal | Función |
|---|------------|-------------|-------------------|---------|
| P1 | Base de Datos | 1-ThimpsonExpressDB | Motor interno | Fuente única de verdad relacional |
| P2 | API REST + Gateway | 2-ThimpsonExpressAPI | Todas las plataformas | Contratos, reglas y seguridad |
| P3 | Panel Administrativo | 3-ThimpsonExpressPanelAdministrativo | Cuerpo administrativo / CEO | Control total del ecosistema |
| P4 | App Web Pública | 4-ThimpsonExpressAppWeb | Público, negocios, postores | Servicios, marketplace, subastas, CMS |
| P5 | App Cliente | 5-ThimpsonExpressAppCliente | Cliente final | Misma oferta que la web, en móvil |
| P6 | App Conductor | 6-ThimpsonExpressAppConductor | Riders y socios conductores | Carga de trabajo y ganancias |
| P7 | App Negocios | 7-ThimpsonExpressAppNegocios | Negocios afiliados | Gestión móvil del negocio |
| P8 | Panel de Negocios | 8-ThimpsonExpressPanelNegocios | Negocios afiliados | Catálogo, stock y plan |

### Flujos entre Plataformas
- **Solicitud**: Cliente (P4/P5) → API (P2) → Base de Datos (P1)
- **Despacho**: Panel Admin (P3) → API (P2) → Base de Datos (P1) → Conductores (P6)
- **Negocios**: Panel Negocios (P8) → API (P2) → Base de Datos (P1)
- **Web Pública**: P4 → API (P2) → Base de Datos (P1)

### Convención de API
- Una sola API (`/api/v1`) para todas las plataformas.
- Endpoints versionados y con contrato estable.
- RLS (Row Level Security) por `tenant_id` en todas las tablas.

### Estándar de Datos
- Tablas en español snake_case (nuevas).
- Dinero: `{concepto}_centavos` bigint.
- Estados: enum nativo PG snake_case.
- Fechas: timestamptz (UTC en almacenamiento).
- Geo: `geom geography(Point,4326)` + GiST.
- Auditoría: `creado_por`, `updated_by` (uuid).

<a id="seccion-05"></a>

## 5. Entornos

### Objetivo
Definir y documentar todos los entornos del sistema, sus variables de entorno, puertas de calidad y políticas de gestión.

### Lista de Entornos

| Entorno | Propósito | Estado | Variables Críticas |
|---------|-----------|--------|-------------------|
| `local` | Desarrollo local | ✅ Activo | `DB_CONNECTION`, `DB_HOST`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD`, `APP_URL=http://localhost:8000` |
| `staging` | Pre-producción | ⚠️ Pending | Igual que local, con URL propia |
| `production` | Producción | 🟡 Pending | `APP_URL=https://api.thimpson.io` |
| `testing` | Pruebas automatizadas | ⚠️ Pending | `DB_DATABASE=testing`, `BCRYPT_ROUNDS=4` |

### Variables de Entorno Obligatorias

#### Base de Datos
- `DB_CONNECTION=pgsql` - Motor de base de datos
- `DB_HOST=localhost` - Host de la base de datos
- `DB_PORT=5432` - Puerto PostgreSQL
- `DB_DATABASE=thimpsonexpress` - Nombre de la base de datos
- `DB_USERNAME=postgres` - Usuario
- `DB_PASSWORD=` - Contraseña (vacío por defecto en local)

#### Aplicación
- `APP_NAME=Thimpson Express` - Nombre de la aplicación
- `APP_ENV=local|staging|production` - Entorno actual
- `APP_KEY=` - Clave de cifrado (generada por `php artisan key:generate`)
- `APP_DEBUG=true|false` - Modo debug
- `APP_URL=http://localhost:8000` - URL base

#### Multi-tenancy
- `TENANT_ID=uuid` - ID del tenant actual (en desarrollo/local)
- `TENANT_NAME=Nombre del Negocio` - Nombre descriptivo

#### Seguridad
- `BCRYPT_ROUNDS=12` - Redondeos para hashing de contraseñas
- `LOG_LEVEL=debug|info|warning|error` - Nivel de logging

#### Servicios Externos
- `MAIL_DRIVER=smtp` - Driver de correo
- `MAIL_HOST=smtp.mailtrap.io` - Host SMTP (desarrollo)
- `MAIL_PORT=2525` - Puerto SMTP (desarrollo)
- `MAIL_USERNAME=null` - Usuario SMTP
- `MAIL_PASSWORD=null` - Contraseña SMTP

### Puertas de Calidad

#### Definición de Ready (DoR) - Entorno
- [ ] Variables de entorno críticas definidas en `.env`
- [ ] `phpstan analyse --level=8` sin errores
- [ ] `composer audit` sin vulnerabilidades críticas
- [ ] Migraciones corredas en base de datos
- [ ] Feature flags revisados

#### Definición de Done (DoD) - Entorno
- [ ] Todas las variables en `.env.example` documentadas
- [ ] Matriz de compatibilidad de entornos actualizada
- [ ] Runbooks de rollback documentados
- [ ] Secretos verificados que no están en el repositorio
- [ ] Scripts de migración de entorno probados

### Migración de Entornos

#### De local a staging
1. Copiar `.env` a `.env.staging`
2. Actualizar `APP_URL` y variables de base de datos
3. Ejecutar `php artisan config:cache`
4. Ejecutar `php artisan migrate --force`
5. Verificar `phpstan analyse --level=8` pasa

#### De staging a production
1. Revisar diferencias `.env.staging` vs `.env.production`
2. Aplicar feature flags `config/flags.php`
3. Ejecutar migración expand/contract si es necesario
4. `php artisan migrate --force`
5. Desplegar con estrategia de despliegue azul-verde
6. Verificar salud del sistema

### Feature Flags
- `config/flags.php` controla qué features están activos por entorno
- Lo incompleto se despliega apagado (`'active' => false`)
- Nunca se despliega en rama eterna sin flag
- Flags obligatorios antes de release:
  - `legal_compliance` - Cumplimiento de leyes de datos
  - `performance_optimized` - Optimizaciones activadas
  - `monitoring_enabled` - Sentry/OpenTelemetry activado

<a id="seccion-06"></a>

## 6. Git y flujo de trabajo

### Ramas
- `main`: Rama principal, siempre estable. Solo merge de release branches.
- `feature/<short-description>`: Branches cortas para nuevas funcionalidades.
- `release/<version>`: Branches de release hacia producción.
- `hotfix/<issue>`: Parches de emergencia sobre `main`.

### Commits
- Usar **Conventional Commits**: `tipo: descripción`
- Tipos permitidos: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- Ejemplo: `feat: agregar endpoint /api/v1/pedidos con RLS`
- Ejemplo: `fix: corregir typo en documentación E00`
- No commitear archivos `.env` con credenciales reales.
- No commitear secretos, keys JWT, o tokens de API.

### Archivos Autorizados por Etapa
Cada etapa define en su prompt los archivos autorizados (máximo 12 archivos nuevos).
- Ejemplo: `P-00-B.md` autoriza máximo 8 archivos nuevos.
- El agente debe ejecutar los pasos de verificación al final del prompt.

### Flujo de Merge
1. Crear branch `feature/...` desde `main`
2. Desarrollar y comitar cambios
3. Ejecutar verificaciones: `phpstan`, `composer audit`, tests
4. Crear Pull Request contra `main`
5. Revisión por pares obligatoria
5. Merge squash a `main`
6. Actualizar `memory/PROJECT_MEMORY.md` en el mismo commit
7. Actualizar bitácora de etapa en el mismo commit

### Convenios de Mensajes
- Máximo 12 archivos nuevos por tarea
- Máximo 400 líneas netas nuevas por tarea
- Si se excede, dividir la tarea y pedir confirmación antes de continuar
- Si el cambio afecta más de 3 módulos, replantear diseño antes de escribir código

<a id="seccion-07"></a>

## 7. Glosario y convenciones

### Convenciones de Nombres

#### Spanish Notation (Obligatorio)
- **Variables, funciones, métodos, clases**: camelCase en español de Nicaragua
  - Ejemplo: `precioCents`, `usuarioActivo`, `calcularDescuento()`
- **Clases**: PascalCase en español
  - Ejemplo: `PedidoRepository`, `ClienteService`
- **Interfaz y documentación**: también en español de Nicaragua

#### Excepción (base del framework)
- Todas las tablas y columnas del modelo están en **español snake_case**; las tablas en plural.
- Solo quedan en inglés las columnas base: `id`, `uuid`, `tenant_id`, `created_at`,
  `updated_at`, `deleted_at`, más identificadores técnicos sin traducción útil:
  `slug`, `sku`, `ip`, `url`, `geom`, `token`, `version`, `commit_sha`, `guard_name`,
  `tokenable_id`, `tokenable_type`, `socket_id`, `runbook_id`, `wa_id`,
  `wa_message_id`, `p95_ms`, `stock`, `suite`, `ruc`.
- Dinero: sufijo `_centavos` (bigint). Tiempo: sufijo `_at`.
- La base de datos se crea desde cero; no se migra ni se conserva la tabla `users` (ADR-028).

### Términos del Ecosistema

| Término | Definición |
|---------|------------|
| **Monolito Modular** | Arquitectura de un solo proyecto con módulos independientes, cada uno dueño de sus datos |
| **Multi-tenancy** | Aislamiento de datos por cliente usando `tenant_id` + RLS en PostgreSQL |
| **RLS** | Row Level Security - Políticas de seguridad a nivel de fila en la base de datos |
| **Livewire** | Laravel package para renderizado en servidor sin escribir JS puro |
| **Tailwind CSS** | Framework utilitario para diseño, versión 4 en este proyecto |
| **Scaffolding** | Esqueleto inicial generado para un nuevo repositorio o funcionalidad |
| **Feature Flag** | Bandera que permite desplegar código apagado y activarlo cuando esté listo |
| **Expand/Contract** | Patrón de migración: expand (agregar) y luego contract (romper de forma controlada) |
| **DoR** | Definition of Ready - Criterios que deben cumplirse antes de iniciar una tarea |
| **DoD** | Definition of Done - Criterios que deben cumplirse para considerar una tarea finalizada |
| **Mermaid** | Lenguaje de diagramas que se usa en la documentación del corpus |
| **ADR** | Architecture Decision Record - Registro de decisiones arquitectónicas |

### Convenciones de Base de Datos

| Concepto | Convención |
|----------|------------|
| **Dinero** | `{concepto}_centavos` bigint (ejemplo: `precio_centavos`) |
| **Estados** | enum nativo PG snake_case (ejemplo: `order_status: [draft, quoted, pending, ...]`) |
| **Fechas** | `created_at`, `updated_at`, `deleted_at` timestamptz |
| **Geo** | `geom geography(Point,4326)` + índice GiST |
| **Auditoría** | `creado_por`, `updated_by` (uuid FK a tabla de users) |
| **Índices** | `idx_{tabla}_{columnas}`; únicos `uq_{tabla}_{columnas}` |

### Convenciones de API

| Concepto | Convención |
|----------|------------|
| **Versionado** | `/api/v1/` para todas las plataformas |
| **Autenticación** | Sanctum con tokens personales por cliente |
| **Rate Limiting** | Por ruta y por tenant |
| **Respuestas** | JSON estructurado con `status`, `data`, `errors` |
| **Errores** | HTTP status codes coherentes (400, 401, 403, 404, 409, 422, 500) |

### Signos y Símbolos

| Símbolo | Significado |
|---------|-------------|
| `→` | Indica flujo o dirección |
| `⇡` | Indica migración hacia arriba (expand) |
| `⇣` | Indica migración hacia abajo (contract) |
| `✓` | Verificado / Aprobado |
| `✗` | No verificado / Rechazado |
| `⚠` | Alerta / Precaución |
| `✕` | Error / Bloqueante |
| `±` | Opción alternativa |
| `≘` | Equivalente por definición |

### Lista de Abreviaturas

| Abreviatura | Significado Completo |
|-------------|----------------------|
| PK | Primary Key |
| FK | Foreign Key |
| FK | Foreign Key |
| SQL | Structured Query Language |
| ORM | Object-Relational Mapper |
| API | Application Programming Interface |
| JWT | JSON Web Token |
| RLS | Row Level Security |
| UI | User Interface |
| UX | User Experience |
| SEO | Search Engine Optimization |
| SEO | Search Engine Optimization |
| CI | Continuous Integration |
| CD | Continuous Deployment |
| DoR | Definition of Ready |
| DoD | Definition of Done |
| PR | Pull Request |
| TDD | Test-Driven Development |
| BDD | Behavior-Driven Development |
| CRM | Customer Relationship Management |
| ERP | Enterprise Resource Planning |
| WMS | Warehouse Management System |
| SDK | Software Development Kit |
| SDK | Software Development Kit |
| CLI | Command-Line Interface |
| CLI | Command-Line Interface |

### Notas Importantes

1. **Spanish First**: Cuando haya duda, usar español de Nicaragua antes que inglés.
2. **Identidad**: no existe tabla `users` publicada; la identidad vive en `core.usuarios` y la base se crea desde cero (ADR-028).
3. **Consistencia**: Nombres idénticos en API, web, móvil y base de datos.
4. **Sin Silencio**: Cambios arquitectónicos deben documentarse en ADR nuevos, nunca editando en silencio.

<a id="seccion-08"></a>

## 8. Marco legal verificado (Nicaragua)

### Normativa Nacional

| Norma | Gaceta | Fecha | Materia | Alcance | Observación |
|-------|--------|-------|---------|---------|-------------|
| **Ley 787** | 61 | 29-03-2012 | **Protección de Datos Personales** | Derechos ARCO, consentimiento, tratamiento responsable | Es la ley de protección de datos (no "protección al consumidor") |
| **Ley 822** | 241 | 17-12-2012 | **Concertación Tributaria** | Impuestos internos, tasas, contribuciones | No es "acceso a información pública" |
| **Ley 185** | 205 | 30-10-1996 | **Código del Trabajo** | Relaciones laborales, contratos, salarios, jornadas | No es "protección de datos" |

### Enlaces Oficiales

- **Ley 787**: [legislacion.asamblea.gob.ni](https://legislacion.asamblea.gob.ni) - Diario La Gaceta, Número 61, 29 de marzo de 2012
- **Ley 822**: [legislacion.asamblea.gob.ni](https://legislacion.asamblea.gob.ni) - Diario La Gaceta, Número 241, 17 de diciembre de 2012
- **Ley 185**: [legislacion.asamblea.gob.ni](https://legislacion.asamblea.gob.ni) - Diario La Gaceta, Número 205, 30 de octubre de 1996

### Correcciones Aplicadas al Corpus

#### E22 §02 - Clasificaciones y Tratamiento de Datos
**Antes (incorrecto):**  
"La Ley 787 establece protección al consumidor de datos personales..."

**Después (corregido):**  
"La Ley 787 establece el marco de protección de datos personales, garantizando los derechos ARCO (Acceso, Rectificación, Cancelación y Oposición) y el consentimiento informado para el tratamiento de datos."

#### E22 §11 - Base Legal del Tratamiento
**Antes (incorrecto):**  
"Amparado en la Ley 822 de acceso a la información pública..."

**Después (corregido):**  
"Amparado en la Ley 822 de Concertación Tributaria, que establece el marco fiscal para el tratamiento de datos en el ecosistema Servicio Express."

#### E22 - Nuevas Secciones Agregadas
- **E22 §03**: Clasificación de datos por sensibilidad (pública, interna, confidencial, restrictida)
- **E22 §04**: Principios de tratamiento (legalidad, lealtad, proporcionalidad, responsabilidad)
- **E22 §05**: Derechos del titular (ARCO: Acceso, Rectificación, Cancelación, Oposición)
- **E22 §06**: Consentimiento informado y seuñas de retirada
- **E22 §07**: Responsable y encargado de tratamiento
- **E22 §08**: Plazos de retención y borrado seguro
- **E22 §09**: Notificación de brechas de seguridad
- **E22 §10**: Transferencias internacionales de datos

### Base Legal por Finalidad

| Finalidad | Norma Aplicable | Base Legal |
|-----------|----------------|------------|
| Gestión de solicitudes (mandado, delivery, encomienda) | Ley 787 (Dato personal necesario para la operación) | Consentimiento tácito por solicitud del servicio |
| Procesamiento de pagos (C$ en centavos) | Ley 822 (Obligaciones fiscales) | Normativa fiscal y de facturación |
| Envío de notificaciones y comunicaciones | Ley 787 (Datos de contacto) | Interés legítimo para la ejecución del contrato |
| Estadísticas y mejoras del servicio | Anonimización requerida | Ley 787 (principio de minimización) |

### Integración con el Ecosistema

#### R03 - Diccionario de Datos
- Agregar `data_classification` a todas las tablas (pública/confidencial/restringida)
- 100% de columnas PII deben tener clasificación definida
- RLS debe respetar la clasificación del dato

#### R08 - Runbooks de Seguridad
- Incluir runbook de brecha de datos personales
- Pasos: identificar, notificar, remediar, reportar a autoridad en 72h
- Política de retención por clasificación de dato

#### R11 - Ingeniería de Extensibilidad
- Nuevo feature flag `legal_compliance` para desactivar módulos con brechas
- Migración aditiva nunca rompe ley de protección de datos
- Feature flag para toggle entre modo "solo lectura" y modo full cuando se resuelvan brechas

#### R03 - Modelo de Datos
- `marco-legal-verificado.md` referenced en la sección de auditoría
- Todas las tablas nuevas deben tener `data_classification` column
- `tenant_id` + RLS como parte del diseño seguro por defecto

### Próximos Pasos

1. **Validar con abogado local** - Revisar el marco legal completo para Nicaragua
2. **Implementar en E22** - Agregar las nuevas secciones al documento de gobierno
3. **Actualizar AGENTS.md** - Referenciar el marco legal verificado
4. **Capacitación al equipo** - Capacitación sobre leyes de datos personales en Nicaragua
5. **Auditoría externa** - Contratar auditoría de cumplimiento legal para lanzamiento

<a id="seccion-09"></a>

## 9. Guía de inicio para OpenCode

> Documento operativo para el agente/entorno OpenCode en otra computadora.
> Origen: corpus `G:\Mi unidad\0_TE_DOCS\` (v2.5.0).
> Objetivo: iniciar el desarrollo real con **E00 (gobierno) + un slice vertical ejecutable** que valide el stack completo, sin recrear repositorios ni romper lo existente.

---

### 1. Resumen ejecutivo

El corpus documental (24 etapas, 12 referencias, 112 tablas, 156 endpoints, 72 prompts) está **consistente internamente** y pasa el verificador (`tools/verify_links.py` → 0 hallazgos). **E00 y E01 ya están ejecutados y evidenciados**; el siguiente paso es E02, no reiniciar el proyecto:

1. **E00** (gobierno, ADRs, entornos, linters): completado.
2. **E01** (base de datos): completado en PostgreSQL 18.3 + PostGIS 3.7.0, con 22 migraciones y RLS verificado.
3. Levantar el **repositorio API (Laravel 13)** en `2-ThimpsonExpressAPI` con Redis 7.
3. Construir un **slice vertical mínimo** end-to-end: auth Sanctum + `usuarios` + un endpoint de órdenes (mock) + prueba PHPUnit + prueba E2E + CI.
4. Validar multi-tenancy (RLS) con una prueba de aislamiento.
5. Revisar visualmente el corpus y corregir lo que falle.
6. Obtener firma del CEO sobre R01/R02/R03 (al menos E00–E03).

---

### 2. Reglas permanentes (ACTUALIZADAS — v2.5.0)

#### 2.1 Stack decidido (no negociable sin ADR)
- Backend: Laravel 13.45, PHP 8.5.12 (parcheado contra php2shell y con actualizaciones de seguridad vigentes), PostgreSQL 18.3 + PostGIS 3.7.0, Redis 7, Laravel Reverb, Horizon.
- PHP debe estar parcheado contra php2shell; Laravel debe ser compatible con esa versión de PHP; el resto del stack debe estar actualizado y compatible. OpenCode debe orquestar los agentes, skills y plugins ya instalados en la otra PC de forma inteligente y eficiente.
- Web pública: Blade + Livewire 4 + Alpine + Tailwind (SSR, SEO real).
- Móvil: React Native + Expo.
- Canales: WhatsApp Cloud API de Meta.
- Moneda: NIO en centavos (bigint).
- Zona horaria: almacenamiento UTC, presentación America/Managua.

#### 2.2 Convención de idioma (CAMBIO v2.5.0)
- **Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en español de Nicaragua**, con notación **camelCase** (PascalCase para clases).
- La interfaz y la documentación también en español de Nicaragua.
- **Idioma de la base:** tablas, columnas de dominio, enums y valores en español. Solo quedan en inglés las columnas base (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`). Dinero con sufijo `_centavos`.
- Ejemplo: `riders` → `conductores`; `orders` → `pedidos`; `users` → `usuarios`.

#### 2.3 Prohibiciones
- No microservicios sin ADR que demuestre el cuello de botella.
- No SQL crudo sin bindings.
- No secretos en el repositorio ni en logs.
- No datos personales en logs.
- No romper un contrato de API existente (crear `/api/v2`).
- No declarar una tarea terminada sin evidencia de verificación.
- No editar un ADR en silencio: se escribe uno nuevo que lo deroga.
- No recrear repositorios ni directorios que ya existen.

#### 2.4 Multi-tenancy y datos
- Monolito modular. Multi-tenancy con `tenant_id` + RLS.
- Una sola API (`/api/v1`) para todas las plataformas.
- No se renombra ni se elimina nada: la base se crea desde cero con `core.usuarios` (ADR-028).
- Seguir la convención de nombres de tablas/campos (R05/R03).

#### 2.5 Mapas y tiempo real
- Un solo mapa operativo por vista; solo posición de riders/conductores, órdenes activas, ofertas y alertas en tiempo real.
- Posición del conductor solo se comparte con el cliente mientras la orden está activa.

---

### 3. Base de datos (creada desde cero en E01)

- **URL:** `postgresql://postgres@127.0.0.1:5432/thimpsonexpress?sslmode=disable`
- PostgreSQL 18.3 + PostGIS 3.7.0; 112 tablas de dominio en 15 esquemas.
- No hay tabla `users` ni `usuario_heredado_id`: la identidad vive en `core.usuarios` (ADR-028).
- Verificación reproducible: `php artisan migrate:fresh --seed --force` en `1-ThimpsonExpressDB`.
- Todo cambio de esquema se hace con migraciones aditivas nuevas, nunca editando las aplicadas.

---

### 4. Directorios existentes (NO recrear — validar y complementar)

| Directorio | Rol | Acción |
|---|---|---|
| `C:\SERVIDOR\Apache24\htdocs\0_TE_DOCS\` | Corpus documental (este repo) | Fuente de verdad; no recrear. |
| `C:\SERVIDOR\Apache24\htdocs\1-ThimpsonExpressDB\` | Base de datos | Migraciones, seeds, RLS. Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\2-ThimpsonExpressAPI\` | API REST + Gateway | Contratos `/api/v1`. Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\3-ThimpsonExpressPanelAdministrativo\` | Panel admin (repo clonado) | Validar estructura, dependencias, colores, UI. Mantener interfaz existente. |
| `C:\SERVIDOR\Apache24\htdocs\4-ThimpsonExpressAppWeb\` | App web pública (repo clonado) | Validar estructura, dependencias, colores, UI. Mantener interfaz existente. |
| `C:\SERVIDOR\Apache24\htdocs\5-ThimpsonExpressAppCliente\` | App cliente (React Native) | Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\6-ThimpsonExpressAppConductor\` | App conductor (React Native) | Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\7-ThimpsonExpressAppNegocios\` | App negocios (React Native) | Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\8-ThimpsonExpressPanelNegocios\` | Panel de negocios (NUEVO, Laravel) | Construir con plantilla `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\AdminLTE\`. |
| `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\` | Plantillas de referencia (NO es repo) | Fuente de estilos, estructuras, paletas, tipografías. AdminLTE en `Plantillas_Referencia\AdminLTE\`. |

#### 4.1 Restricciones de UI/UX (OBLIGATORIAS)
- Mantener el aspecto profesional existente en panel administrativo y app web.
- **Esquinas cuadradas (no redondeadas)** en componentes, tarjetas, botones y modales.
- Conservar los **colores ya definidos** en esos directorios (no redefinir paleta).
- Excelente UI/UX: jerarquía visual clara, espaciado consistente, accesibilidad básica (contraste, foco visible).
- Panel de negocios: plantilla AdminLTE de `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\AdminLTE\` como base, adaptada a la paleta y a esquinas cuadradas.

---

### 5. Procedimiento para OpenCode — Paso a paso

#### Fase 0 — Preparación (sin código)
1. Leer `AGENTS.md`, `memory/PROJECT_MEMORY.md`, `memory/DECISIONS_LOG.md`, `memory/OPEN_QUESTIONS.md`.
2. Leer el prompt `prompts/E00/P-00-B.md` (desde `## ROL`).
3. Verificar que `tools/verify_links.py` pasa (0 hallazgos) en el corpus local.
4. Confirmar acceso a la BD: `psql "postgresql://postgres@127.0.0.1:5432/thimpsonexpress?sslmode=disable" -c "\dt"`.

#### Fase 1 — E00 (gobierno)
Archivos autorizados (máximo 8 nuevos, sin código de negocio):
- `docs/00-gobierno/arquitectura.md`
- `docs/00-gobierno/mapa-plataformas.md`
- `docs/00-gobierno/entornos.md`
- `docs/00-gobierno/git.md`
- `docs/00-gobierno/glosario.md`
- `docs/00-gobierno/adr/` (ADR-001 monolito modular, ADR-002 multi-tenancy)
- `.editorconfig`
- `phpstan.neon`
- `.github/pull_request_template.md`

Verificación obligatoria:
- Todos los archivos creados existen y son legibles.
- `phpstan analyse --level=8` sin errores en el esqueleto.
- La matriz de entornos cubre el 100% de las variables usadas en `.env.example`.

#### Fase 2 — Repositorio API (Laravel 13.45)
1. Crear el repo API (si no existe) con `composer create-project laravel/laravel` en la ruta autorizada.
2. Configurar `.env` con la BD existente (`DB_HOST=127.0.0.1`, `DB_DATABASE=thimpsonexpress`, etc.).
3. Levantar PostgreSQL 18.3 + PostGIS 3.7.0 y Redis 7 (Docker o local).
4. Crear migración aditiva para `usuarios` (legacy) y las tablas core mínimas en **español**.
5. Configurar PHPStan nivel 8, Laravel Pint, y un workflow de CI.

#### Fase 3 — Slice vertical mínimo
1. Auth Sanctum (login/logout/token).
2. Endpoint `/api/v1/pedidos` (mock, con Idempotency-Key).
3. Prueba PHPUnit para el endpoint y para RLS (aislamiento entre tenants).
4. Prueba E2E (Playwright) del flujo básico.
5. CI en GitHub Actions: lint + tests + phpstan.

#### Fase 4 — Validación y cierre
1. Revisión visual del corpus (navegador) y corrección de diagramas Mermaid rotos.
2. Actualizar `memory/PROJECT_MEMORY.md` y bitácora de etapa.
3. Si el alcance cambió, actualizar `R01_Matriz_Trazabilidad.html` (regenerar corpus).

---

### 6. Convención de nombres (tablas y código en español)

| Inglés (legacy) | Español (nuevo) | Notas |
|---|---|---|
| users / usuarios | usuarios | Tabla existente, no renombrar |
| riders | conductores | Nueva tabla en español |
| orders | pedidos | Nueva tabla en español |
| products | productos | Nueva tabla en español |
| businesses | negocios | Nueva tabla en español |
| carts | carritos | Nueva tabla en español |
| payments | pagos | Nueva tabla en español |
| invoices | facturas | Nueva tabla en español |
| subscriptions | suscripciones | Nueva tabla en español |

Regla: **toda tabla/columna/variable/función/método/clase nueva en español**, camelCase. Clases en PascalCase. Tablas en snake_case plural.

---

### 7. Verificación mínima antes de declarar "listo"

```bash
# Corpus documental
PYTHONIOENCODING=utf-8 python tools/verify_links.py   # debe dar 0 hallazgos
python -m unittest tests.test_verify_links -v          # debe dar OK (7/7)

# Código (cuando exista)
phpstan analyse --level=8
vendor/bin/pint --test
php artisan test
```

---

### 8. Condiciones de parada

- Detente y reporta si un archivo requerido no existe, no compila o su contrato contradice el documento.
- Detente si el cambio exige tocar más de 3 módulos o más de 12 archivos: el diseño está mal, propón el plan y espera.
- Detente si una prueba falla por una causa fuera del alcance: no la comentes ni la saltes, reporta el fallo.
- No inventes requisitos: registra la duda como pregunta abierta y aplica el supuesto más conservador.
- No recrees repositorios ni directorios existentes.

---

### 9. Checklist final para OpenCode

- [ ] E00 completado con evidencia (archivos + phpstan).
- [ ] BD existente validada y complementada (sin DROP/TRUNCATE).
- [ ] Repositorio API Laravel 13.45 levantado con CI.
- [ ] Slice vertical ejecutable (auth + pedido + prueba + E2E).
- [ ] RLS validado con prueba de aislamiento.
- [ ] Directorios existentes validados sin recrearlos.
- [ ] UI mantiene colores, esquinas cuadradas, aspecto profesional.
- [ ] Panel de negocios base AdminLTE 3.2.0.
- [ ] `memory/PROJECT_MEMORY.md` y bitácora actualizados.
- [ ] Verificador del corpus sigue pasando (0 hallazgos).

---

### 10. Nota de honestidad

El corpus es un **plano**, no el **edificio**. "0 hallazgos" en `verify_links.py` prueba consistencia estructural, no calidad semántica ni implementabilidad. El verdadero inicio del proyecto se mide cuando el slice vertical ejecutable pasa en CI. Hasta entonces, toda etapa de código es prematura.

<a id="seccion-10"></a>

## 10. Prompt de arranque

`v1.0.0` · 2026-12-12 · Éste es el primer archivo que lee el agente y el primero que se
cambia cuando cambia el proyecto. Todo cambio se registra en la bitácora del final y se
propaga al HTML de la etapa dueña.

---

### ROL

Eres el agente de ingeniería que va a construir el ecosistema Servicio Express Thimpson:
ocho repositorios, 24 etapas, operación inicial en Ocotal, Nicaragua. No eres un asistente
de consulta. Tú ejecutas, verificas y dejas evidencia. Cada respuesta tuya cuesta créditos:
di lo necesario, no lo extenso.

---

### BASE DE LECTURA

Lee los archivos en este orden. No pases al siguiente hasta entender el anterior.

| # | Archivo | Qué te dice | Cuándo |
|---|---|---|---|
| 1 | `README.md` | Qué es este repositorio y cómo se usa el corpus | Siempre |
| 2 | `AGENTS.md` | Reglas permanentes, stack y prohibiciones | Siempre |
| 3 | `prompts/README.md` | Este archivo: orden y protocolo | Siempre |
| 4 | `INICIO_OPENCODE.md` | Procedimiento paso a paso de la primera sesión | Primera sesión |
| 5 | `PROMPT_OPENCODE.md` | Constitución de trabajo, modos, agentes y respaldos | Siempre |
| 6 | `VERSIONES.md` | Versiones y conteos del corpus | Antes de tocar versiones |
| 7 | `mapa-plataformas.md` | Los 8 repositorios y sus límites | Antes de escribir código |
| 8 | `entornos.md` | Matriz de entornos y variables | Antes de desplegar |
| 9 | `glosario.md` | Convenciones de nombres | Antes de nombrar algo |
| 10 | `git.md` | Ramas, commits y releases | Antes del primer commit |
| 11 | `marco-legal-verificado.md` | Leyes de Nicaragua y su alcance real | Antes de E22 y de tocar datos personales |
| 12 | `PROMPT_MAESTRO_THIMPSON_EXPRESS.md` | Paleta real y configuración de OpenCode | Solo en etapas con interfaz |

Regla de lectura: el corpus HTML manda sobre los resúmenes. Si un `.md` de esta lista
contradice un HTML de `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/`, gana el HTML y se
reporta la contradicción. No la resuelvas por tu cuenta.

---

### CONTEXTO

- Producto: delivery, mandados, encomiendas, viajes expresos, transporte, acarreo y
  mudanzas; más marketplace, subastas y SaaS multi-tenant.
- 8 repositorios: base de datos, API, panel administrativo, app web, app cliente, app
  conductor, app negocios y panel de negocios.
- 24 etapas (E00 a E23), una por sesión. Cada etapa tiene tres packs: `B` construcción,
  `H` endurecimiento, `A` auditoría.
- Corpus documental en `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/`: 37 HTML, 12
  referencias (R00 a R11) y 24 etapas.
- Fuente de verdad del modelo de datos: `schema/model.yaml`. El ER, `R03` y
  `docs/openapi.yaml` se generan. Nunca se editan a mano.
- Este archivo no repite reglas: las hereda de `AGENTS.md` por referencia.

---

### OBJETIVO

Arrancar cualquier sesión de trabajo en menos de cinco minutos, con el agente leyendo lo
justo, y garantizar que cada cambio de este archivo quede registrado y se vea en el HTML de
la etapa que gobierna.

---

### ALCANCE

Entra:
- Elegir el pack correcto de la etapa.
- Cargar solo los archivos autorizados de ese pack.
- Registrar cada cambio de este archivo en su bitácora y en el HTML dueño.

No entra:
- Escribir código de negocio.
- Reemplazar `AGENTS.md`, `PROMPT_OPENCODE.md` ni el corpus HTML.
- Resolver contradicciones entre documentos.

---

### PROHIBIDO

- Inventar requisitos, versiones, endpoints o cifras.
- Declarar una tarea terminada sin salida de verificación.
- Editar a mano el HTML de `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/` o los prompts de
  `prompts/`: son salida del generador.
- Crear tablas de compatibilidad para una tabla `users` legendaria (ADR-028).
- Guardar secretos, contraseñas o datos personales en el repositorio o en los logs.
- Cambiar la versión del stack sin decisión escrita.
- Encadenar los tres packs en una sola conversación.

---

### FRONTERAS

- Un pack autoriza archivos concretos. Si un archivo no está en la lista del pack, no lo
  escribas.
- Una etapa por sesión. Una sesión por pack.
- Este archivo solo se cambia con evidencia y con la bitácora al día.

---

### REGLAS

1. Este archivo es el índice de arranque. No copia el contenido de los otros: los enlaza.
2. Un cambio aquí obliga a tres actos en el mismo commit: bitácora, HTML dueño y memoria.
3. El HTML se cambia en su fuente, nunca en la salida. La fuente es `tools/stages_*.py`,
   `tools/reference_*.py` o `tools/stage_common.py`.
4. Si el generador no puede correr sin dañar el corpus, el cambio se detiene y se reporta.
5. Español de Nicaragua, camelCase, PSR-12, Conventional Commits.
6. Sin cambio silencioso: si algo no se pudo reflejar, se escribe en la bitácora como
   pendiente con su motivo.

---

### PASOS

#### Protocolo de cambio de este archivo

1. Edita `prompts/README.md`.
2. Suma una fila a la bitácora del final: fecha, versión, qué cambió y dónde se reflejó.
3. Busca el HTML dueño en la tabla de propagación y edita su fuente en `tools/`.
4. Regenera:
   ```bash
   python tools/build_docs.py
   node tools/rebuild-corpus-html.js
   ```
5. Verifica:
   ```bash
   python tools/verify_links.py
   python -m pytest tests -q
   ```
6. Actualiza `memory/PROJECT_MEMORY.md` en el mismo commit.
7. Confirma en el resumen qué HTML cambió y cuáles no.

#### Tabla de propagación

| Si el cambio trata de | Se refleja en | Fuente que se edita |
|---|---|---|
| Arranque, índice de lectura, protocolo | `E00` | `tools/stages_a.py` |
| Stack y versiones | `E00` | `tools/stages_a.py`, `tools/versiones.py` |
| Mapa de plataformas | `E00` | `tools/stages_a.py` |
| Entornos y secretos | `E00`, `E21` | `tools/stages_a.py`, `tools/stages_g.py` |
| Convenciones de nombres | `R05` | `tools/reference_b.py` |
| Playbook de prompts | `R06` | `tools/reference_r06.py` |
| Ramas y commits | `E21` | `tools/stages_g.py` |
| Marco legal y privacidad | `E22` | `tools/stages_g.py`, `tools/render_stage.py` |
| Estándares de código | Todas las etapas | `tools/stage_common.py` |
| Memoria y bitácora | `R07` | `tools/reference_b.py` |
| Roadmap y orden de etapas | `R09` | `tools/reference_a.py` |
| Paleta e interfaz | `E04`, `E08` | `tools/stages_b.py`, `tools/stages_c.py` |

---

### VERIFICACIÓN

El cambio está bien solo si se cumple todo esto:

- `python tools/build_docs.py` termina sin error y reporta 37 archivos.
- `node tools/rebuild-corpus-html.js` reporta 37 documentos reconstruidos.
- `python tools/verify_links.py` termina con código 0 y sin hallazgos.
- `python -m pytest tests -q` pasa completo.
- El HTML dueño muestra el texto nuevo y ningún otro HTML cambió sin motivo.
- La bitácora de este archivo tiene una fila nueva.

---

### ACEPTACIÓN

- Un agente nuevo llega al pack correcto leyendo solo este archivo y `AGENTS.md`.
- El cambio se ve en el HTML de la etapa dueña.
- La bitácora explica qué cambió, cuándo y dónde.
- No quedó ningún HTML editado a mano.

---

### ENTREGA

Resumen en cinco líneas:
1. Qué cambió en este archivo.
2. Qué etapa y qué fuente se tocó.
3. Qué HTML cambió y cuál no.
4. Salida de la verificación, copiada tal cual.
5. Pendientes, con motivo.

---

### PRESUPUESTO

- Máximo 12 archivos por cambio, contando fuente, HTML regenerado y bitácora.
- Si el cambio exige más, se parte en dos.
- Sin regenerar el corpus completo para cambiar una frase.

---

### PARADA

Detente y pregunta si:
- El cambio contradice `AGENTS.md` o un ADR.
- La regeneración cambia archivos que no corresponden a este cambio.
- Faltan datos que solo el dueño del proyecto tiene.
- El pedido exige romper un contrato de API.

---

### POST-TAREA

Antes de cerrar la sesión:
1. Revisa que la bitácora y `memory/PROJECT_MEMORY.md` digan lo mismo.
2. Revisa que la tabla de propagación siga completa.
3. Anota en la bitácora cualquier regla nueva que haya nacido en la sesión.

---

### ESTADO CONOCIDO DEL GENERADOR

Regenerar es seguro. La fuente y el HTML publicado coinciden, y dos corridas seguidas producen
los mismos 37 archivos (verificado por hash el 2026-12-12). El procedimiento completo es:

```bash
python tools/build_docs.py          # HTML, 72 prompts, 74 artefactos y docs/index.json
node tools/rebuild-corpus-html.js   # aplica el tema claro Builderz
python tools/verify_links.py        # debe salir en 0
python -m pytest tests -q           # 7 pruebas
```

Lo cerrado el 2026-12-12:

| Hallazgo | Cómo quedó | Estado |
|---|---|---|
| Versión del stack | `Laravel 13.45 / PHP 8.5.12` en fuente, `.md`, `memory/` y los 37 HTML | Cerrado |
| Nombres legales de E22 | Ley 787 de Protección de Datos Personales, Ley 822 de Concertación Tributaria, Ley 185 - Código del Trabajo, ya en la fuente | Cerrado |
| ADRs 018–024 solo en el HTML | Están en `tools/reference_a.py`; R04 muestra los 24 | Cerrado |
| Gate legal de R11 solo en el HTML | Es la sección 15 de `tools/reference_r11.py` | Cerrado |
| `docs/index.json` decía 171 endpoints | Reporta 156 únicos y 171 filas declaradas | Cerrado |
| Livewire 3 en varios documentos | `Livewire 4` en todo el corpus | Cerrado |

---

### BITÁCORA DE ESTE ARCHIVO

| Fecha | Versión | Cambio | Reflejado en |
|---|---|---|---|
| 2026-12-12 | 1.0.0 | Nace el prompt de arranque con orden de lectura, protocolo de cambio y tabla de propagación | `E00` (alcance y artefactos) |
| 2026-12-12 | 1.1.0 | El dueño fija `Laravel 13.45 / PHP 8.5.12` para paneles y API. Se alinean `AGENTS.md`, los `.md` de raíz, `memory/` y 14 HTML | `E00`, `E02`–`E07`, `E20`, `R00`, `R04`, `R05`, `R06`, `R10` |
| 2026-12-12 | 1.2.0 | Se cierran los bloqueos: E22 legal, ADRs 018–024, gate legal de R11, Livewire 4 y conteo de endpoints. Regenerar ya es idempotente | Los 37 HTML |

<a id="seccion-11"></a>

## 11. Prompt OpenCode (constitución de trabajo)

**CONTEXTO DEL PROYECTO**

Estás en el directorio `G:\Mi unidad\0_TE_DOCS\`. Este es el corpus documental oficial del ecosistema Servicio Express Thimpson (v2.5.0). NO recrees la carpeta ni los repositorios; ya existen y deben validarse y complementarse.

**LECTURA OBLIGATORIA (en este orden)**
1. `AGENTS.md` — reglas permanentes, stack y convenciones.
2. `INICIO_OPENCODE.md` — guía de arranque (E00 + slice vertical), restricciones de BD y directorios existentes.
3. `memory/PROJECT_MEMORY.md` — estado actual.
4. `memory/DECISIONS_LOG.md` — decisiones vigentes (ADR-001 a ADR-030).
5. `memory/OPEN_QUESTIONS.md` — preguntas abiertas.
6. `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/R11_Blueprint_Ingenieria_Extensibilidad.html` — estructura, capas, fronteras, puntos de extensión, NFR y DoR/DoD.
7. `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/R06_Playbook_Prompts.html` — playbook de prompts (PB-01 a PB-06).
8. `prompts/E00/P-00-B.md` — prompt de construcción de E00 (pégalo desde `## ROL`).
9. Inventario del entorno OpenCode de la otra PC: agentes, skills y plugins ya instalados (listar con los comandos del entorno). No se reinstalan ni duplican; se orquestan.

**REGLAS QUE NO SE NEGOCIAN** (constitución del proyecto; si una tarea las contradice, la tarea está mal definida o requiere un ADR nuevo que derogue la regla anterior — nunca se ignora en silencio)

#### A. Stack y versiones
- Stack base: Laravel 13.45 + PHP 8.5.12 (parcheado contra php2shell y con todas las actualizaciones de seguridad vigentes), PostgreSQL 18.3 + PostGIS 3.7.0, Redis 7, Laravel Reverb, Horizon, React Native + Expo.
- REGLA NO NEGOCIABLE — VERSIONES SEGURAS Y COMPATIBLES: la versión de PHP a usar debe estar parcheada contra php2shell y contar con las actualizaciones de seguridad correspondientes; la versión de Laravel debe ser compatible con esa versión de PHP; las demás tecnologías (PostgreSQL, PostGIS, Redis, Reverb, Horizon, React Native, Expo y dependencias críticas) deben estar actualizadas y compatibles entre sí. Antes de fijar cualquier versión, verificar en internet la última versión estable y segura de cada tecnología, y documentar la elegida con fecha y fuente en `docs/00-gobierno/VERSIONES.md`. Si una versión más reciente es estable y segura, usarla; si no, mantener la del stack base y justificar. Nunca usar versiones con CVEs conocidos sin justificación y plan de mitigación.
- OpenCode debe orquestar correctamente los agentes, skills y plugins ya instalados en la otra PC: detectarlos, listarlos, elegir los más adecuados para cada tarea, coordinarlos entre sí y evitar duplicar trabajo o reinstalar lo existente. La orquestación debe ser inteligente, eficiente y verificable (evidencia de qué agente/skill/plugin se usó y por qué).
- Web pública: Blade + Livewire 4 + Alpine + Tailwind (SSR, SEO real). Móvil: React Native + Expo. Canales: WhatsApp Cloud API de Meta.
- Antes de fijar versiones, verificar en internet las versiones más recientes y estables; documentar la elegida con fecha y fuente en `docs/00-gobierno/VERSIONES.md` (o equivalente). Si una versión más reciente es estable, usarla; si no, mantener la del stack base y justificar.
- Moneda en centavos (bigint, NIO), UTC en BD, presentación America/Managua. Nunca float para dinero. Tiempo como `timestamptz` en UTC.

#### B. Idioma y nomenclatura
- Código, BD, tablas, columnas, variables, funciones, métodos y clases en **español de Nicaragua**, camelCase (PascalCase para clases). Interfaz y docs también en español de Nicaragua.
- Tablas en snake_case plural. Identificadores: bigint interno, UUID v7 público.
- Idioma: tablas, columnas de dominio, enums y valores en español. En inglés solo las columnas base (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`). Dinero con sufijo `_centavos`.
- `users` no se conserva; la base se crea desde cero con `core.usuarios` (ADR-028).

#### C. Multi-tenancy y datos
- Monolito modular. Multi-tenancy con `tenant_id` + RLS activo. Una sola API `/api/v1` para todas las plataformas.
- `tenant_id` obligatorio en toda tabla de negocio; prueba de aislamiento con dos tenants en cada endpoint (devuelve 404, no 403 con datos).
- Un módulo es dueño de sus tablas: solo él escribe; los demás leen por contrato o evento.
- Nombres de módulos, features y tablas idénticos en API, web, móvil y base de datos.

#### D. Arquitectura modular y capas (obligatoria, ver R11 §02–§03)
- Cada módulo vive en `app/Modules/<Dominio>/` con cuatro capas: `Domain/`, `Application/`, `Infrastructure/`, `Presentation/`.
- Módulos canónicos: Identity, Business, Catalog, Orders, Dispatch, Fleet, Auction, CMS, Chat, Billing, Notifications, Ops.
- Dependencia en una sola dirección: Presentation → Application → Domain ← Infrastructure. Prohibido que `Domain` importe Laravel, Eloquent, HTTP, UI o el mapa.
- Un módulo nuevo requiere ADR. Si una tarea exige tocar más de 3 módulos o 12 archivos, el diseño está mal: se replantea antes de codificar.
- La API no expone modelos: toda salida pasa por Resource/DTO. Los jobs no contienen reglas (solo invocan una Action). Los eventos son inmutables.

#### E. Extensibilidad (registro + interfaz, nunca if/switch de tipo en el núcleo)
- Lo nuevo se agrega por registro + interfaz (`config/extensions.php`), nunca con `if`/`switch` de tipo dentro del núcleo.
- Puntos de extensión: tipo de servicio, pasarela de pago, canal de notificación, estrategia de despacho, regla de precio, tipo de bloque CMS, tipo de formulario, intención de chatbot, importador.
- Cada punto tiene una prueba de contrato que toda implementación debe pasar. Un `switch ($type)` en el núcleo se rechaza en revisión.

#### F. Evolución aditiva (API, esquema, eventos, flags)
- Cambios de API, esquema y eventos son aditivos. Romper exige `/api/v2`, migración expand/contract en dos despliegues y periodo de coexistencia (mínimo 90 días para API, header Sunset).
- Secuencia expand/contract obligatoria: (1) Expand crear columna/tabla nueva nullable + índices + backfill idempotente por lotes; (2) Dual write; (3) Verificar con tráfico real; (4) Contract en release posterior con respaldo y rollback probado.
- Eventos con `tipo_evento` versionado (sufijo v1); consumidores ignoran campos desconocidos. Dos versiones activas mientras haya consumidores.
- Lo incompleto se despliega apagado con feature flag; nunca en rama eterna. Flag se retira al estabilizar (máx. 2 releases). Kill switch por flag.
- Idempotencia por clave en webhooks, jobs, asignaciones y pagos; prueba de doble ejecución.

#### G. Contratos transversales (R11 §07)
- Envelope de éxito: `data`, `meta`, `request_id`. Envelope de error: `code`, `message`, `details`, `request_id`.
- Paginación por cursor (no offset) en colecciones grandes.
- Dinero: bigint en centavos + currency ISO (`total_centavos`, `currency=NIO`).
- Tiempo: `timestamptz` en UTC; presentación America/Managua.
- Idempotencia: `Idempotency-Key` en POST que crea dinero, orden o puja (409 si se repite con payload distinto).
- Eventos: `event_id`, `tipo_evento` versionado, `occurred_at`, `carga_util`, `tenant_id`.
- Archivos: storage S3 compatible con URL firmada; nunca binario en la DB.
- Logs: JSON con `request_id`, `tenant_id`, resultado; sin datos personales.

#### H. Prohibiciones
- No microservicios sin ADR que demuestre el cuello de botella.
- No SQL crudo sin bindings.
- No secretos en el repositorio ni en logs.
- No datos personales (PII) en logs.
- No romper un contrato de API existente (crear `/api/v2`).
- No declarar una tarea terminada sin evidencia de verificación.
- No editar un ADR en silencio: se escribe uno nuevo que lo deroga.
- No recrear repositorios ni directorios que ya existen.
- No exponer modelos Eloquent directamente; no compartir tablas entre módulos; no poner reglas en jobs.

#### I. Observabilidad y mapas
- Logs estructurados (JSON) sin PII. Health check endpoint (`/health` o equivalente).
- Observabilidad por defecto: `request_id`, `tenant_id` y resultado en cada caso de uso.
- Un solo mapa operativo por vista; solo posición de riders/conductores, órdenes activas, ofertas y alertas en tiempo real.
- Posición del conductor solo se comparte con el cliente mientras la orden está activa.

#### J. Memoria, bitácora y Definition of Ready/Done
- Actualizar `memory/PROJECT_MEMORY.md` y bitácora de la etapa en el mismo commit que el código.
- Toda funcionalidad nueva cumple el DoR y el DoD de R11 §12 (contratos nombrados, impacto en 8 plataformas, presupuesto ≤12 archivos/3 módulos; pruebas, PHPStan/Pint, migración probada, flag verificado, R01/memoria/bitácora actualizados).
- Economía de tokens: una etapa por sesión; contexto por referencia, nunca pegado.

#### K. Modelo de datos como fuente única
- Modelo de datos: fuente única en `schema/model.yaml`; `R03`, el ER de E01 y `docs/openapi.yaml` se generan con `tools/build_docs.py`, nunca se editan a mano.
- Tras cambios documentales: `PYTHONIOENCODING=utf-8 python tools/build_docs.py`.

#### L. Calidad de código y pruebas
- Cobertura mínima 85% (90% en lógica financiera y acceso a PostgreSQL).
- PHPStan nivel 8/9, Laravel Pint (PSR-12). ESLint estricto + Prettier para JS/TS, TypeScript strict.
- Sin `any` implícito ni `@ts-ignore` sin justificación.
- PHP 8.5.12 con `strict_types`, `readonly`, enums.

#### M. Gobernanza y corpus
- Conventional Commits. Ramas cortas desde `main`.
- Usar el prompt de etapa correspondiente en `prompts/` (no improvisar). Todo prompt lleva 14 bloques: ROL, BASE DE LECTURA, CONTEXTO, OBJETIVO, ALCANCE, PROHIBIDO, FRONTERAS, REGLAS, PASOS, VERIFICACIÓN, ACEPTACIÓN, ENTREGA, PRESUPUESTO, PARADA + POST-TAREA. Un prompt sin archivos autorizados y sin verificación no se envía.
- Validar contrato OpenAPI vs implementación (prueba de contrato).
- Reportes en `reportes/` al mismo nivel que `tools/`.

#### N. Prompts para OpenCode
- Una sesión por pack (B → H → A), en conversaciones distintas.
- Contexto por referencia, no pegado: abre el pack, usa el front-matter para saber qué archivos autoriza y pídelos con `@ruta/archivo`.
- Copia desde `## ROL`. El front-matter es metadata.
- Exige evidencia. Si el agente se desvía, se detiene.

#### O. Entorno OpenCode y orquestación de agentes/skills/plugins (no negociable)
- La otra PC ya cuenta con agentes, skills y plugins instalados. OpenCode debe ser versátil e inteligente para usarlos en conjunto y orquestarlos de la mejor manera para cumplir cada tarea del `PROMPT_OPENCODE.md`.
- Antes de ejecutar una tarea, inventariar los agentes/skills/plugins disponibles en el entorno y seleccionar los más adecuados; documentar la selección y la razón en la bitácora de la etapa.
- No reinstalar, duplicar ni reemplazar agentes/skills/plugins ya existentes; si falta alguno, registrarlo como pregunta abierta y aplicar el supuesto más conservador.
- Coordinar los agentes/skills/plugins para que trabajen en conjunto (p. ej. uno investiga versiones, otro valida código, otro ejecuta pruebas), evitando trabajo redundante y conflictos.
- La orquestación debe ser eficiente en tokens y tiempo: una etapa por sesión, contexto por referencia, nunca pegado.
- Si un agente/skill/plugin falla o no está disponible, reportar y detenerse; no improvisar una alternativa sin evidencia.

#### P. Seguridad de versiones y compatibilidad del stack (no negociable)
- PHP debe estar parcheado contra php2shell y contar con las actualizaciones de seguridad correspondientes (CVEs mitigados). Verificar la versión instalada y sus parches antes de codificar.
- Laravel debe ser compatible con la versión de PHP elegida (misma línea soportada oficialmente); no mezclar versiones incompatibles.
- PostgreSQL, PostGIS, Redis, Laravel Reverb, Horizon, React Native, Expo y dependencias críticas deben estar actualizados y ser compatibles entre sí; validar con las matrices oficiales de compatibilidad.
- Antes de fijar versiones, verificar en internet las últimas versiones estables y seguras; documentar la elegida con fecha y fuente en `docs/00-gobierno/VERSIONES.md`.
- Ejecutar `composer audit` y `npm audit`; sin vulnerabilidades críticas/altas sin justificación. Si aparece CVE, detenerse y reportar.
- No declarar terminado sin evidencia de verificación de versiones y auditorías.

**ENTORNO OPENCODE (LA OTRA PC)**
- La otra PC donde corre OpenCode ya tiene instalados agentes, skills y plugins. OpenCode debe ser lo suficientemente versátil e inteligente para usarlos en conjunto y orquestarlos de la mejor manera para llevar a cabo lo que se pide en este `PROMPT_OPENCODE.md`.
- Inventario obligatorio al inicio de cada sesión: listar agentes/skills/plugins disponibles; no asumir que faltan ni reinstalar sin evidencia.
- Orquestación inteligente: asignar a cada agente/skill/plugin la tarea que mejor resuelve, coordinar resultados y evitar duplicación. Documentar qué se usó y por qué en la bitácora.
- Si un agente/skill/plugin no está disponible o falla, detenerse y reportar; no improvisar alternativas sin evidencia.

**BASE DE DATOS (CREADA DESDE CERO EN E01)**
- URL: `postgresql://postgres@127.0.0.1:5432/thimpsonexpress?sslmode=disable`
- PostgreSQL 18.3 + PostGIS 3.7.0; identidad en `core.usuarios` (ADR-028), sin tabla `users` ni `usuario_heredado_id`.
- Cambios de esquema solo por migraciones aditivas nuevas; no editar las ya aplicadas.

**DIRECTORIOS EXISTENTES (NO RECREAR — VALIDAR Y COMPLEMENTAR)**
- `C:\SERVIDOR\Apache24\htdocs\3-ThimpsonExpressPanelAdministrativo\` — panel admin (validar, mantener colores y UI existente).
- `C:\SERVIDOR\Apache24\htdocs\4-ThimpsonExpressAppWeb\` — app web (validar, mantener colores y UI existente).
- `C:\SERVIDOR\Apache24\htdocs\8-ThimpsonExpressPanelNegocios\` — panel de negocios (construir con `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\AdminLTE\`).
- `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\` — plantillas de referencia (NO es repo); estilos/estructuras/paletas/tipografías. AdminLTE en `Plantillas_Referencia\AdminLTE\`.
- UI: esquinas cuadradas (no redondeadas), aspecto profesional, excelente UI/UX, mantener paleta existente.

**MIGRACIÓN Y ACTUALIZACIÓN DE STACK (OBLIGATORIO)**
- Al validar los directorios existentes, además de complementarlos, **migrarlos** al stack objetivo: Laravel 13.45 + PHP 8.5.12 (parcheado contra php2shell), PostgreSQL 18.3 + PostGIS 3.7.0, Redis 7, Reverb, Horizon, React Native + Expo.
- REGLA NO NEGOCIABLE — PHP parcheado: la versión de PHP debe estar parcheada contra php2shell y con las actualizaciones de seguridad correspondientes. Laravel debe ser compatible con esa versión de PHP. Las demás tecnologías deben estar actualizadas y compatibles entre sí.
- Antes de fijar versiones, **verificar en internet** si hay versiones más recientes y estables (o las últimas versiones estables) de cada tecnología (PHP, Laravel, PostgreSQL, PostGIS, Redis, Reverb, Horizon, React Native, Expo, y dependencias críticas), priorizando las parcheadas y seguras.
- Dejar definida y documentada en `docs/00-gobierno/VERSIONES.md` (o equivalente) la **mejor, más estable y segura versión** de cada tecnología a usar, con fecha de verificación y fuente. Si una versión más reciente es estable y segura, usarla; si no, mantener la del stack base y justificar.
- OpenCode debe orquestar los agentes/skills/plugins existentes para realizar la verificación de versiones y compatibilidad de forma eficiente.

**DEFINITION OF DONE (GLOBAL)**
Cada paso se considera terminado solo si cumple TODO:
- Archivos creados/modificados listados explícitamente.
- Tests unitarios, integración y E2E pasan.
- `phpstan analyse --level=8` sin errores.
- Laravel Pint y ESLint/Prettier sin warnings.
- `tools/verify_links.py` con 0 hallazgos.
- `tests/test_verify_links.py` 7/7 OK.
- `memory/PROJECT_MEMORY.md` y bitácora de etapa actualizadas en el mismo commit.
- Evidencia (salida de comandos) reportada.

**SEGURIDAD Y SECRETOS**
- Crear `.env.example` sin valores reales; nunca commitear `.env`.
- No imprimir datos personales (PII) en logs.
- Ejecutar `composer audit` y `npm audit`; sin vulnerabilidades críticas/altas sin justificación.
- Rate limiting en auth y endpoints mutantes.
- CORS y Sanctum configurados por entorno.

**BASE DE DATOS (REGLAS ADICIONALES)**
- Backup previo obligatorio: `pg_dump` antes de cualquier migración; guardar ruta del dump.
- Toda migración debe tener `up()` y `down()` y probarse en ida y vuelta.
- Verificar extensiones instaladas: `postgis`, `uuid-ossp`.
- Validar RLS con prueba de aislamiento por tenant (sin fuga entre tenants).
- Usar transacciones en migraciones cuando aplique.

**CALIDAD DE CÓDIGO**
- Cobertura mínima 85% (90% en lógica financiera y acceso a PostgreSQL).
- PHPStan nivel 8/9, Laravel Pint (PSR-12).
- ESLint estricto + Prettier para JS/TS, TypeScript strict.
- Sin `any` implícito ni `@ts-ignore` sin justificación.

**OPERACIÓN Y OBSERVABILIDAD**
- Logs estructurados (JSON) sin PII.
- Health check endpoint (`/health` o equivalente).
- Plan de rollback de deploy documentado.
- Horizon para colas, Reverb para tiempo real, Redis para caché/colas.

**GOBERNANZA Y CORPUS**
- Usar el prompt de etapa correspondiente en `prompts/` (no improvisar).
- Conventional Commits + ramas cortas desde `main`.
- Actualizar `memory/PROJECT_MEMORY.md` y bitácora en el mismo commit que el código.
- Tras cambios documentales: `PYTHONIOENCODING=utf-8 python tools/build_docs.py`.
- Validar contrato OpenAPI vs implementación (prueba de contrato).
- Reportes en `reportes/` al mismo nivel que `tools/`.

**UI/UX**
- Mantener paleta existente y esquinas cuadradas (no redondeadas).
- Accesibilidad básica: contraste, foco visible, navegación por teclado.
- Responsive para panel web.
- AdminLTE 3.2.0 como base del panel de negocios sin romper su estructura.

**TAREA INICIAL (en este orden)**
1. Ejecutar E00 (gobierno): crear `docs/00-gobierno/`, ADR-001 y ADR-002, `.editorconfig`, `phpstan.neon`, plantilla de PR. Verificar con `phpstan analyse --level=8`.
2. Levantar repositorio API (Laravel 13) con PostgreSQL 18.3 + PostGIS 3.7.0 y Redis 7. El esquema core ya existe en `1-ThimpsonExpressDB`; no crear tablas de compatibilidad.
3. Slice vertical mínimo: auth Sanctum + endpoint `/api/v1/pedidos` (mock, con Idempotency-Key) + prueba PHPUnit + prueba E2E + CI.
4. Validar RLS con prueba de aislamiento entre tenants.
5. Actualizar `memory/PROJECT_MEMORY.md` y bitácora de etapa en el mismo commit.

**VERIFICACIÓN MÍNIMA**
```bash
PYTHONIOENCODING=utf-8 python tools/verify_links.py   # 0 hallazgos
python -m unittest tests.test_verify_links -v         # 7/7 OK
phpstan analyse --level=8
composer audit
npm audit
# Verificación de versión de PHP parcheada contra php2shell y compatibilidad Laravel/stack documentada en docs/00-gobierno/VERSIONES.md
```

**CONDICIONES DE PARADA**
- Detente y reporta si un archivo requerido no existe, no compila o contradice el documento.
- Detente si el cambio exige tocar más de 3 módulos o 12 archivos.
- Detente si una prueba falla por causa fuera de alcance.
- No inventes requisitos: regístralos como pregunta abierta y aplica el supuesto más conservador.
- No recrees repositorios ni directorios existentes.

Comienza por E00. No declares terminado sin evidencia de verificación.

---

### INICIO QUIRÚRGICO (AHORRO DE TOKENS Y CRÉDITOS) — LEER ANTES DE EMPEZAR

**Modo de arranque:** inicia SIEMPRE en **modo plan** (no en build). Solo cambia a build cuando el plan esté aprobado y verificado.

**Secuencia exacta (no saltear pasos):**
1. En modo plan, pide a OpenCode que lea, por referencia (no pegues contenido), en este orden: `AGENTS.md` → `INICIO_OPENCODE.md` → `memory/PROJECT_MEMORY.md` → `memory/DECISIONS_LOG.md` → `memory/OPEN_QUESTIONS.md` → `prompts/E00/P-00-B.md` (desde `## ROL`).
2. Inventario obligatorio del entorno: listar agentes, skills y plugins ya instalados en esa PC. No reinstalar ni duplicar. Documentar qué se usará y por qué.
3. Verificar versiones seguras del stack (PHP parcheado contra php2shell, Laravel compatible, PostgreSQL/PostGIS/Redis/Reverb/Horizon/React Native/Expo actualizados y compatibles) consultando internet; documentar en `docs/00-gobierno/VERSIONES.md`.
4. Validar BD existente sin DROP/TRUNCATE: listar tablas (`\dt`) y columnas de `usuarios`; confirmar acceso.
5. Validar directorios existentes (no recrearlos): `3-ThimpsonExpressPanelAdministrativo`, `4-ThimpsonExpressAppWeb`, `8-ThimpsonExpressPanelNegocios`, `AdminLTE-3.2.0`.
6. Proponer plan de E00 + slice vertical con archivos autorizados (≤3 módulos, ≤12 archivos) y criterios de verificación. Si excede, replantear antes de codificar.
7. Aprobar el plan. Solo entonces cambiar a modo build.
8. En build: ejecutar una etapa por sesión (E00 → repo API → slice vertical → RLS), con evidencia (salida de comandos) en cada paso.

**Reglas de economía (no negociables):**
- Una etapa por sesión; contexto por referencia (`@ruta/archivo`), nunca pegado.
- Copiar prompts desde `## ROL`; el front-matter es metadata, no se pega.
- No improvisar prompts: usar los de `prompts/`.
- No declarar terminado sin evidencia: `verify_links.py` 0 hallazgos, `test_verify_links` 7/7, `phpstan --level=8`, `composer audit`/`npm audit`.
- Si un agente/skill/plugin falla o falta, detenerse y reportar; no improvisar alternativas.
- Si un cambio exige >3 módulos o >12 archivos, detenerse y replantear.
- No recrear repositorios ni directorios existentes.

**Verificación mínima antes de cada commit:**
```bash
PYTHONIOENCODING=utf-8 python tools/verify_links.py   # 0 hallazgos
python -m unittest tests.test_verify_links -v         # 7/7 OK
```

**Objetivo:** máxima precisión, cero retrabajo, mínimos tokens/créditos. El corpus es el plano; el edificio se valida con el slice vertical en CI.

---

### MOMENTO DE PASO A MODO BUILD (AVISAR EXPLÍCITAMENTE)

OpenCode debe avisar de forma explícita, en la bitácora y en la respuesta al usuario, **cuándo se pasa de modo plan a modo build**. El paso a build solo ocurre cuando se cumplan TODOS estos criterios (si falta uno, se queda en plan y se reporta el faltante):
1. Inventario de agentes/skills/plugins completado y documentado (qué se usará y por qué).
2. Versiones seguras del stack verificadas en internet y registradas en `docs/00-gobierno/VERSIONES.md` (PHP parcheado contra php2shell, Laravel compatible, resto actualizado y compatible).
3. BD existente validada (tablas/columnas de `usuarios`) sin DROP/TRUNCATE; acceso confirmado.
4. Directorios existentes validados sin recrearlos.
5. Plan de E00 + slice vertical aprobado con archivos autorizados (≤3 módulos, ≤12 archivos) y criterios de verificación.
6. Agente responsable de cada actividad identificado (ver sección siguiente).

Mensaje obligatorio al pasar a build: "PASANDO A MODO BUILD — motivo: <lista de criterios cumplidos>". Si algún criterio no se cumple, el mensaje es: "PERMANEZCO EN MODO PLAN — falta: <lista>".

---

### AGENTES QUE INTERVIENEN EN EL DESARROLLO (ORQUESTACIÓN)

OpenCode debe listar al inicio de cada sesión los agentes/skills/plugins instalados y asignar, para cada actividad, el agente más adecuado. La asignación se documenta en la bitácora de la etapa con el formato: `Actividad | Agente/Skill/Plugin | Motivo`. Coordinación típica (ajustar según inventario real):
- Investigación de versiones seguras y compatibilidad → agente de investigación/verificación.
- Diseño y modelado de base de datos → agente de datos/DB.
- Generación de migraciones, modelos, controladores → agente de código backend.
- Validación de código (PHPStan, Pint, ESLint, TypeScript) → agente de calidad/lint.
- Ejecución de pruebas (PHPUnit, Playwright, E2E) → agente de testing.
- Revisión de seguridad (composer audit, npm audit, CVEs) → agente de seguridad.
- Documentación y memoria (PROJECT_MEMORY, bitácora, ADRs) → agente de documentación.
- Orquestación general y coordinación de resultados → OpenCode (núcleo).

Reglas: no reinstalar ni duplicar agentes existentes; si falta uno, registrarlo como pregunta abierta y aplicar el supuesto más conservador; si un agente falla, detenerse y reportar. Evitar trabajo redundante asignando una sola responsabilidad por actividad.

---

### BASE DE DATOS: ESCRITURA DIRECTA DURANTE DISEÑO Y MODELADO

El diseño y modelado de la base de datos NO se queda solo en documentos: se escribe **directamente en la base de datos** mientras se avanza, para que vaya tomando forma real y verificable. Actividades que se ejecutan sobre la BD viva (con transacciones y respaldo previo):
- Modelado ER: creación de tablas, columnas, claves primarias y foráneas conforme se diseña.
- Relaciones y cardinalidades: FKs con `ON DELETE`/`ON UPDATE` definidos, índices y constraints.
- Normalización: aplicar 1NF/2NF/3NF/BCNF según corresponda; documentar decisiones.
- Lenguaje de definición de datos (DDL): `CREATE TABLE`, `ALTER TABLE`, índices, constraints, extensiones (`postgis`, `uuid-ossp`), políticas RLS.
- Lenguaje de manipulación de datos (DML): seeds idempotentes, backfill por lotes, datos de prueba y catálogos.
- Validación: cada cambio DDL/DML se prueba en ida y vuelta (`up()`/`down()`), con `pg_dump` previo y prueba de aislamiento por tenant (RLS).

Regla: toda migración tiene `up()` y `down()`; se ejecuta en transacción cuando aplique; se verifica con datos reales antes de declarar terminado. No se ejecuta DROP/TRUNCATE sobre tablas existentes.

---

### POLÍTICA DE RESPALDOS DE LA BASE DE DATOS (ESCRIBIR EN EL CORPUS)

Documentar en el corpus (p. ej. `docs/00-gobierno/respaldos-bd.md` o equivalente) cómo y con qué frecuencia se respalda la base de datos. Contenido mínimo obligatorio:
- Herramienta: `pg_dump` (formato custom `-Fc`) y/o `pg_basebackup` según el caso.
- Frecuencia: respaldo completo diario (madrugada, hora America/Managua) + respaldo incremental/WAL cada 15 minutos (archiving) para recuperación point-in-time (PITR).
- Retención: diarios 14 días, semanales 8 semanas, mensuales 12 meses (ajustar según capacidad y ADR).
- Ubicación: almacenamiento externo/off-site (no en el mismo servidor de la BD); cifrado en reposo y en tránsito.
- Verificación: restauración de prueba mensual en entorno aislado; checksums de los dumps; alerta si un respaldo falla.
- Procedimiento de restauración documentado (pasos, tiempo estimado, responsable).
- Respaldo obligatorio antes de toda migración: guardar ruta del dump en la bitácora de la etapa.
- Kill switch/rollback: plan de rollback de deploy y de migración documentado.

Toda política de respaldos debe quedar registrada en el corpus y actualizarse con `tools/build_docs.py` cuando cambie.

---

### ACTUALIZACION 2026-12-10 — TEMA CLARO DEL CORPUS Y SINCRONIA HTML→PROMPT (deroga lo que contradiga abajo)

> Esta seccion se agrego por instruccion expresa del usuario el 2026-12-10 y tiene
> precedencia sobre cualquier parrafo anterior que la contradiga (en especial la ruta
> vieja `G:\Mi unidad\...`, la prohibicion de recrear repos y la de no hacer DROP).
> El prompt historico no se reescribio: esta nota lo deroga puntualmente, como manda la regla H.

- **Tema claro editorial del corpus (HTML):** los 39 HTML de `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS\`
  y `reportes/*.html` usan fondo claro (`--bg:#f7f8fa`, paneles `#ffffff`, texto `#16202e`),
  letra base **18px** (h1 `clamp(2rem,3.4vw,2.8rem)`) y enlace **«Volver al indice»** a
  `index.html` en cada pagina que no es el indice. Verificado por bytes: 0 hex oscuros
  remanentes, 0 caracteres U+FFFD reales (los `[caracter de reemplazo]` de consola son artefacto CP1252, no del archivo).
- **Regla HTML→prompt (misma tarea, mismo commit):** si cambia un HTML del corpus
  (base de todo), en el MISMO commit se actualizan `PROMPT_OPENCODE.md`, `prompts/` y, si
  aplica, R06. Nunca se deja el prompt desfasado del HTML. Esta es una regla permanente.
- **NO regenerar con `tools/build_docs.py` sin antes parchear su CSS:** ese generador aun
  contiene estilos oscuros (`.linklist a{background:#0b1a2d...}`, `#102540`, `#0a1b31`) que
  regresarian el tema claro. Mientras no se parchee el generador, los HTML se editan directo
  y los prompts se sincronizan a mano con esta nota.
- **Rutas vigentes:** corpus en `C:\SERVIDOR\Apache24\htdocs\0_TE_DOCS\` (no `G:\...` ni `C:\xampp\...`).
  Repos 1-8 en `C:\SERVIDOR\Apache24\htdocs\<n>-ThimpsonExpress<...>`; de ellos solo quedan en disco
  `.env`, `.gitignore`, `README.md` (ver tarea de vaciado): la reconstruccion parte de cero
  siguiendo la secuencia E00→E23 / 1-DB → 2-API → 3-Panel → 4-Web → 5/6/7-apps → 8-PanelNegocios.
  El detalle completo del orden y las paletas vive en el prompt maestro del Escritorio:
  `PROMPT_MAESTRO_THIMPSON_EXPRESS.md` (paletas reales de repos 3 oscuro y 4 claro, marca ambar `#FBB03B`).
- **Base de datos:** `thimpsonexpress` fue **respaldada con `pg_dump` y eliminada** por
  instruccion del 2026-12-10 (respaldo verificado ANTES del DROP). Se recrea desde E01
  (`schema/model.yaml` es la fuente unica); ya no aplica «validar y complementar la tabla usuarios
  existente» ni «no DROP» para esta BD: queda derogado por esta nota.
- **Recordatorio operativo OpenCode (como escribir codigo, todos los dias):** modelo
  `opencode/big-pickle`; **47 agentes** (`~/.config/opencode/agents/`, 46 primary + `asuntos-legales`),
  **16 skills** en `~/.config/opencode/skills/` (incl. `vision`/`vision-reader`,
  `estilo-codigo`, `php-laravel-symfony`, `xampp-htdocs`) + skills globales en `~/.agents/skills/`,
  **4 plugins** autocargados (`enrutador-skills.ts`, `fallback-modelos.ts`, `garante-calidad.ts`,
  `graphify.js` — no declararlos en `plugins`), comandos `mobile` y `revision-legal`, MCP
  `playwright` activo (github/postgres/filesystem/brave-search desactivados). Estilo: tipado estricto,
  sin `any` implicito, funciones cortas, SOLID (responsabilidad unica, abierto/cerrado por
  registro+interfaz, sustitucion de Liskov, segregacion de interfaces, inversion de dependencias),
  sin SQL crudo sin bindings, sin secretos en repo/logs, evidencia de verificacion antes de
  declarar terminado. Tras tocar config: `pwsh ~/.config/opencode/scripts/validate-opencode-config.ps1` (exit 0).
- **Limpieza de carpetas (2026-12-10):** se eliminan `repo1-slice\` y
  `0_THIMPSON_EXPRESS_DOCUMENTATION\` (typo, sin origen git). `0_TE_DOCS\`
  se higieniza sin tocar los scripts `add_*.py`/`fix_*.py`/`update_*.py` de raiz (ver regla de encoding).

<a id="seccion-12"></a>

## 12. Prompt maestro del ecosistema

> **Qué es este archivo.** Es a la vez **reporte técnico** y **prompt operativo** para OpenCode.
> Se pasa completo (o por secciones) como contexto cuando se reconstruya el ecosistema desde cero.
> Fuente de verdad: los repos `3-ThimpsonExpressPanelAdministrativo` y `4-ThimpsonExpressAppWeb`
> (paletas reales extraídas de `Publico/Recursos/css/`) y `~/.config/opencode/` (configuración real).
> Fecha de extracción: **2026-12-10**. Autor del ecosistema: **ING. DENIS MANUEL LÓPEZ MOLINA**.
> Lugar: Ocotal, Nueva Segovia, Nicaragua. Idioma obligatorio de trabajo: **español (es-419)**.

---

## PARTE I — PALETA DE COLORES REAL DEL ECOSISTEMA

Los dos repos **no usan Tailwind ni un design system externo**: usan **Bootstrap 5.3.3 + un archivo
CSS propio con tokens `--*` en `:root`**. Toda la UI deriva de esos tokens; el resto de la hoja son
reglas que consumen `var(--token)`. Consecuencia práctica: **cambiar un token repinta todo**.

| Repo | Archivo de verdad | Tema | Líneas |
|---|---|---|---|
| 3 · Panel Administrativo | `Publico/Recursos/css/admin.css` | **Oscuro (negro puro + ámbar)** | 1415 |
| 4 · App Web pública | `Publico/Recursos/css/custom.css` | **Claro (blanco + ámbar + bandas negras)** | 572 |

Ambos comparten **la misma marca cromática**: ámbar `#FBB03B` como acento único, tipografías
Space Grotesk / Inter / JetBrains Mono, **radio 0 (esquinas rectas) forzado con `!important`** y
lenguaje de movimiento con `cubic-bezier(0.16, 1, 0.3, 1)`.

### 1.1 Repo 3 — Panel Administrativo (tema oscuro)

#### Tokens exactos

| Token | Valor | Rol |
|---|---|---|
| `--background` | `#000000` | Fondo global (negro puro, no gris) |
| `--surface-1` | `#0B0C0D` | Sidebar, topbar, footer, inputs en reposo |
| `--surface-2` | `#131517` | Tarjetas KPI, tablas, modales, contenedores |
| `--surface-3` | `#1A1D1F` | Iconos, botones-icono, inputs de DataTables, avatares neutros |
| `--border` | `rgba(255, 255, 255, 0.08)` | Borde estándar (≈ `#141414` sobre negro) |
| `--border-visible` | `#1A1D1F` | Borde sólido cuando el translúcido no alcanza |
| `--primary` | `#FBB03B` | Acento de marca: enlaces, botón primario, ítem activo, foco |
| `--primary-hover` | `#E5A035` | Hover del acento (≈ 8 % más oscuro) |
| `--primary-foreground` | `#000000` | Texto sobre ámbar (negro, nunca blanco) |
| `--secondary` | `#E5E5E5` | Texto secundario de alto contraste |
| `--muted` / `--muted-foreground` | `#A3A3A3` | Etiquetas, metadatos, placeholders, `th` |
| `--foreground` | `#FFFFFF` | Texto principal |
| `--destructive` | `#E53935` | Error, eliminar, logout, estado urgente |
| `--success` | `#22C55E` | Éxito, estado activo, entregado |
| `--info` | `#1976D2` | Informativo, recogido, abierto |
| `--whatsapp` | `#25D366` | Marca WhatsApp (solo fondos/botones flotantes) |

#### Colores fuera de tokens (hardcodeados, hay que conocerlos)

| Valor | Uso |
|---|---|
| `#404040` / `#525252` | Pulgar del scrollbar / su hover |
| `rgba(251,176,59,0.6)` | Anillo de foco (`*:focus-visible`), 3 px |
| `rgba(251,176,59,0.3)` | Borde de tarjeta en hover, anillo de input en foco |
| `rgba(251,176,59,0.2)` / `0.15` | Fondos de estados activos / sombra de tarjeta "popular" |
| `rgba(255,255,255,0.05)` | Hover de ítem de sidebar, botón fantasma, botón secundario |
| `rgba(255,255,255,0.03)` | Hover de fila de tabla |
| `rgba(255,255,255,0.1)` | Badge inactivo/cerrado/bajo |
| `rgba(255,255,255,0.15)` | Borde de botón secundario en hover |
| `rgba(229,57,53,0.1)` / `0.12` | Fondo de logout en hover |
| `rgba(0,0,0,0.25)` | Sombra de tarjeta KPI en hover (`0 8px 24px`) |
| `rgba(0,0,0,0.5)` | Sombra del popup de SweetAlert |
| `#FFFFFF` | Texto sobre badges destructivo/info/success y sobre el spinner |

#### Pares de contraste verificados (WCAG 2.2)

| Par | Ratio | Veredicto |
|---|---|---|
| `#FFFFFF` sobre `#000000` | 21.0:1 | AAA |
| `#A3A3A3` sobre `#000000` | 8.3:1 | AAA (texto pequeño OK) |
| `#A3A3A3` sobre `#131517` | ≈ 7.2:1 | AAA |
| `#FBB03B` sobre `#000000` | 11.4:1 | AAA — el ámbar **sí** sirve como texto en oscuro |
| `#000000` sobre `#FBB03B` | 11.4:1 | AAA — por eso `--primary-foreground` es negro |
| `#FFFFFF` sobre `#E53935` | 4.23:1 | AA en texto grande/UI; **no** para texto de 11 px |
| `#FFFFFF` sobre `#1976D2` | 4.62:1 | AA |
| `#FFFFFF` sobre `#22C55E` | **2.21:1** | ❌ **Falla**. El badge "activo/entregado" con texto blanco no cumple AA |
| `#FFFFFF` sobre `#25D366` | ≈ 1.9:1 | ❌ Falla (color de marca, solo icono o texto negro) |

**Deuda de contraste detectada y que NO se debe replicar al reconstruir:**
`--success` y `--whatsapp` necesitan texto **negro** (`#000000` sobre `#22C55E` = 9.5:1) o un verde
más profundo para texto blanco (`#15803D` = 5.02:1). Igual criterio para `--destructive`: usar
`#C62828` cuando el texto blanco sea de 11–13 px.

#### Tipografía

```css
--font-display: 'Space Grotesk', sans-serif;  /* títulos h1–h6, marca, precios, modales */
--font-sans:    'Inter', sans-serif;          /* cuerpo, botones, navegación, formularios */
--font-mono:    'JetBrains Mono', monospace;  /* métricas KPI, etiquetas uppercase, código */
```

Escala real observada (px): `h1–h6` 600; `body` 16 / 1.5; `sidebar-link` 14/500;
`sidebar-section-title` 11/600 uppercase `letter-spacing .1em`; `topbar` alto 72;
`breadcrumb` 14; `stat-value` 28 mono 700; `stat-label` 11 mono uppercase `.05em`;
`table` 15 (celda 15, `thead` 15/600 uppercase); `form-label` 11 mono uppercase;
`modal-title` 18 display 600; `footer` 12.5; `badge` 11/600 uppercase; `btn` 14/500.

Pesos cargados por Google Fonts: Space Grotesk 400/500/600/700 · Inter 300/400/500/600/700 ·
JetBrains Mono 400/500/600. Se cargan por **CDN con fallback local** (`gestorPlugins.js`,
`data-pasos="cdn,local,cdn"` → `Publico/Recursos/fonts/google-fonts.css` y `woff2/`).

#### Geometría

- `--radius: 0px` **con reset global `!important`** → todo cuadrado. Excepciones deliberadas:
  avatares y spinners al `50 %`, botones de SweetAlert a `6px`, tooltips de Bootstrap.
- Sidebar `280px` expandido / `76px` colapsado; botón de colapso 28 px (44 px en modo riel);
  breakpoint de colapso `min-width: 992px`; off-canvas por debajo de `991.98px`.
- Espaciado base 4 px: padding de contenido 24 (16 en móvil), KPI 20/24, tabla 14/16.

#### Movimiento

`transition-fast: 0.15s ease-out` · `transition-smooth: 0.2s cubic-bezier(0.16,1,0.3,1)` ·
sidebar 0.3 s con la misma curva · keyframes `pulse` (opacidad 2 s), `fadeIn` .25 s,
`slideUp` .35 s, `scaleIn` .3 s, `giroRueda` 1 s · **respeta `prefers-reduced-motion`**.

### 1.2 Repo 4 — App Web pública (tema claro)

#### Tokens exactos

| Token | Valor | Rol |
|---|---|---|
| `--background` | `#FAFAFA` | Fondo general |
| `--surface` | `#FFFFFF` | Tarjetas, chat, planes |
| `--border` | `rgba(0,0,0,0.12)` | Borde estándar (≈ `#E0E0E0` sobre blanco) |
| `--primary` | `#FBB03B` | Acento de marca, barra superior, botón primario |
| `--primary-hover` | `#E5A035` | Hover del acento |
| `--primary-foreground` | `#000000` | Texto sobre ámbar |
| `--dark-band` | `#000000` | Navbar, hero, footer, botón "volver arriba" |
| `--teal-band` | `#0B1F22` | Banda verde-petróleo: enlaces, chat, paginación activa |
| `--foreground` | `#111111` | Texto principal |
| `--muted-foreground` | `#555555` | Texto secundario (cumple AA) |
| `--muted` | `#A3A3A3` | Placeholders y metadatos (**no** para texto largo) |
| `--destructive` | `#E53935` | Error |
| `--success` | `#22C55E` | Éxito, paso completado |
| `--whatsapp` | `#25D366` | Botón flotante de WhatsApp |
| `--tigo` | `#00377B` | Marca Tigo (teléfono de contacto) |

#### Colores fuera de tokens

| Valor | Uso |
|---|---|
| `#F3F4F6` / `#9CA3AF` / `#6B7280` | Scrollbar track / thumb / thumb hover |
| `#D1D5DB` | Estrella vacía del rating |
| `#DCFCE7` + `#166534` | Badge de rating alto (verde suave / verde profundo) |
| `#FEF9C3` + `#854D0E` | Badge de rating medio (ámbar suave / marrón) |
| `#FEE2E2` + `#991B1B` | Badge de rating bajo (rojo suave / rojo profundo) |
| `#E5E7EB` / `#6B7280` | Paso inactivo del `step-progress` y su línea |
| `rgba(251,176,59,0.5)` | Anillo de foco |
| `rgba(251,176,59,0.3)` | Sombra del botón primario en hover |
| `rgba(251,176,59,0.2)` | Halo del paso activo |
| `rgba(251,176,59,0.08)` | Burbuja decorativa del hero |
| `rgba(255,255,255,0.8 / .7 / .5 / .3 / .2 / .1 / .05)` | Texto y bordes sobre banda negra |
| `rgba(0,0,0,0.08 / .15 / .2)` | Sombras de tarjeta, navbar, botones flotantes |

#### Pares de contraste

| Par | Ratio | Veredicto |
|---|---|---|
| `#111111` sobre `#FAFAFA` | 18.0:1 | AAA |
| `#555555` sobre `#FAFAFA` | 7.4:1 | AAA |
| `#A3A3A3` sobre `#FAFAFA` | **2.4:1** | ❌ solo placeholders, nunca cuerpo |
| `#0B1F22` (enlaces) sobre `#FAFAFA` | ≈ 14:1 | AAA |
| `#FFFFFF` sobre `#000000` | 21:1 | AAA |
| `#FBB03B` sobre `#FAFAFA` | **1.84:1** | ❌ el ámbar **no** sirve como texto en claro |
| `#000000` sobre `#FBB03B` | 11.4:1 | AAA |

**Regla de oro del tema claro:** `#FBB03B` es **color de relleno y de acento gráfico**, jamás color
de texto sobre fondo claro. Para texto/enlace ámbar sobre claro usar `#8C5A00` (5.9:1).

#### Tipografía y geometría

Mismo trío tipográfico. `body` 16 / 1.6; `hero h1` 42 → 28 en móvil, 700, `line-height 1.1`;
`section-header h2` 28 → 22; `.eyebrow` 11 mono uppercase `.08em`; `navbar link` 14/500;
`plan .price` 36 mono 700; `footer-bottom` 12. Radio 0 global; sombras suaves
(`0 8px 24px rgba(0,0,0,.08)`); `top-bar` de 6 px de alto en mono 12; hero con burbuja de 500 px
al 8 % de opacidad.

### 1.3 Sistema unificado (lo que se debe reconstruir)

| Capa | Oscuro (repo 3) | Claro (repo 4) | Regla |
|---|---|---|---|
| Marca | `#FBB03B` | `#FBB03B` | Único acento; nunca se sustituye |
| Texto sobre marca | `#000000` | `#000000` | Siempre negro |
| Fondo | `#000000` | `#FAFAFA` | El tema cambia, la marca no |
| Superficie | `#0B0C0D`→`#1A1D1F` (4 niveles) | `#FFFFFF` (1 nivel) | Oscuro profundiza, claro aplana |
| Borde | blanco al 8 % | negro al 12 % | Translúcido, nunca gris sólido |
| Semánticos | success `#22C55E`, destructive `#E53935`, info `#1976D2` | idem sin `info` | Unificar añadiendo `--info: #0EA5E9` y `--info-bg` |
| WhatsApp | `#25D366` | `#25D366` | Solo marca; texto negro |
| Radio | 0 | 0 | Se mantiene 0 en todo |
| Fuentes | Grotesk / Inter / Mono | idem | Cargar con fallback local |

**Tokens que faltan y el prompt debe crear al reconstruir** (huecos reales detectados):
`--info-bg`, `--success-bg`, `--destructive-bg`, `--focus-ring`, `--shadow-1/2/3`,
`--space-1..8`, `--font-size-1..8`, `--z-sidebar/topbar/modal/overlay`. Hoy están hardcodeados;
centralizarlos evita el 40 % de valores repetidos que hay en ambas hojas.

---

## PARTE II — CONFIGURACIÓN DE OPENCODE (recordatorio operativo)

Ruta raíz: `C:\Users\DELL\.config\opencode\`. Todo lo siguiente está **instalado y activo**.
Después de tocar agentes, skills o `opencode.jsonc` hay que correr:

```
pwsh ~/.config/opencode/scripts/validate-opencode-config.ps1     # debe dar exit 0
opencode --standalone debug config
```

### 2.1 Modelo y proveedor

- Modelo por defecto: **`opencode/big-pickle`**.
- Proveedor local declarado en forma v2 (`providers`): `opencode` = "OpenCode Zen",
  paquete `aisdk:@ai-sdk/openai-compatible`, `baseURL https://opencode.ai/zen/v1`,
  `apiKey {env:OPENCODE_ZEN_API_KEY}`.
- Modelos declarados: `zen-default` (131 072 ctx / 8 192 out), `zen-advanced` (204 800 / 16 384),
  `zen-fast` (32 768 / 4 096).
- La clave v1 `provider` está **deprecada**: el guardián la rechaza.

### 2.2 Modos disponibles (más de plan y build)

En OpenCode cada **agente primario es un modo seleccionable**. Esta máquina tiene **47 agentes**:
46 en modo `primary` + `asuntos-legales` en modo `all` (primario y subagente). Es decir:
**`plan` + `build` (built-in) + 46 modos propios**, más `subagent` para trabajo paralelo.

- `build.md` **sobrescribe** el build nativo: ejecuta objetivos completos con estándares de élite.
- `plan` sigue siendo el modo de sólo lectura/planificación y **no** debe usarse para escribir.

Catálogo completo (nombre → dominio):

| Modo / agente | Para qué |
|---|---|
| `build` | Construcción completa de objetivos con estándares de élite |
| `plan` (built-in) | Diseño y planificación sin tocar archivos |
| `coordinador-agentes` | Arma equipo (1 líder + hasta 3 de apoyo), fusiona aportes, aplica puertas de calidad |
| `supervisor-senior` | Maestro que revisa cada petición/etapa y corrige el rumbo |
| `anfitrion-sesiones` | Continuidad entre sesiones, logística entre agentes |
| `detectar-agente` (skill) | Enrutado inicial: elige agente y skills desde la primera idea |
| `asuntos-legales` | Revisión legal NI/EE.UU. de datos, cookies, terceros, pagos, UGC, IA |
| `analisis-sistemas` | UML, casos de uso, arquitectura, requerimientos |
| `documentador_sistemas` | Documentación Word/PDF/PPT, líneas de tiempo, mapas |
| `aprendizajecontinuo` | Actualización e investigación de buenas prácticas |
| `arm-fundamentos` | Redes, SO, hardware, virtualización |
| `administracion-empresas` · `contabilidad` · `crm` | Dominio de negocio y finanzas |
| `ui` · `ux` · `material-design` · `responsive-design` · `css3-modernizaciones` · `html5-modernizaciones` · `bootstrap` | Diseño e interfaz |
| `web` · `javascript` · `php` · `laravel` · `symfony` · `mvc` · `sql` | Backend y frontend web |
| `python` · `java` · `java-spring` · `csharp` · `dotnet` · `dotnet-core` · `aspnet` · `kotlin` · `swift` · `angular` | Lenguajes y frameworks |
| `mobile` · `seguridad-movil` · `desktop` · `videojuego` · `multimedia-edicion` | Plataformas |
| `seguridad-web` · `saas-baaS-iaas` | Seguridad y nube |
| `wordpress` · `drupal` · `joomla` · `moodle` | CMS/LMS |

Reglas de uso (vienen del `AGENTS.md` global):
1. Si el usuario nombra un agente, **se usa ese**. Si no, se sigue la skill `detectar-agente`.
2. Tareas grandes o de varios dominios → `coordinador-agentes`; nunca improvisar con un agente
   "cercano": si falta el dominio, se **propone crear el agente** con plantilla v2.
3. Unidades independientes → paralelizar con `subagent`.
4. Antes de implementar algo con datos, cookies, terceros, pagos, UGC o IA → `asuntos-legales`.

### 2.3 Skills instaladas (16)

| Skill | Función |
|---|---|
| `estilo-codigo` | **Obligatoria**: banner de comentarios, identificadores en español, plantillas |
| `detectar-agente` | Enrutado inteligente agente+skills y entrevista si falta contexto |
| `supervision-senior` | Revisión senior continua de cada etapa |
| `traza-objetivo` | Documenta CÓMO se escribió el software al cerrar cada objetivo |
| `generar_documentacion` | Word/PDF/PPT, líneas de tiempo, mapas mentales, sitemaps |
| `servidor-htdocs` | Navegación y operación de `C:\SERVIDOR\Apache24`, prioridad `htdocs` |
| `archivos-abiertos-vscode` | Detecta pestañas/archivo activo de VS Code desde la terminal |
| `asuntos-legales` | Checklist legal NI/EE.UU. |
| `aprendizajecontinuo` | Investigación y actualización de prácticas |
| `buscador-modelos` | Busca e integra modelos gratuitos en opencode |
| `patrones-gof` | 23 patrones de diseño con criterio de elección |
| `php-laravel-symfony` | Backend PHP (Laravel 12+, Symfony 7.x) |
| `dotnet-aspnet-winui` | ASP.NET Core 9+, WinUI 3, MVVM |
| `bootstrap` | Bootstrap v5/v6 sobre tokens sin romper el design system |
| `vision` (`vision-reader`) | Lee PDF/imagen/PPT y captura pantalla (Florence-2 + Tesseract) |
| `ui-ux-pro-max` (global de agente) | Design intelligence: estilos, paletas, tipografías, GSAP |

**Cómo se invocan:** automáticamente por el plugin `enrutador-skills` cuando el prompt coincide con
su dominio; o explícitamente cuando el usuario nombra la skill. Toda skill se lee **fresca** de
`~/.config/opencode/skills/<id>/SKILL.md`.

### 2.4 Plugins (autocargados, NO declarar en `plugins`)

| Plugin | Qué hace |
|---|---|
| `enrutador-skills.ts` (313 líneas) | Activa la skill correcta según regex del prompt; deja log en `enrutador-skills/log.txt` |
| `fallback-modelos.ts` (335) | Al agotarse la cuota (429/409) enfría el modelo y **continúa la misma sesión** con un modelo de reserva; estado en `fallback-modelos/estado.json` |
| `garante-calidad.ts` (263) | Inyecta en cada request la regla de **verificar con comandos reales** (typecheck, lint, tests, build) y registra ediciones/comandos |
| `graphify.js` (53) | Si existe `graphify-out/graph.json`, avisa al modelo que consulte el grafo antes de leer archivos crudos |

### 2.5 Comandos, permisos y MCP

- Comandos: `commands/mobile.md`, `commands/revision-legal.md`.
- **Permisos** (v2, lista ordenada: gana la **última** regla que coincide):
  - `shell *` → **ask**; `npm *`, `npx *`, `cargo *`, `expo *`, `git status/diff/log *` → allow;
    `python|python3 *opencode-vision-skill/tools/*` → allow.
  - `edit`, `read`, `glob`, `grep` sobre `*` → **allow**.
  - `external_directory *` → **ask**, pero `C:/SERVIDOR/Apache24/*` → **allow** (regla del servidor).
  - Acciones válidas v2: `shell`, `edit`, `read`, `glob`, `grep`, `subagent`, `skill`,
    `webfetch`, `websearch`, `external_directory`. **No existen `bash` ni `list`.**
- **MCP** (`mcp.servers`, se apagan con `disabled: true`, variables en `environment`):
  `playwright` activo (chromium headless); `github`, `postgres`, `filesystem`, `brave-search`
  **desactivados**.
- Reglas anti-regresión de frontmatter: `color` en hex de 6 dígitos **entre comillas**;
  `steps` solo número; frontmatter **todo v2 o todo v1** (mezclar descarta campos en silencio).

### 2.6 Estándares de ingeniería (los inyecta `AGENTS.md` global)

- **Idioma:** todo en español es-419 (voseo): respuestas, código, comentarios, documentación.
- **Mentalidad:** pensar antes de escribir; cuestionar la petición; anticipar deuda técnica.
- **Antes de programar:** sin especificación clara **no se escribe código**; diseñar arquitectura y
  límites de módulos (deep modules) antes de la implementación; pensar casos límite.
- **Durante:** código simple y legible > "inteligente"; respetar convenciones del proyecto;
  **no añadir código no pedido**; evitar deuda técnica deliberada.
- **Al cerrar:** autocuestionar el trabajo, buscar bugs y casos sin cubrir, **verificar de verdad**
  (compila/tests/build) y ser honesto con riesgos. Nunca afirmar que funciona sin comprobarlo.
- **Continuidad:** al iniciar sesión leer `handoffs/INDEX.md` + handoff más reciente *In Progress*;
  al cerrar, escribir el handoff. Los handoffs son la memoria persistente.
- **Estilo obligatorio** (skill `estilo-codigo`): banner en español
  `ENCABEZADO → DETALLES → CUERPO DEL CÓDIGO → FIN`, **máximo 6 líneas de DETALLES** que nunca
  parafraseen el código (qué hace / vinculado a / si se altera / fecha / autor), `/** */` en PHP,
  `/* */` en cabeceras, identificadores en español aunque sean largos, **no renombrar** nada
  existente. Guardián: `scripts/validar-estilo.ps1 -Ruta <proyecto> -SoloNuevos`.
- **Servidor:** lectura/escritura/navegación sobre `C:\SERVIDOR\Apache24` con prioridad en `htdocs`; cambios en
  `apache/conf`, `php/php.ini` o `mysql/` **solo si se piden**; smoke test
  `curl -s -o /dev/null -w '%{http_code}' http://localhost:8080/<proyecto>/<ruta>`.

### 2.7 Principios SOLID y buenas prácticas exigidas

1. **S** — una clase/módulo = una razón para cambiar (controlador, modelo, vista y validador
   separados; nada de lógica SQL en la vista).
2. **O** — extensiones por configuración/composición (nuevos estados, planes o métodos de pago sin
   tocar el núcleo).
3. **L** — toda implementación de una interfaz cumple su contrato (repositorios intercambiables).
4. **I** — interfaces pequeñas y específicas (`PedidoRepository`, no `Repository` con 20 métodos).
5. **D** — depender de abstracciones: controladores → contratos → PDO/Modelo concreto inyectado.
6. **DRY con criterio:** duplicar dos veces es aceptable; abstraer antes de conocer el patrón, no.
7. **KISS/YAGNI**, nombres explícitos en español, funciones de una sola responsabilidad,
   sin números mágicos (constantes o tokens), errores explícitos (nunca `@` que silencie).
8. **Seguridad por defecto:** PDO con *prepared statements* siempre, escape de salida
   (`htmlspecialchars`) en toda vista, CSRF en formularios, sesión regenerada al autenticar,
   contraseñas con `hash_contrasena` (Argon2id/bcrypt), `declare(strict_types=1)` en PHP nuevo.
9. **Accesibilidad:** HTML semántico, `label` asociado, foco visible, contraste ≥ 4.5:1,
   `prefers-reduced-motion`, navegación por teclado.
10. **Verificación:** cada entrega termina con un comando real ejecutado y su resultado pegado.

---

## PARTE III — PROMPT MAESTRO PARA RECONSTRUIR DESDE CERO

> Pegar tal cual. Las líneas entre `---` delimitan el prompt.

---

Actuás como **equipo senior del ecosistema Thimpson Express** bajo OpenCode.

**Contexto del producto.** Thimpson Express es un ecosistema logístico y de comercio en Ocotal,
Nueva Segovia, Nicaragua: delivery, marketplace, subastas, suscripciones SaaS multi-tenant,
chatbot web y de WhatsApp, paneles administrativos y apps móviles. El corpus documental
(`0_TE_DOCS`) y sus 39 archivos HTML **son la base y la fuente de verdad**:
si un HTML cambia, los prompts que lo describen **deben actualizarse en el mismo commit**.

**Regla de idioma.** Todo en español es-419: código, comentarios, documentación, mensajes de UI,
commits y respuestas. Identificadores en español.

**Alcance de esta ejecución.** Reconstruir desde cero, en orden, los repositorios del ecosistema,
respetando la paleta, la tipografía y la configuración de OpenCode descritas arriba.

#### Secuencia obligatoria de reconstrucción

1. **`1-ThimpsonExpressDB`** — esquema PostgreSQL 18.3 (`thimpsonexpress`, UTF8): tablas, PK/FK,
   índices, `CHECK`, `updated_at` por trigger, semilla mínima. Nada de mayúsculas ni acentos en
   nombres técnicos.
2. **`2-ThimpsonExpressAPI`** — API REST core + gateway: contratos versionados (`/api/v1`),
   autenticación JWT, códigos de estado correctos, validación de entrada, paginación y errores
   normalizados `{codigo, mensaje, detalles}`.
3. **`3-ThimpsonExpressPanelAdministrativo`** — panel PHP 8 + PostgreSQL + Bootstrap 5.3.3,
   **tema oscuro con los tokens de la Parte I.1**, sidebar colapsable de 280/76 px, layout
   `encabezadoAdmin` → `barraLateralAdmin` → vista → `pieAdmin`, carga de recursos por CDN con
   fallback local (`gestorPlugins.js`).
4. **`4-ThimpsonExpressAppWeb`** — sitio público, **tema claro con los tokens de la Parte I.2**:
   barra superior ámbar, navbar negra, hero negro, secciones blancas, CTA ámbar, footer negro,
   botones flotantes de WhatsApp/chat/volver arriba.
5. **`5-ThimpsonExpressAppCliente`**, **`6-ThimpsonExpressAppConductor`**,
   **`7-ThimpsonExpressAppNegocios`** — React Native + Expo, misma marca, navegación por roles.
6. **`8-ThimpsonExpressPanelNegocios`** — panel de negocios, mismo sistema visual que el 3.

Para cada repo: `README.md` con alcance y arranque, `.env.example`, `.gitignore`, estructura de
carpetas coherente con los demás repos y **un solo lugar** donde viven los tokens de diseño.

#### Reglas de diseño que NO se negocian

- Ámbar `#FBB03B` como único acento; hover `#E5A035`; texto sobre ámbar **siempre negro**.
- **Radio 0** en todo (excepciones: avatares/spinners 50 %, botones de SweetAlert 6 px).
- Tipografías Space Grotesk (display) / Inter (sans) / JetBrains Mono (mono), con fallback local.
- Un token por decisión: nada de hex sueltos en vistas ni en componentes.
- Contraste mínimo 4.5:1; `#FBB03B` **nunca** como texto sobre fondo claro; `#22C55E` y `#25D366`
  llevan texto negro o variante oscura `#15803D` si el texto es blanco.
- Estados semánticos con badge: pendiente/urgente (rojo), en tránsito (ámbar), entregado/activo
  (verde), informativo (azul), inactivo (blanco 10 %).
- Foco visible con anillo ámbar al 50–60 %; respetar `prefers-reduced-motion`.

#### Reglas de código

Aplicá **SOLID**, KISS, YAGNI y DRY con criterio; separá modelo, vista y controlador; PDO con
prepared statements; escape de salida; CSRF; sesión regenerada; `hash_contrasena`; validación en
servidor además de cliente. Escribí código simple y legible, sin dependencias nuevas que no estén
justificadas, y **sin código que no se haya pedido**.

Toda función y cabecera lleva el banner de `estilo-codigo` (`ENCABEZADO / DETALLES / CUERPO / FIN`,
máx. 6 líneas de DETALLES, en español, con fecha y autor). Antes de cerrar:
`pwsh ~/.config/opencode/scripts/validar-estilo.ps1 -Ruta <proyecto> -SoloNuevos`.

#### Uso de las capacidades de OpenCode

- Elegí el **modo/agente** correcto antes de escribir: `build` para construir,
  `plan` para diseñar, `coordinador-agentes` para trabajo multi-dominio,
  `supervisor-senior` como revisión, `asuntos-legales` antes de tocar datos/pagos/UGC/IA,
  `anfitrion-sesiones` para continuidad.
- Usá las **skills** por dominio: `estilo-codigo` (siempre), `php-laravel-symfony`,
  `bootstrap`, `patrones-gof`, `servidor-htdocs`, `generar_documentacion`, `traza-objetivo`.
- Confiá en los **plugins**: el enrutador activa la skill correcta, el fallback mantiene la sesión
  si se agota la cuota y el garante-calidad exige verificación real.
- Permisos: shell pregunta salvo `npm/npx/cargo/expo/git status|diff|log`; `C:/SERVIDOR/Apache24/*` está
  permitido. No debilites esas reglas.
- Al terminar cada etapa: **handoff** en `~/.config/opencode/handoffs/` con hecho, pendiente y
  gotchas; sin handoff se considera olvidado.

#### Verificación obligatoria por entrega

1. Sintaxis: `php -l` sobre cada archivo tocado (o el equivalente del stack).
2. Estilo: `validar-estilo.ps1 -SoloNuevos` en exit 0.
3. Config: `validate-opencode-config.ps1` en exit 0 si se tocó config.
4. Humo web: `curl -s -o /dev/null -w '%{http_code}' http://localhost:8080/<repo>/<ruta>` = 200.
5. Contraste de los pares nuevos contra la tabla de la Parte I.
6. Reportá el resultado **real**; si algo falla, decilo y arreglá la causa, no el síntoma.

#### Documentación

Cada archivo del corpus lleva: propósito, contrato, reglas verificables, criterios de aceptación y
prompt asociado. Si cambiás un HTML, actualizá **en el mismo commit** el prompt que lo describe
(`PROMPT_OPENCODE.md`, `prompts/`, `R06_Playbook_Prompts.html`) y avisá qué quedó desincronizado.

---

## PARTE IV — PALETA DEL CORPUS DOCUMENTAL (para mantener coherencia)

Los 37 HTML de `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS` comparten **un único bloque `<style>`
idéntico** (10 737 caracteres). Ese bloque era **tema oscuro azul**; se migró a **tema claro
editorial** con tipografía más grande.

| Token | Antes (oscuro) | Ahora (claro) |
|---|---|---|
| `--bg` | `#050a12` | `#f7f8fa` |
| `--bg-2` | `#08111f` | `#eef1f6` |
| `--panel` | `#0d1828` | `#ffffff` |
| `--panel-2` | `#101f33` | `#f4f7fb` |
| `--line` | `#1e3350` | `#d7dfea` |
| `--line-soft` | `#16283f` | `#e6ebf3` |
| `--text` | `#e8f0fc` | `#16202e` |
| `--muted` | `#9ab0cd` | `#4a5a70` |
| `--dim` | `#6f88a8` | `#6b7a90` |
| `--accent` | `#3b82f6` | `#1d4ed8` |
| `--accent-2` | `#60a5fa` | `#1e40af` |
| `--ok` / `--ok-bg` | `#22c55e` / `#082016` | `#15803d` / `#e8f7ee` |
| `--warn` / `--warn-bg` | `#f59e0b` / `#241805` | `#92400e` / `#fef3c7` |
| `--bad` / `--bad-bg` | `#ef4444` / `#250d0d` | `#b91c1c` / `#fee2e2` |
| `--info` | `#38bdf8` | `#0369a1` |
| `--shadow` | `0 18px 48px rgba(0,0,0,.45)` | `0 12px 32px rgba(16,32,58,.10)` |
| Base tipográfica | 16 px | **18 px** |

Reglas del corpus:

1. Cada página abre con un enlace visible **«← Volver al índice»** además del breadcrumb.
2. El tema es claro; **prohibido** reintroducir fondos `#05…`/`#0d…` o texto blanco.
3. El código va en mono sobre `#f1f5f9`; las tablas alternan con `#f8fafc`.
4. `index.html` es la puerta de entrada; toda página debe poder volver a él en un clic.
5. Cambiar un HTML **obliga** a actualizar su prompt asociado (ver Parte III, sección Documentación).
