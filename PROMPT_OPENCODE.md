# Prompt de arranque para OpenCode — Ecosistema Servicio Express Thimpson (v2.3.2)

**CONTEXTO DEL PROYECTO**

Estás en el directorio `G:\Mi unidad\0_THIMPSON_EXPRESS_DOCUMENTACION\`. Este es el corpus documental oficial del ecosistema Servicio Express Thimpson (v2.3.2). NO recrees la carpeta ni los repositorios; ya existen y deben validarse y complementarse.

**LECTURA OBLIGATORIA (en este orden)**
1. `AGENTS.md` — reglas permanentes, stack y convenciones.
2. `INICIO_OPENCODE.md` — guía de arranque (E00 + slice vertical), restricciones de BD y directorios existentes.
3. `memory/PROJECT_MEMORY.md` — estado actual.
4. `memory/DECISIONS_LOG.md` — decisiones vigentes (ADR-001 a ADR-024).
5. `memory/OPEN_QUESTIONS.md` — preguntas abiertas.
6. `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/R11_Blueprint_Ingenieria_Extensibilidad.html` — estructura, capas, fronteras, puntos de extensión, NFR y DoR/DoD.
7. `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/R06_Playbook_Prompts.html` — playbook de prompts (PB-01 a PB-06).
8. `prompts/E00/P-00-B.md` — prompt de construcción de E00 (pégalo desde `## ROL`).
9. Inventario del entorno OpenCode de la otra PC: agentes, skills y plugins ya instalados (listar con los comandos del entorno). No se reinstalan ni duplican; se orquestan.

**REGLAS QUE NO SE NEGOCIAN** (constitución del proyecto; si una tarea las contradice, la tarea está mal definida o requiere un ADR nuevo que derogue la regla anterior — nunca se ignora en silencio)

### A. Stack y versiones
- Stack base: Laravel 13.45 + PHP 8.5.12 (parcheado contra php2shell y con todas las actualizaciones de seguridad vigentes), PostgreSQL 16 + PostGIS, Redis 7, Laravel Reverb, Horizon, React Native + Expo.
- REGLA NO NEGOCIABLE — VERSIONES SEGURAS Y COMPATIBLES: la versión de PHP a usar debe estar parcheada contra php2shell y contar con las actualizaciones de seguridad correspondientes; la versión de Laravel debe ser compatible con esa versión de PHP; las demás tecnologías (PostgreSQL, PostGIS, Redis, Reverb, Horizon, React Native, Expo y dependencias críticas) deben estar actualizadas y compatibles entre sí. Antes de fijar cualquier versión, verificar en internet la última versión estable y segura de cada tecnología, y documentar la elegida con fecha y fuente en `docs/00-gobierno/VERSIONES.md`. Si una versión más reciente es estable y segura, usarla; si no, mantener la del stack base y justificar. Nunca usar versiones con CVEs conocidos sin justificación y plan de mitigación.
- OpenCode debe orquestar correctamente los agentes, skills y plugins ya instalados en la otra PC: detectarlos, listarlos, elegir los más adecuados para cada tarea, coordinarlos entre sí y evitar duplicar trabajo o reinstalar lo existente. La orquestación debe ser inteligente, eficiente y verificable (evidencia de qué agente/skill/plugin se usó y por qué).
- Web pública: Blade + Livewire 4 + Alpine + Tailwind (SSR, SEO real). Móvil: React Native + Expo. Canales: WhatsApp Cloud API de Meta.
- Antes de fijar versiones, verificar en internet las versiones más recientes y estables; documentar la elegida con fecha y fuente en `docs/00-gobierno/VERSIONES.md` (o equivalente). Si una versión más reciente es estable, usarla; si no, mantener la del stack base y justificar.
- Moneda en centavos (bigint, NIO), UTC en BD, presentación America/Managua. Nunca float para dinero. Tiempo como `timestamptz` en UTC.

### B. Idioma y nomenclatura
- Código, BD, tablas, columnas, variables, funciones, métodos y clases en **español de Nicaragua**, camelCase (PascalCase para clases). Interfaz y docs también en español de Nicaragua.
- Tablas en snake_case plural. Identificadores: bigint interno, UUID v7 público.
- Idioma: tablas, columnas de dominio, enums y valores en español. En inglés solo las columnas base (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`). Dinero con sufijo `_centavos`.
- `users` existente no se renombra ni elimina; migración aditiva con `usuario_heredado_id`. Seguir la convención de nombres de R05/R03.

### C. Multi-tenancy y datos
- Monolito modular. Multi-tenancy con `tenant_id` + RLS activo. Una sola API `/api/v1` para todas las plataformas.
- `tenant_id` obligatorio en toda tabla de negocio; prueba de aislamiento con dos tenants en cada endpoint (devuelve 404, no 403 con datos).
- Un módulo es dueño de sus tablas: solo él escribe; los demás leen por contrato o evento.
- Nombres de módulos, features y tablas idénticos en API, web, móvil y base de datos.

### D. Arquitectura modular y capas (obligatoria, ver R11 §02–§03)
- Cada módulo vive en `app/Modules/<Dominio>/` con cuatro capas: `Domain/`, `Application/`, `Infrastructure/`, `Presentation/`.
- Módulos canónicos: Identity, Business, Catalog, Orders, Dispatch, Fleet, Auction, CMS, Chat, Billing, Notifications, Ops.
- Dependencia en una sola dirección: Presentation → Application → Domain ← Infrastructure. Prohibido que `Domain` importe Laravel, Eloquent, HTTP, UI o el mapa.
- Un módulo nuevo requiere ADR. Si una tarea exige tocar más de 3 módulos o 12 archivos, el diseño está mal: se replantea antes de codificar.
- La API no expone modelos: toda salida pasa por Resource/DTO. Los jobs no contienen reglas (solo invocan una Action). Los eventos son inmutables.

### E. Extensibilidad (registro + interfaz, nunca if/switch de tipo en el núcleo)
- Lo nuevo se agrega por registro + interfaz (`config/extensions.php`), nunca con `if`/`switch` de tipo dentro del núcleo.
- Puntos de extensión: tipo de servicio, pasarela de pago, canal de notificación, estrategia de despacho, regla de precio, tipo de bloque CMS, tipo de formulario, intención de chatbot, importador.
- Cada punto tiene una prueba de contrato que toda implementación debe pasar. Un `switch ($type)` en el núcleo se rechaza en revisión.

### F. Evolución aditiva (API, esquema, eventos, flags)
- Cambios de API, esquema y eventos son aditivos. Romper exige `/api/v2`, migración expand/contract en dos despliegues y periodo de coexistencia (mínimo 90 días para API, header Sunset).
- Secuencia expand/contract obligatoria: (1) Expand crear columna/tabla nueva nullable + índices + backfill idempotente por lotes; (2) Dual write; (3) Verificar con tráfico real; (4) Contract en release posterior con respaldo y rollback probado.
- Eventos con `tipo_evento` versionado (sufijo v1); consumidores ignoran campos desconocidos. Dos versiones activas mientras haya consumidores.
- Lo incompleto se despliega apagado con feature flag; nunca en rama eterna. Flag se retira al estabilizar (máx. 2 releases). Kill switch por flag.
- Idempotencia por clave en webhooks, jobs, asignaciones y pagos; prueba de doble ejecución.

### G. Contratos transversales (R11 §07)
- Envelope de éxito: `data`, `meta`, `request_id`. Envelope de error: `code`, `message`, `details`, `request_id`.
- Paginación por cursor (no offset) en colecciones grandes.
- Dinero: bigint en centavos + currency ISO (`total_centavos`, `currency=NIO`).
- Tiempo: `timestamptz` en UTC; presentación America/Managua.
- Idempotencia: `Idempotency-Key` en POST que crea dinero, orden o puja (409 si se repite con payload distinto).
- Eventos: `event_id`, `tipo_evento` versionado, `occurred_at`, `carga_util`, `tenant_id`.
- Archivos: storage S3 compatible con URL firmada; nunca binario en la DB.
- Logs: JSON con `request_id`, `tenant_id`, resultado; sin datos personales.

### H. Prohibiciones
- No microservicios sin ADR que demuestre el cuello de botella.
- No SQL crudo sin bindings.
- No secretos en el repositorio ni en logs.
- No datos personales (PII) en logs.
- No romper un contrato de API existente (crear `/api/v2`).
- No declarar una tarea terminada sin evidencia de verificación.
- No editar un ADR en silencio: se escribe uno nuevo que lo deroga.
- No recrear repositorios ni directorios que ya existen.
- No exponer modelos Eloquent directamente; no compartir tablas entre módulos; no poner reglas en jobs.

### I. Observabilidad y mapas
- Logs estructurados (JSON) sin PII. Health check endpoint (`/health` o equivalente).
- Observabilidad por defecto: `request_id`, `tenant_id` y resultado en cada caso de uso.
- Un solo mapa operativo por vista; solo posición de riders/conductores, órdenes activas, ofertas y alertas en tiempo real.
- Posición del conductor solo se comparte con el cliente mientras la orden está activa.

### J. Memoria, bitácora y Definition of Ready/Done
- Actualizar `memory/PROJECT_MEMORY.md` y bitácora de la etapa en el mismo commit que el código.
- Toda funcionalidad nueva cumple el DoR y el DoD de R11 §12 (contratos nombrados, impacto en 8 plataformas, presupuesto ≤12 archivos/3 módulos; pruebas, PHPStan/Pint, migración probada, flag verificado, R01/memoria/bitácora actualizados).
- Economía de tokens: una etapa por sesión; contexto por referencia, nunca pegado.

### K. Modelo de datos como fuente única
- Modelo de datos: fuente única en `schema/model.yaml`; `R03`, el ER de E01 y `docs/openapi.yaml` se generan con `tools/build_docs.py`, nunca se editan a mano.
- Tras cambios documentales: `PYTHONIOENCODING=utf-8 python tools/build_docs.py`.

### L. Calidad de código y pruebas
- Cobertura mínima 85% (90% en lógica financiera y acceso a PostgreSQL).
- PHPStan nivel 8/9, Laravel Pint (PSR-12). ESLint estricto + Prettier para JS/TS, TypeScript strict.
- Sin `any` implícito ni `@ts-ignore` sin justificación.
- PHP 8.5.12 con `strict_types`, `readonly`, enums.

### M. Gobernanza y corpus
- Conventional Commits. Ramas cortas desde `main`.
- Usar el prompt de etapa correspondiente en `prompts/` (no improvisar). Todo prompt lleva 14 bloques: ROL, BASE DE LECTURA, CONTEXTO, OBJETIVO, ALCANCE, PROHIBIDO, FRONTERAS, REGLAS, PASOS, VERIFICACIÓN, ACEPTACIÓN, ENTREGA, PRESUPUESTO, PARADA + POST-TAREA. Un prompt sin archivos autorizados y sin verificación no se envía.
- Validar contrato OpenAPI vs implementación (prueba de contrato).
- Reportes en `reportes/` al mismo nivel que `tools/`.

### N. Prompts para OpenCode
- Una sesión por pack (B → H → A), en conversaciones distintas.
- Contexto por referencia, no pegado: abre el pack, usa el front-matter para saber qué archivos autoriza y pídelos con `@ruta/archivo`.
- Copia desde `## ROL`. El front-matter es metadata.
- Exige evidencia. Si el agente se desvía, se detiene.

### O. Entorno OpenCode y orquestación de agentes/skills/plugins (no negociable)
- La otra PC ya cuenta con agentes, skills y plugins instalados. OpenCode debe ser versátil e inteligente para usarlos en conjunto y orquestarlos de la mejor manera para cumplir cada tarea del `PROMPT_OPENCODE.md`.
- Antes de ejecutar una tarea, inventariar los agentes/skills/plugins disponibles en el entorno y seleccionar los más adecuados; documentar la selección y la razón en la bitácora de la etapa.
- No reinstalar, duplicar ni reemplazar agentes/skills/plugins ya existentes; si falta alguno, registrarlo como pregunta abierta y aplicar el supuesto más conservador.
- Coordinar los agentes/skills/plugins para que trabajen en conjunto (p. ej. uno investiga versiones, otro valida código, otro ejecuta pruebas), evitando trabajo redundante y conflictos.
- La orquestación debe ser eficiente en tokens y tiempo: una etapa por sesión, contexto por referencia, nunca pegado.
- Si un agente/skill/plugin falla o no está disponible, reportar y detenerse; no improvisar una alternativa sin evidencia.

### P. Seguridad de versiones y compatibilidad del stack (no negociable)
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

**BASE DE DATOS EXISTENTE (NO REEMPLAZAR)**
- URL: `postgresql://postgres@127.0.0.1:5432/thimpsonexpress?sslmode=disable`
- Contiene tabla `usuarios` (y posiblemente otras). Validar y complementar, no reemplazar. No ejecutar DROP/TRUNCATE.

**DIRECTORIOS EXISTENTES (NO RECREAR — VALIDAR Y COMPLEMENTAR)**
- `C:\SERVIDOR\Apache24\htdocs\3-ThimpsonExpressPanelAdministrativo\` — panel admin (validar, mantener colores y UI existente).
- `C:\SERVIDOR\Apache24\htdocs\4-ThimpsonExpressAppWeb\` — app web (validar, mantener colores y UI existente).
- `C:\SERVIDOR\Apache24\htdocs\8-ThimpsonExpressPanelNegocios\` — panel de negocios (construir con `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\AdminLTE\`).
- `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\` — plantillas de referencia (NO es repo); estilos/estructuras/paletas/tipografías. AdminLTE en `Plantillas_Referencia\AdminLTE\`.
- UI: esquinas cuadradas (no redondeadas), aspecto profesional, excelente UI/UX, mantener paleta existente.

**MIGRACIÓN Y ACTUALIZACIÓN DE STACK (OBLIGATORIO)**
- Al validar los directorios existentes, además de complementarlos, **migrarlos** al stack objetivo: Laravel 13.45 + PHP 8.5.12 (parcheado contra php2shell), PostgreSQL 16 + PostGIS, Redis 7, Reverb, Horizon, React Native + Expo.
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
2. Levantar repositorio API (Laravel 13.45) con PostgreSQL 16 + PostGIS y Redis 7. Migración aditiva para `usuarios` (legacy_user_id) y tablas core mínimas en español.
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

## INICIO QUIRÚRGICO (AHORRO DE TOKENS Y CRÉDITOS) — LEER ANTES DE EMPEZAR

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

## MOMENTO DE PASO A MODO BUILD (AVISAR EXPLÍCITAMENTE)

OpenCode debe avisar de forma explícita, en la bitácora y en la respuesta al usuario, **cuándo se pasa de modo plan a modo build**. El paso a build solo ocurre cuando se cumplan TODOS estos criterios (si falta uno, se queda en plan y se reporta el faltante):
1. Inventario de agentes/skills/plugins completado y documentado (qué se usará y por qué).
2. Versiones seguras del stack verificadas en internet y registradas en `docs/00-gobierno/VERSIONES.md` (PHP parcheado contra php2shell, Laravel compatible, resto actualizado y compatible).
3. BD existente validada (tablas/columnas de `usuarios`) sin DROP/TRUNCATE; acceso confirmado.
4. Directorios existentes validados sin recrearlos.
5. Plan de E00 + slice vertical aprobado con archivos autorizados (≤3 módulos, ≤12 archivos) y criterios de verificación.
6. Agente responsable de cada actividad identificado (ver sección siguiente).

Mensaje obligatorio al pasar a build: "PASANDO A MODO BUILD — motivo: <lista de criterios cumplidos>". Si algún criterio no se cumple, el mensaje es: "PERMANEZCO EN MODO PLAN — falta: <lista>".

---

## AGENTES QUE INTERVIENEN EN EL DESARROLLO (ORQUESTACIÓN)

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

## BASE DE DATOS: ESCRITURA DIRECTA DURANTE DISEÑO Y MODELADO

El diseño y modelado de la base de datos NO se queda solo en documentos: se escribe **directamente en la base de datos** mientras se avanza, para que vaya tomando forma real y verificable. Actividades que se ejecutan sobre la BD viva (con transacciones y respaldo previo):
- Modelado ER: creación de tablas, columnas, claves primarias y foráneas conforme se diseña.
- Relaciones y cardinalidades: FKs con `ON DELETE`/`ON UPDATE` definidos, índices y constraints.
- Normalización: aplicar 1NF/2NF/3NF/BCNF según corresponda; documentar decisiones.
- Lenguaje de definición de datos (DDL): `CREATE TABLE`, `ALTER TABLE`, índices, constraints, extensiones (`postgis`, `uuid-ossp`), políticas RLS.
- Lenguaje de manipulación de datos (DML): seeds idempotentes, backfill por lotes, datos de prueba y catálogos.
- Validación: cada cambio DDL/DML se prueba en ida y vuelta (`up()`/`down()`), con `pg_dump` previo y prueba de aislamiento por tenant (RLS).

Regla: toda migración tiene `up()` y `down()`; se ejecuta en transacción cuando aplique; se verifica con datos reales antes de declarar terminado. No se ejecuta DROP/TRUNCATE sobre tablas existentes.

---

## POLÍTICA DE RESPALDOS DE LA BASE DE DATOS (ESCRIBIR EN EL CORPUS)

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

## ACTUALIZACION 2026-12-10 — TEMA CLARO DEL CORPUS Y SINCRONIA HTML→PROMPT (deroga lo que contradiga abajo)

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
  `0_THIMPSON_EXPRESS_DOCUMENTATION\` (typo, sin origen git). `0_THIMPSON_EXPRESS_DOCUMENTACION\`
  se higieniza sin tocar los scripts `add_*.py`/`fix_*.py`/`update_*.py` de raiz (ver regla de encoding).

