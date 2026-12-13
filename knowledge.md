# knowledge.md — Servicio Express Thimpson

## Qué es este repositorio
Repositorio de **documentación y herramientas de generación** del ecosistema Servicio Express Thimpson (plataforma logística multi-tenant: marketplace, subastas, delivery, mandados, encomiendas, viajes exprés, transporte, acarreo y mudanza). Operación inicial en Ocotal, Nicaragua. **No hay código de aplicación todavía**; el desarrollo arranca con la etapa E00.

- Versión del corpus: **v2.3.2** (2026-12-09).
- Stack decidido: Laravel 13.45 + PHP 8.5.12, PostgreSQL 16 + PostGIS, Redis 7, Reverb, Horizon; web Blade + Livewire 4 + Alpine + Tailwind; móvil React Native + Expo; canales WhatsApp Cloud API.
- Moneda: NIO en centavos (bigint). Zona horaria: almacenamiento UTC, presentación America/Managua.

## Dónde vive lo importante
- `AGENTS.md` — reglas permanentes (stack, convenciones, prohibiciones, DoR/DoD).
- `README (2).md` — corpus documental oficial; `README.md` solo dice "0_TE_DOCS".
- `PROMPT_ARRANQUE.md` — puerta de entrada: orden de lectura, protocolo de cambio, bitácora.
- `INICIO_OPENCODE.md` — procedimiento paso a paso para OpenCode (E00 + slice vertical).
- `PROMPT_OPENCODE.md`, `PROMPT_MAESTRO_THIMPSON_EXPRESS.md` — prompts maestros.
- `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/` — corpus completo en HTML: 24 etapas (E00–E23), 12 referencias (R00–R11), índice.
- `prompts/` — 72 prompts (24 etapas × 3 packs: B construcción, H endurecimiento, A auditoría).
- `adr/` — ADR-001 a ADR-031.
- `schema/model.yaml` — fuente única del modelo de datos (107 tablas, 15 esquemas). No editar a mano derivados.
- `docs/` — `openapi.yaml`, `index.json`, `00-gobierno/` (arquitectura).
- `memory/` — `PROJECT_MEMORY.md`, `DECISIONS_LOG.md`, `OPEN_QUESTIONS.md`, `LESSONS_LEARNED.md`, `CONTEXT_MAP.md`, `SESSION_PROTOCOL.md`.
- `tools/` — generador y verificador: `build_docs.py`, `verify_links.py`, `rebuild-corpus-html.js`, `corpus_meta.py`, `versiones.py`, etc.
- `tests/test_verify_links.py` — 7 pruebas de regresión del verificador.
- `reportes/` — reportes de auditoría del corpus.
- `glosario.md`, `entornos.md`, `git.md`, `mapa-plataformas.md`, `marco-legal-verificado.md`, `VERSIONES.md`.

## Comandos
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

## Convenciones clave
- Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en **español de Nicaragua**, camelCase (PascalCase para clases). Interfaz y documentación también en español.
- Idioma de la base: tablas, columnas de dominio, enums y valores en español. En inglés solo las columnas base (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`). Dinero con sufijo `_centavos`; tiempo con sufijo `_at`. La tabla `users` publicada se migra de forma aditiva con `usuario_heredado_id`.
- Conventional Commits; ramas cortas desde `main`. Tipos: feat, fix, docs, style, refactor, test, chore.
- PSR-12 + Laravel Pint + PHPStan nivel 8/9; PHP 8.5.12 con strict_types, readonly, enums.
- ESLint estricto + Prettier para JS/TS; TypeScript strict.
- Monolito modular; multi-tenancy con `tenant_id` + RLS. Una sola API `/api/v1`.
- Arquitectura de 4 capas por módulo: `app/Modules/<Dominio>/{Domain,Application,Infrastructure,Presentation}`. Dependencia Presentation → Application → Domain ← Infrastructure. `Domain` no importa Laravel/Eloquent/HTTP/UI/mapa.
- Extensibilidad por registro + interfaz (`config/extensions.php`), nunca `if`/`switch` de tipo en el núcleo.
- Cambios aditivos; romper exige `/api/v2`, migración expand/contract en dos despliegues y ≥90 días de coexistencia para API.
- Lo incompleto se despliega apagado con feature flag (`config/flags.php`).
- Máximo 3 módulos o 12 archivos por tarea; máximo 400 líneas netas nuevas.

## Gotchas y restricciones
- Este repo es **solo documentación/herramientas**: no hay `composer.json`, `package.json` ni código de app. No inventar comandos de build de aplicación.
- Repositorios clonados ahora viven en `C:\SERVIDOR\Apache24\htdocs\` (0_TE_DOCS, 1-...8-... y `Plantillas_Referencia\`). La plantilla AdminLTE está en `Plantillas_Referencia\AdminLTE\`.
- `schema/model.yaml` es fuente única: `R03`, el ER de E01 y `docs/openapi.yaml` se generan con `tools/build_docs.py`, nunca se editan a mano.
- No renombrar/eliminar la tabla `users` existente; migración aditiva con `usuario_heredado_id`.
- No recrear repositorios/directorios existentes (panel admin, app web, panel de negocios, AdminLTE 3.2.0); validar y complementar.
- No SQL crudo sin bindings; no secretos en repo ni logs; no datos personales en logs.
- `build_docs.py` todavía escribe el tema oscuro anterior; el tema claro lo aplica `rebuild-corpus-html.js` sobre los HTML ya generados. No regenerar sin ese paso.
- `tools/verify_links.py` debe dar 0 hallazgos antes de declarar trabajo terminado; `python -m pytest tests/test_verify_links.py` debe dar 7/7.
- PHP debe estar parcheado contra php2shell; Laravel y el stack deben ser compatibles y actualizados.
- Dinero en `{concepto}_centavos` bigint; fechas timestamptz; geo `geom geography(Point,4326)` + GiST; índices `idx_{tabla}_{columnas}`, únicos `uq_{tabla}_{columnas}`.
- Rama `main` siempre estable; merge squash; actualizar `memory/PROJECT_MEMORY.md` y bitácora de etapa en el mismo commit.