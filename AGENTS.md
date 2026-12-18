# AGENTS.md — Reglas permanentes para agentes de código

## Identidad del proyecto
Ecosistema Servicio Express Thimpson. 8 repositorios, 24 etapas, operación inicial en Ocotal.

## Stack decidido (no negociable sin ADR)
- Backend: Laravel 13.45, PHP 8.5.12 (parcheado contra php2shell y con actualizaciones de seguridad vigentes), PostgreSQL 18.3 + PostGIS 3.7.0 (ADR-030), Redis 7, Laravel Reverb, Horizon.
- Web pública: Blade + Livewire 4 + Alpine + Tailwind (SSR, SEO real).
- Móvil: React Native + Expo.
- Canales: WhatsApp Cloud API de Meta.
- Moneda: NIO en centavos (bigint).
- Zona horaria: almacenamiento UTC, presentación America/Managua.

## Convenciones
- Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en español de Nicaragua, con notación camelCase (PascalCase para clases). La interfaz y la documentación también en español de Nicaragua.
- Base en inglés solo para columnas de framework: `id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`. Todo lo demás (tablas, columnas de dominio, enums y sus valores) va en español, en plural para tablas y `snake_case` para columnas. Dinero con sufijo `_centavos`; tiempo con sufijo `_at`.
- Base de datos creada desde cero (ADR-028): no se migra ni se conserva la tabla `users` ni `usuario_heredado_id`; la identidad vive en `core.usuarios`.
- Conventional Commits. Ramas cortas desde `main`.
- PSR-12 + Laravel Pint + PHPStan nivel 8/9; PHP 8.5.12 con strict_types, readonly, enums.
- REGLA NO NEGOCIABLE: la versión de PHP debe estar parcheada contra php2shell; Laravel y el resto del stack deben ser compatibles y estar actualizados; OpenCode debe orquestar los agentes, skills y plugins ya instalados en el entorno de la otra PC de forma inteligente y eficiente, sin reinstalar ni duplicar.
- ESLint estricto + Prettier para JS/TS. TypeScript en modo strict.
- Monolito modular. Multi-tenancy con `tenant_id` + RLS.
- Una sola API (`/api/v1`) para todas las plataformas.
- Modelo de datos: fuente única en `schema/model.yaml`; `R03`, el ER de E01 y `docs/openapi.yaml` se generan con `tools/build_docs.py`, nunca se editan a mano.

## Arquitectura modular (obligatoria, ver `R11_Blueprint_Ingenieria_Extensibilidad.html`)
- Cada módulo vive en `app/Modules/<Dominio>/` con cuatro capas: `Domain/`, `Application/`,
  `Infrastructure/`, `Presentation/`. Módulos canónicos: Identity, Business, Catalog, Orders,
  Dispatch, Fleet, Auction, CMS, Chat, Billing, Notifications, Ops.
- Dependencia en una sola dirección: Presentation → Application → Domain ← Infrastructure.
  Prohibido que `Domain` importe Laravel, Eloquent, HTTP, UI o el mapa.
- Un módulo es dueño de sus tablas y su esquema: solo él escribe; los demás leen por contrato o evento.
- Nombres de módulos, features y tablas son idénticos en API, web, móvil y base de datos.

## Extensibilidad y evolución
- Lo nuevo se agrega por **registro + interfaz** (`config/extensions.php`), nunca con `if`/`switch`
  de tipo dentro del núcleo. Puntos: tipo de servicio, pasarela de pago, canal de notificación,
  estrategia de despacho, regla de precio, tipo de bloque CMS, intención de chatbot, importador.
- Cambios de API, esquema y eventos son **aditivos**. Romper exige `/api/v2`, migración
  expand/contract en dos despliegues y periodo de coexistencia (mínimo 90 días para API).
- Lo incompleto se despliega **apagado** con feature flag; nunca en rama eterna.
- Si una tarea exige tocar más de 3 módulos o 12 archivos, el diseño está mal: se replantea antes.

## Prompts para OpenCode (ver `R06_Playbook_Prompts.html`)
- Todo prompt lleva 14 bloques: ROL, BASE DE LECTURA, CONTEXTO, OBJETIVO, ALCANCE, PROHIBIDO,
  FRONTERAS, REGLAS, PASOS, VERIFICACIÓN, ACEPTACIÓN, ENTREGA, PRESUPUESTO, PARADA + POST-TAREA.
- Un prompt sin archivos autorizados y sin verificación no se envía.

## Prohibiciones
- No microservicios sin ADR que demuestre el cuello de botella.
- No SQL crudo sin bindings.
- No secretos en el repositorio ni en logs.
- No datos personales en logs.
- No romper un contrato de API existente (crear `/api/v2`).
- No declarar una tarea terminada sin evidencia de verificación.
- No editar un ADR en silencio: se escribe uno nuevo que lo deroga.

## Memoria
- Actualizar `memory/PROJECT_MEMORY.md` en el mismo commit que el código.
- Bitácora de la etapa en el mismo commit.
- Toda funcionalidad nueva cumple el Definition of Ready y el Definition of Done de `R11` §12.

## Economía de tokens
- Una etapa por sesión. Contexto por referencia, nunca pegado.
- Prompts con archivos autorizados, pasos, verificación y criterios de aceptación.

## Mapas y tiempo real
- Un solo mapa operativo por vista; solo posición de riders, órdenes activas, ofertas y alertas en tiempo real.
- Posición del rider solo se comparte con el cliente mientras la orden está activa.

## Base de datos existente
- No se renombra ni se elimina nada: la base se crea desde cero con `core.usuarios` como tabla de identidad (ADR-028).
- Seguir la convención de nombres de tablas/campos (R05/R03).
