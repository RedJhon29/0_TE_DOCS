# Memoria del proyecto — Thimpson Express

Última actualización: 2026-12-17
Estado general: Corpus documental v2.5.0 reconstruido desde el documento maestro actualizado (`THIMPSON_EXPRESS_DOCUMENTACION.docx`). Código de aplicación no iniciado.

## Convención de idioma actualizada (v2.3.2)
- Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en español de Nicaragua, con notación camelCase (PascalCase para clases).
- La interfaz y la documentación también en español de Nicaragua.
- Base de datos en español: 112 tablas en plural y 291 columnas de dominio traducidas. En inglés solo las columnas base (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`). Dinero con sufijo `_centavos`; tiempo con sufijo `_at`; enums y valores en español. La base de datos se crea desde cero en PostgreSQL 18.3 + PostGIS 3.7.0 (ADR-030); no se migra ni se conserva la tabla `users` ni `usuario_heredado_id` (ADR-028 deroga ADR-016).
- Directorios y repositorios existentes NO se recrean; se validan y complementan.

## Hecho
- Auditoría de consistencia del corpus (2026-12-09): convención de idioma alineada a español de Nicaragua en generador y prompts; reglas de versiones seguras (PHP parcheado contra php2shell, Laravel/stack compatibles) y de orquestación de agentes/skills/plugins de OpenCode reflejadas en `AGENTS.md`, `INICIO_OPENCODE.md` y `PROMPT_OPENCODE.md`.
- Corpus documental de nivel empresarial (24 etapas + 12 referencias R00–R11 + índice).
- Sistema de diseño único y generador reproducible (`tools/build_docs.py`).
- Memoria y convenciones instaladas.
- v2.2.0 — escaneo estructural profundo (ver detalle en R10).
- v2.3.0 — modelo de datos unificado (112 tablas).
- v2.3.1 — auditoría crítica:
  - Se agregaron `catalog.categories` y `orders.order_status_history`; se eliminó el esquema vacío `geo`.
  - Se recortó E01 para que no prometa tablas inexistentes; se eliminó el ER estático duplicado.
  - R11 y EXTENSIBILITY ahora usan `config/extensions.php` y `config/flags.php`.
  - Se renderizan los 4 grupos ER en Mermaid.
  - Bloque I en `verify_links.py` + 3 pruebas de regresión en `tests/test_verify_links.py`.
  - Reporte de auditoría en `reportes/auditoria_critica_v2.3.1.html`.

## Higiene del directorio (2026-12-12)
- Se eliminaron 23 scripts de una sola vez en la raíz (`add_*.py`, `update_*.py`, `fix_*.py`, `verify_no_hardcoded.py`): tenían rutas absolutas de Windows y su cambio ya estaba aplicado.
- Se eliminaron `cambio-a-local.md` y `RESUMEN_FINAL.md`: bitácoras de la migración Neon→local, ya superadas, y contenían una credencial de base de datos en claro.
- Se eliminó `trazas/`: registros de trabajo de la era Neon (abandonada).
- Se eliminaron los `__pycache__` de `tests/` y `tools/` (regenerables, ya en `.gitignore`).
- Se movieron a `_archivo/` el `.docx` maestro y el `.vsdx` del boceto de base de datos: el corpus HTML es la fuente vigente.
- No se tocaron `tools/`, `prompts/`, `schema/`, `memory/`, `adr/`, `docs/`, `reportes/` ni el corpus.

## Reparación de la cadena de generación (2026-12-12)
- `tools/stage_common.py` no compilaba: faltaba `from ds import table` y sobraba un corchete en `GLOBAL_STACK`. Reparado.
- Los 72 prompts perdieron su front-matter YAML (lo sustituyó una nota del 2026-12-10). Se reconstruyó el front-matter desde `tools/export_corpus.py` y se conservó el cuerpo de cada pack.
- `tools/verify_links.py` no aceptaba rutas en subcarpetas (`css/style.css`, `img/favicon.svg`) ni el cargador `js/mermaid-init.js`. Corregido; el verificador da 0 hallazgos.
- `python -m pytest tests/test_verify_links.py` → 7/7.

## Nota de sincronía (2026-12-10, conservada de los prompts)
- El corpus HTML usa tema claro editorial (fondo `#fafafa`, radio 0, texto base 18px) y menú pegajoso.
- Regla: si cambia un HTML, se actualizan su prompt y `PROMPT_OPENCODE.md` en la misma tarea.
- No regenerar con `tools/build_docs.py` hasta parchear su CSS oscuro (`.linklist`): el tema actual lo aplica `tools/rebuild-corpus-html.js`.

## Resuelto el 2026-12-12
- Stack único decidido por el dueño: `Laravel 13.45 + PHP 8.5.12` para API, panel administrativo y panel de negocios. Se alinearon `AGENTS.md`, `INICIO_OPENCODE.md`, `PROMPT_OPENCODE.md`, `memory/DECISIONS_LOG.md` y 14 HTML.
- Web pública: se mantiene Blade + Livewire 4 + Alpine + Tailwind, render en servidor, un solo despliegue. La decisión es reversible porque todos los canales usan `/api/v1`.

## En curso
- E00 (gobierno) y E01 (base de datos) ejecutados y evidenciados (2026-12-18). E02 no iniciado.
- Base ejecutable: `composer.json` → PHP `>=8.5.12`, `phpunit.xml` y `.env.example` apuntan a `thimpsonexpress_test`, suite Feature con 6 pruebas en verde, `composer lint` y `composer analyse` sin errores.

## E01 completado (2026-12-18)
- Repo `1-ThimpsonExpressDB`: esqueleto Laravel 13 creado por instrucción del prompt; 22 migraciones y seeder mínimo idempotente.
- PostgreSQL 18.3 + PostGIS 3.7.0 instalado; 4 columnas `geography(Point,4326)` completas con índice GIST.
- `migrate:fresh --seed --force` con `EXIT_CODE=0`: 114 tablas, 583 índices, 214 FKs (0 sin índice), 96 tablas con RLS, 96 políticas.
- Aislamiento RLS A/B demostrado (`CROSS_TENANT_INSERT=BLOQUEADO_OK`) y diez `EXPLAIN ANALYZE` por debajo de 80 ms.
- Artefactos: `1-ThimpsonExpressDB/docs/01-datos/` (diccionario desde `schema/model.yaml`, verificación, decisiones, bitácora y 10 planes).
- Deuda documentada: naturaleza destructiva de los `down()` en 20 migraciones iniciales (19 con `DROP`/`ALTER`, 1 vacío); dataset de 1 M de órdenes y prueba de concurrencia de pujas pendientes para prueba de carga; factories diferidas a E02.
- Factories de dominio diferidas a E02: este repo no tiene modelos y `app/Models` no está en el alcance de P-01-B.

## Ajuste 2026-12-13
- Rutas de repositorios actualizadas a `C:\SERVIDOR\Apache24\htdocs\`; plantilla AdminLTE en `Plantillas_Referencia\AdminLTE\`.
- Las 112 tablas de `schema/model.yaml` renombradas a español plural (tablas y referencias FK); corpus, prompts, OpenAPI y generadores regenerados. Columnas de dominio siguen en inglés por ahora (próxima fase).

## Ajuste 2026-12-17 (v2.5.0 — cambios del documento maestro)
- Corpus HTML, prompts, OpenAPI, índice, ADRs y documentos regenerados con `tools/build_docs.py` y `tools/rebuild-corpus-html.js`.
- **Tenant = sucursal departamental** (ADR-025): cada sucursal de cabecera departamental es un inquilino; el negocio afiliado pertenece a su sucursal y su catálogo es visible en todo el país. Base `thimpsonexpress`.
- **Ruta de expansión gradual** (ADR-026): Ocotal → resto de Nueva Segovia → Somoto y Madriz → todos los municipios de Madriz → departamentos del centro y el Pacífico → Managua.
- **Panel administrativo**: construir desde cero con Laravel 13.45 + PostgreSQL + PHP 8.5 parcheado y AdminLTE de `Plantillas_Referencia\AdminLTE\` en `3-ThimpsonExpressPanelAdministrativo\`; incluye geolocalización y tiempo real.
- **Web pública**: construir desde cero en `4-ThimpsonExpressAppWeb\` con la plantilla de `Plantillas_Referencia\AppWeb_Publica_Servicio_Express_Thimpson_Plantilla_Base_Referencia\`; contacto público Claro +505 8415 9112 y Tigo +505 8593 2295.
- **App Web / Chatbots**: el propósito de bots y agentes es automatizar la toma de solicitudes, asignar al conductor más adecuado y permitir siempre la intervención humana.
- **Mapeo de vocabulario**: usuarios/colaboradores/conductores/suscriptores → `core.usuarios`; servicios → `catalog.servicios`; solicitudes_servicio → `orders.pedidos` (con `servicio_id` opcional); socioconductores → conductores con tipo socio; sucursal → `core.inquilinos`.
- **Raíz consolidada**: todos los `.md` operativos se fusionaron en `README.md`; solo `AGENTS.md` queda separado por ser el contrato permanente de los agentes.
- **Visio**: `Diagrama iniciar de boceto de la base de datos.vsdx` actualizado con el diagrama entidad-relación generado desde `schema/model.yaml`.
- **Horario de operación**: los riders de entrega en motocicleta de Thimpson Express operan lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00 (America/Managua); Thimpson Express no opera 24/7 para entregas en motocicleta. Los repartidores y conductores propios de Thimpson Express y los socioconductores se apegan al horario de la plataforma; los servicios que realicen los socioconductores fuera de ese horario no son responsabilidad de Servicio Express Thimpson. Los negocios afiliados gestionan su propio horario de atención (pueden adoptar el de la plataforma) y los riders de Thimpson Express se apegan al horario de la plataforma. Se refinaron alcances, reglas y bordes de E00, E01, E05, E08, E09, E10, E12, E13, E14, E15, E16, E17 y E23; glosario R05 y runbook RB-11 de R08. Fuera del horario de los riders de entrega, no se despachan entregas en motocicleta.

## Decisión E02 (2026-12-18)
- El dueño autorizó corregir `P-02-B` para usar la arquitectura obligatoria `app/Modules/<Dominio>/{Domain,Application,Infrastructure,Presentation}` (ADR-018) en vez de `app/Domain/*` + `app/Http/*`.
- Se actualizaron en la misma tarea `tools/stages_b.py` (fuente), `prompts/E02/P-02-B.md` y `E02_API_REST_Core.html`. Regenerar con `build_docs.py` introduce ruido de saltos de línea en todo el corpus: se revirtió ese ruido y se mantuvieron solo los 4 archivos cambiados.
- El dueño autorizó crear el esqueleto Laravel 13 en `2-ThimpsonExpressAPI` con `composer create-project`, preservando `.git` y `.env` (igual que en E01).
- Riesgo sistémico registrado: ~20 prompts de otras etapas siguen declarando `app/Domain/*`; se corrigen por etapa, no en bloque (regla de parada por >12 archivos).

## Siguiente
- E02: ejecutar `P-02-B` en SESION NUEVA en `2-ThimpsonExpressAPI`. No ejecutar en la sesión que cerró E01.

## Decisiones vigentes
- Monolito modular (ADR-001).
- Multi-tenancy con tenant_id + RLS (ADR-002).
- Una sola API (ADR-003).
- Laravel 13.45 + PHP 8.5.12 (ADR-004).
- PHP 8.5.12 + Laravel 13.45 sintaxis moderna (ADR-013).
- Un solo mapa operativo con actividades en vivo acotadas (ADR-014).
- Asignación por IA con restricciones duras (ADR-015).
- Compatibilidad aditiva con tabla users existente (ADR-016).
- Web pública SSR (ADR-017).
- Arquitectura de 4 capas por módulo (ADR-018).
- Extensibilidad por registro + interfaz, sin switch en el núcleo (ADR-019).
- Evolución aditiva: expand/contract, versionado de eventos y feature flags (ADR-020).
- Diagramas del corpus en Mermaid/ASCII, sin imágenes (ADR-021).

## Riesgos abiertos
- Selección de pasarela de pago local (bloquea E19; el punto de extensión ya existe).
- Disponibilidad de riders en Ocotal.
- Presupuesto de infraestructura del piloto sin cotización cerrada.

## Preguntas al CEO
- ¿Se permite pago contra entrega sin límite?
- ¿Las subastas permiten puja automática (proxy bid) en v1?

## Arranque único para OpenCode (2026-12-12)
- Se creó `PROMPT_ARRANQUE.md` v1.0.0 con los 14 bloques del playbook R06: rol, base de
  lectura, contexto, objetivo, alcance, prohibido, fronteras, reglas, pasos, verificación,
  aceptación, entrega, presupuesto, parada y post-tarea. Incluye el orden de lectura de los
  11 `.md` de la raíz, la tabla de propagación tema → etapa → fuente y su bitácora.
- Se reflejó en E00: un bullet en «Qué entra en esta etapa» y `PROMPT_ARRANQUE.md` como
  artefacto obligatorio. Se editó `tools/stages_a.py` y se regeneró solo ese HTML.
- No se fusionaron los `.md` de la raíz: tratan temas distintos y E00 los exige separados.
  La superposición medida entre `INICIO_OPENCODE.md` y `PROMPT_OPENCODE.md` es del 7 %.
- Para reflejar el cambio en E00 se usó una copia de trabajo; se trajo solo el HTML de E00.
  Los otros 36 HTML no se tocaron. Esto ya no hace falta: la regeneración es idempotente.
- Stack único decidido el 2026-12-12: `Laravel 13.45 + PHP 8.5.12`. Se alinearon los `.md`
  de raíz, `AGENTS.md`, `memory/` y 14 HTML con reemplazo de texto, sin regenerar.

## Regeneración limpia (2026-12-12)
- Se cerraron los tres bloqueos del generador y se regeneró el corpus completo:
  1. Nombres legales de E22 corregidos en `tools/render_stage.py` y `tools/stages_g.py`
     (Ley 787 de Protección de Datos Personales, Ley 822 de Concertación Tributaria,
     Ley 185 - Código del Trabajo).
  2. ADRs 018 a 024 escritos en `tools/reference_a.py` según `memory/DECISIONS_LOG.md`.
     El R04 anterior traía otros ADRs 018 a 024, ya derogados en la línea del 2026-12-08.
  3. El gate legal de R11 pasó a ser la sección 15 de `tools/reference_r11.py`.
- Otras incoherencias corregidas: `Livewire 4` en todo el corpus (VERSIONES ya decía 4.4.11),
  `Tailwind 4` en E08, `docs/index.json` reporta 156 endpoints únicos y 171 filas declaradas
  (antes decía 171 y `verify_links.py` contaba 156), y R05 ya declara español camelCase en
  código y base de datos, como ADR-024.
- `tools/corpus_meta.py`: ADRS sube de 17 a 24 y `ENDPOINTS_INDEX_JSON` queda en 156.
- Prueba de idempotencia: dos corridas de `build_docs.py` más `rebuild-corpus-html.js` dejan
  los 37 HTML idénticos por md5.

## Pagos en efectivo y reparto de ganancias (2026-12-17)
- No hay pago en línea al inicio: el cliente paga en efectivo al conductor, que registra el cobro en `orders.pagos` (método efectivo).
- Comisión de Thimpson por tipo de servicio (`catalog.servicios`), congelada en `billing.comisiones`; neto del conductor en `fleet.ganancias_conductor` con `depreciacion_centavos`.
- La depreciación del medio del socioconductor se descuenta del neto del conductor, no de la comisión de Thimpson; revisión trimestral.
- Liquidación por turno o al alcanzar 3.000 C$ (o equivalente USD): la app notifica al conductor y a Thimpson; el conductor reporta en oficina y se calcula el reparto.
- Tablas nuevas: `fleet.liquidaciones_conductor`, `billing.liquidaciones_negocio` (enum `estado_liquidacion_caja`).
- Si la diferencia esperado vs entregado supera el umbral, se alerta y se bloquean nuevos turnos hasta conciliar. Todo en `core.registros_auditoria`.
- ADR-027 documenta la decisión.
