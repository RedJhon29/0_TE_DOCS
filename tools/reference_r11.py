"""
reference_r11.py - R11 Blueprint de ingenieria y extensibilidad.

Este documento es la respuesta al riesgo estructural del proyecto: que la base
nazca rigida y cada funcionalidad nueva obligue a reescribir. Define estructura de
repositorios, reglas de dependencia, contextos delimitados, catálogo de puntos de
extensión, estrategia de evolución sin ruptura, NFR con numeros, topologia de
infraestructura, modelo canónico legible por máquina y el playbook para agregar
funcionalidad después de la v1.
"""

from ds import page, section, table, ul, ol, callout, kpis, e, mermaid

# ---------------------------------------------------------------------------
# Diagramas (Mermaid = texto versionable, legible por agentes)
# ---------------------------------------------------------------------------
DEPENDENCY_DSL = """flowchart LR
  subgraph Presentacion
    HTTP[Controllers / Livewire / RN screens]
  end
  subgraph Aplicacion
    UC[Casos de uso / Actions / DTO]
  end
  subgraph Dominio
    ENT[Entidades / Value Objects / Reglas]
    CON[Contratos / Interfaces]
    EVT[Eventos de dominio]
  end
  subgraph Infraestructura
    ORM[Eloquent / Repositorios]
    EXT[Pasarelas / WhatsApp / Mapas / IA]
  end
  HTTP --> UC --> ENT
  UC --> CON
  ORM -. implementa .-> CON
  EXT -. implementa .-> CON
  ENT --> EVT
  ORM --> DB[(PostgreSQL)]
  EVT --> OUT[(Outbox)]"""

SCHEMA_DSL = """flowchart LR
  core[core<br/>inquilinos, usuarios, roles]
  business[business<br/>negocios, miembros]
  catalog[catalog<br/>categorias, servicios, productos]
  orders[orders<br/>pedidos, paradas, items]
  fleet[fleet<br/>conductores, ubicaciones, turnos]
  dispatch[dispatch<br/>ofertas, asignaciones]
  auction[auction<br/>subastas, pujas, cierres]
  cms[cms<br/>paginas, bloques, programaciones]
  chat[chat<br/>sesiones, mensajes]
  billing[billing<br/>planes, suscripciones, facturas]
  notify[notifications<br/>plantillas, entregas]
  ops[ops<br/>registros_auditoria, eventos_salida, feature_flags]

  core --> business --> catalog --> orders
  orders --> fleet --> dispatch
  orders --> billing
  catalog --> auction
  core --> cms
  core --> chat
  core --> notify
  orders --> ops
  dispatch --> ops"""

INFRA_DSL = """flowchart TB
  U[Usuarios: web, apps, WhatsApp] --> EDGE[CDN + WAF + TLS]
  EDGE --> LB[Balanceador Nginx / Traefik]
  LB --> APP1[app-1 PHP-FPM]
  LB --> APP2[app-2 PHP-FPM]
  LB --> REV[Reverb WebSocket]
  APP1 --> PG[(PostgreSQL 16 primary)]
  APP2 --> PG
  PG --> REP[(Replica de lectura)]
  APP1 --> RD[(Redis 7)]
  APP2 --> RD
  WK[Horizon workers] --> RD
  WK --> PG
  APP1 --> OBJ[(Storage S3 compatible)]
  APP1 --> OTEL[OpenTelemetry Collector]
  WK --> OTEL
  OTEL --> MON[Prometheus + Grafana + Sentry]"""

ER_DSL = """erDiagram
  core_inquilinos ||--o{ core_usuarios : "1:N"
  core_inquilinos ||--o{ business_negocios : "1:N"
  core_inquilinos ||--o{ billing_suscripciones : "1:N"
  business_negocios ||--o{ catalog_productos : "1:N"
  catalog_productos ||--o{ catalog_variantes_producto : "1:N"
  core_usuarios ||--o{ orders_pedidos : "solicita"
  orders_pedidos ||--o{ orders_paradas_pedido : "1:N"
  orders_pedidos ||--o{ orders_items_pedido : "1:N"
  catalog_productos ||--o{ orders_items_pedido : "1:N"
  orders_pedidos ||--o{ orders_pagos : "1:N"
  core_usuarios ||--o| fleet_turnos_conductor : "1:1"
  fleet_turnos_conductor ||--o{ fleet_ubicaciones_conductor : "1:N"
  orders_pedidos ||--o{ dispatch_ofertas_despacho : "1:N"
  fleet_turnos_conductor ||--o{ dispatch_ofertas_despacho : "1:N"
  core_inquilinos ||--o{ auction_subastas : "1:N"
  auction_subastas ||--o{ auction_lotes_subasta : "1:N"
  auction_lotes_subasta ||--o{ auction_pujas_subasta : "1:N"
  core_usuarios ||--o{ auction_pujas_subasta : "1:N"
  billing_planes ||--o{ billing_suscripciones : "1:N"
  billing_suscripciones ||--o{ billing_facturas : "1:N"
  orders_pedidos ||--o{ core_eventos_salida : "1:N"

  core_inquilinos {
    bigint id PK
    uuid uuid UK
    string slug
    string nombre
    string estado
  }
  core_usuarios {
    bigint id PK
    uuid uuid UK
    bigint tenant_id FK
    string telefono
    string hash_contrasena
    string estado
    bigint usuario_heredado_id
  }
  orders_pedidos {
    bigint id PK
    uuid uuid UK
    bigint tenant_id FK
    bigint cliente_id FK
    string tipo_servicio
    string estado
    bigint total_centavos
    timestamptz created_at
  }
  dispatch_ofertas_despacho {
    bigint id PK
    uuid uuid UK
    bigint pedido_id FK
    bigint conductor_id FK
    int puntaje
    string estado
    timestamptz expira_at
  }
  core_eventos_salida {
    bigint id PK
    uuid uuid UK
    string tipo_evento
    jsonb carga_util
    string estado
    timestamptz publicado_at
  }"""


def build_R11():
    body = section("00", "Diagnóstico del escaneo estructural", f"""
<p>El corpus v2.1.0 describia bien <em>que</em> construir, pero no fijaba <em>como</em> debe crecer sin
romperse. El escaneo detecto nueve brechas estructurales; todas están corregidas en esta versión y se
resumen aquí para que cualquiera pueda auditar la intervencion.</p>
{table(["#", "Hallazgo", "Severidad", "Riesgo si no se corrige", "Corrección aplicada"], [
    ["1", "Mapas mentales y roadmap con divs CSS y placeholders ('subtitulo'); ER como SVG",
     "Alta", "Un agente no puede interpretar la estructura; la documentacion no es verificable",
     "Diagramas en Mermaid + ASCII, sin imagenes ni placeholders (R00, R09, E01)"],
    ["2", "Prompts sin base de lectura, fronteras, condiciones de parada ni post-tarea",
     "Crítica", "El agente improvisa alcance y declara exito sin evidencia",
     "Motor de prompts con 14 bloques y herencia automatica en las 24 etapas (R06)"],
    ["3", "Sin estructura de carpetas ni regla de dependencias entre capas",
     "Crítica", "Cada módulo crece a su manera; el monolito se vuelve inmantenible",
     "Sección 02 y 03 de este documento, aplicables desde el primer commit"],
    ["4", "Sin catálogo de puntos de extensión",
     "Alta", "Cada tipo de servicio o pasarela nueva exige tocar el núcleo",
     "Sección 05: registro + interfaz + prueba de contrato"],
    ["5", "Sin estrategia de evolución de esquema, API ni eventos",
     "Crítica", "El primer cambio incompatible obliga a ventana de mantenimiento",
     "Sección 06: expand/contract, versionado y deprecacion con plazos"],
    ["6", "NFR sin numeros (solo adjetivos: rápido, escalable)",
     "Alta", "No se puede decidir cuando escalar ni probar que se cumplio",
     "Sección 08: presupuestos medibles para piloto y año 1"],
    ["7", "Sin modelo de datos canónico legible por máquina",
     "Media", "Deriva entre documento, migraciones y código",
     "Sección 10: ER Mermaid + R03 como fuente de nombres"],
    ["8", "Sin Definition of Ready para funcionalidades nuevas",
     "Media", "Se empieza a construir con requisitos incompletos",
     "Sección 12: DoR y DoD de funcionalidad"],
    ["9", "Sin disparadores de escalabilidad por señal",
     "Alta", "Se escala tarde (por incidente) o temprano (por miedo)",
     "Sección 13: señal medible, accion y costo"],
], "Diagnóstico del escaneo v2.2.0 (2026-12-08).")}
{callout("Este documento no reemplaza a las etapas: las gobierna. Si una etapa contradice una regla de "
         "aquí, se corrige la etapa o se escribe un ADR que deroga la regla. Nunca se ignora en silencio.",
         "rule")}
""")

    body += section("01", "Principios y reglas duras", ol([
        "<strong>Monolito modular.</strong> Un despliegue por repositorio, limites por módulo, contratos "
        "internos explicitos. Microservicio solo con ADR y medicion del cuello de botella.",
        "<strong>El dominio no conoce el framework.</strong> Las reglas de negocio no importan HTTP, "
        "Eloquent, Livewire ni el mapa. Si necesita infraestructura, la recibe por interfaz.",
        "<strong>Un dueño por dato.</strong> Solo el módulo propietario escribe sus tablas; los demas "
        "leen por contrato o por evento.",
        "<strong>Multi-tenant por construccion.</strong> <code>tenant_id</code> obligatorio, RLS activo, "
        "prueba con dos tenants en cada endpoint.",
        "<strong>Aditivo por defecto.</strong> Esquema, API y eventos crecen agregando; romper exige "
        "expand/contract y versión nueva.",
        "<strong>Dinero en centavos, tiempo en UTC.</strong> bigint para NIO; presentacion en "
        "America/Managua; nunca float para dinero.",
        "<strong>Idempotencia donde hay dinero o estado.</strong> Webhooks, jobs, asignaciones y "
        "pagos con clave explícita y prueba de doble ejecución.",
        "<strong>Observabilidad por defecto.</strong> request_id, tenant_id y resultado en cada caso de "
        "uso; sin datos personales.",
        "<strong>Feature flags para lo incompleto.</strong> Se despliega apagado, no en rama eterna.",
        "<strong>Presupuesto de cambio.</strong> Si una tarea exige tocar más de 3 módulos, el diseño "
        "esta mal: se replantea antes de escribir código.",
    ]))

    body += section("02", "Estructura canónica de repositorios", f"""
<p>Esta estructura se crea en el primer commit de cada repositorio y no se improvisa después. OpenCode la
usa como contrato: si un archivo nuevo no encaja en esta forma, la tarea esta mal definida.</p>
<pre>{e('''2-ThimpsonExpressAPI/
  app/
    Modules/
      Orders/
        Domain/            Entidades, Value Objects, reglas, contratos, eventos, excepciones
        Application/       Actions (casos de uso), DTOs, Queries, Listeners
        Infrastructure/    Persistence/Eloquent, Providers, integraciones externas
        Presentation/      Http/Controllers, Http/Requests, Http/Resources, Routes
      Identity/  Business/  Catalog/  Dispatch/  Auction/
      CMS/       Chat/      Billing/  Notifications/  Ops/
    Shared/                Money, Clock, TenantContext, Uuid, Pagination
    Providers/ModuleServiceProvider.php   (registra rutas, bindings, policies por módulo)
  config/extensions.php     Registro de puntos de extensión (nunca if/switch en el núcleo)
  config/flags.php          Feature flags declarativos
  routes/api.php            Solo incluye los route files de cada módulo
  database/migrations/      Aditivas, una por cambio logico, nombradas por fecha
  tests/Unit/  tests/Feature/  tests/Integration/  tests/Regression/

1-ThimpsonExpressDB/
  database/migrations/  database/seeders/  database/factories/
  database/sql/         Politicas RLS, particiones, funciones, rollbacks
  docs/                 Convencion de nombres y diccionario (espejo de R03)

4-ThimpsonExpressAppWeb/
  app/Http/  app/Livewire/  resources/views/  resources/js/  resources/css/
  routes/web.php  (SSR; la API se consume solo en el servidor o con Livewire)

5..7-ThimpsonExpressApp*/ (React Native + Expo)
  src/app/            Rutas por archivo (expo-router)
  src/features/       Un directorio por dominio, espejo de los módulos de la API
  src/shared/         cliente API, tokens, dinero, fechas, mapa
  src/store/          estado mínimo; la verdad vive en la API''')}</pre>
{callout("Regla de espejo: los nombres de módulos y de features son los mismos en API, web, móvil y base "
         "de datos. Un dominio nuevo se crea una vez y se réplica con el mismo nombre en las 8 plataformas.",
         "rule")}
{table(["Capa", "Puede importar de", "Prohibido importar de", "Verificación"], [
    ["Domain", "PHP estandar y Domain del mismo módulo", "Laravel, Eloquent, HTTP, UI, otro módulo",
     "PHPStan + regla de arquitectura (deptrac)"],
    ["Application", "Domain, Shared", "Infrastructure concreta, HTTP", "Revisión + deptrac"],
    ["Infrastructure", "Domain, Application, librerias externas", "Presentation", "Revisión"],
    ["Presentation", "Application, DTOs", "Domain interno, Eloquent directo", "Revisión + PHPStan"],
], "Matriz de dependencia permitida. Es verificable, no una recomendacion.")}
""")

    body += section("03", "Reglas de dependencia y fronteras", f"""
<p>La direccion de dependencia es única: Presentacion conoce Aplicación, Aplicación conoce Dominio, e
Infraestructura implementa contratos del Dominio. Nunca al reves. Esto permite cambiar Eloquent, el
proveedor de mapas o la pasarela de pago sin tocar una regla de negocio.</p>
{mermaid(DEPENDENCY_DSL, "Direccion permitida de dependencias dentro de cada módulo.")}
{table(["Regla", "Se cumple cuando", "Como se verifica en CI"], [
    ["El dominio no importa framework", "Ningun archivo en Domain usa Illuminate\\*", "grep + deptrac"],
    ["Un módulo no escribe tablas de otro", "Solo el repositorio dueño hace INSERT/UPDATE",
     "Revisión de migraciones y modelos"],
    ["La API no expone modelos", "Toda salida pasa por Resource/DTO", "PHPStan + revisión"],
    ["Los jobs no contienen reglas", "El job solo invoca una Action", "Revisión de PR"],
    ["Los eventos son inmutables", "Outbox con event_type versionado, nunca editado",
     "Test de contrato de evento"],
    ["Ningun tenant cruza", "Prueba con dos tenants devuelve 404, no 403 con datos", "Test de integración"],
], "Fronteras verificables en cada PR.")}
{callout("Si dos módulos necesitan el mismo dato en tiempo real, se pública un evento; no se comparte la "
         "tabla. Compartir tabla es acoplamiento disfrazado de eficiencia.", "warn")}
""")

    body += section("04", "Contextos delimitados (módulos y esquemas)", f"""
{mermaid(SCHEMA_DSL, "Mapa de esquemas y direccion de dependencia entre contextos.")}
{table(["Módulo", "Responsabilidad única", "Entidades / agregados", "Esquema", "Eventos que pública"], [
    ["Identity", "Tenants, usuarios, roles y sesiones", "Tenant, User, Role", "core",
     "identity.user.created.v1, identity.tenant.suspended.v1"],
    ["Business", "Negocios afiliados y miembros", "Business, BusinessMember", "business",
     "business.business.approved.v1"],
    ["Catalog", "Categorias, productos, variantes e inventario", "Product, Variant, InventoryMovement", "catalog",
     "catalog.product.published.v1, catalog.stock.changed.v1"],
    ["Orders", "Solicitudes de servicio y su ciclo de vida", "Order, OrderStop, OrderItem", "orders",
     "orders.order.created.v1, orders.order.status_changed.v1"],
    ["Dispatch", "Ofertas, asignacion y jornada del rider", "DispatchOffer, Assignment, Shift", "dispatch",
     "dispatch.offer.sent.v1, dispatch.order.assigned.v1"],
    ["Fleet", "Perfiles de rider y trazas GPS", "RiderProfile, RiderLocation", "fleet",
     "fleet.rider.online.v1"],
    ["Auction", "Subastas, lotes, pujas y cierres", "Auction, Lot, Bid, Closure", "auction",
     "auction.bid.placed.v1, auction.closed.v1"],
    ["CMS", "Paginas, bloques y programacion", "Page, Block, Schedule", "cms",
     "cms.page.published.v1"],
    ["Chat", "Sesiones y mensajes de chatbots", "ChatSession, Message", "chat",
     "chat.message.received.v1"],
    ["Billing", "Planes, suscripciones y facturas", "Plan, Subscription, Invoice", "billing",
     "billing.invoice.issued.v1, billing.payment.settled.v1"],
    ["Notifications", "Plantillas y entregas por canal", "Template, Delivery", "notifications",
     "notifications.delivery.failed.v1"],
    ["Ops", "Auditoria, outbox, flags y salud operativa", "AuditLog, OutboxEvent, FeatureFlag", "ops",
     "—"],
], "Un módulo, un esquema, un dueño. Los nombres de tablas se rigen por R03.")}
""")

    body += section("05", "Catálogo de puntos de extensión", f"""
<p>Un punto de extensión es una interfaz con registro: agregar una variante nueva no puede modificar el
núcleo. Cada punto tiene una <strong>prueba de contrato</strong> que toda implementación debe pasar.</p>
{table(["Punto de extensión", "Interfaz / contrato", "Donde se registra", "Ejemplo de variante nueva", "Prueba de contrato"], [
    ["Tipo de servicio", "<code>ServiceFlow</code> (validar, cotizar, paradas, cierre)", "config/extensions.php",
     "Transporte de carga con peso/volumen", "Misma orden puede recorrerse con cada flujo sin cambiar Orders"],
    ["Proveedor de pago", "<code>PaymentGateway</code> (charge, refund, verifyWebhook)", "config/extensions.php",
     "Pasarela local nueva o contra entrega", "Webhook duplicado no cobra dos veces"],
    ["Canal de notificación", "<code>NotificationChannel</code> (send, status)", "config/extensions.php",
     "Push, correo, WhatsApp, SMS", "Reintento y fallback entre canales"],
    ["Estrategia de despacho", "<code>DispatchStrategy</code> (filtros duros, scoring)", "config/extensions.php",
     "Heuristica v1, ML v2", "Restricciones duras se aplican siempre"],
    ["Regla de precio", "<code>PricingStrategy</code> (quote)", "config/extensions.php",
     "Por parada, por distancia, manual", "Total en centavos, sin float, auditable"],
    ["Tipo de bloque CMS", "<code>BlockType</code> (schema, render)", "config/extensions.php",
     "Carrusel, formulario, mapa, testimonios", "Render SSR sin JS y con JS"],
    ["Tipo de formulario", "<code>FormFieldType</code> (validate, render)", "config/extensions.php",
     "Archivo, select dependiente", "Validación server-side obligatoria"],
    ["Intencion de chatbot", "<code>IntentHandler</code> (match, respond)", "config/extensions.php",
     "Rastreo de orden, cotizacion, FAQ", "Mismo cerebro para web y WhatsApp"],
    ["Importador", "<code>Importer</code> (parse, map, validate)", "config/extensions.php",
     "CSV de catálogo, Excel de negocios", "Importacion idempotente por clave externa"],
    ["Reporte", "Definición declarativa (query, columnas, filtros)", "config/extensions.php",
     "Ventas por negocio, carga por rider", "Mismo resultado con filtros y sin ellos"],
], "Extender es registrar una implementación nueva, no editar el núcleo.")}
{callout("Anti-patron prohibido: <code>switch ($type)</code> dentro del dominio. Si aparece un switch de "
         "tipo en el núcleo, falta un registro. Se rechaza en revisión.", "bad")}
""")

    body += section("06", "Evolución sin ruptura (API, datos, eventos, flags)", f"""
{table(["Frente", "Regla de cambio", "Ventana / plazo", "Verificación en CI"], [
    ["API", "Aditivo en /api/v1: campos opcionales y rutas nuevas. Ruptura = /api/v2",
     "Coexistencia minima 90 dias; header Sunset", "oasdiff breaking-change sobre OpenAPI"],
    ["Esquema", "Expand/contract en dos despliegues; renombrar = agregar + backfill + deprecar",
     "Contract en release posterior, con respaldo", "migrate --pretend + prueba de rollback"],
    ["Eventos", "event_type con sufijo de versión; consumidores ignoran campos desconocidos",
     "Dos versiones activas mientras haya consumidores", "Test de contrato de evento"],
    ["Jobs y webhooks", "Idempotencia por clave; reintento con backoff; dead letter revisado",
     "Permanente", "Prueba de doble ejecución"],
    ["Feature flags", "Todo lo incompleto se despliega apagado; kill switch por flag",
     "Flag se retira al estabilizar (max 2 releases)", "Test de flag apagado = comportamiento anterior"],
    ["Dependencias", "Actualizacion por PR dedicado, con changelog leido y pruebas",
     "Mensual, no en el mismo PR de funcionalidad", "composer audit / npm audit"],
], "Ninguna ruptura silenciosa: todo cambio incompatible tiene plan, plazo y verificación.")}
<h3>Secuencia expand/contract (obligatoria)</h3>
{ol([
    "Expand: crear columna/tabla nueva nullable, índices y backfill idempotente por lotes.",
    "Dual write: el código escribe en ambos lados y lee del nuevo con fallback.",
    "Verificar con trafico real una ventana completa antes de continuar.",
    "Contract: en un release posterior, eliminar el lado viejo con respaldo y rollback probado.",
])}
""")

    body += section("07", "Contratos transversales", table(
        ["Contrato", "Regla única", "Ejemplo"],
        [["Envelope de exito", "data, meta, request_id", "{\"data\": {...}, \"meta\": {...}, \"request_id\": \"req_...\"}"],
         ["Envelope de error", "code, message, details, request_id", "{\"error\": {\"code\": \"ORDER_STATE_INVALID\", ...}}"],
         ["Paginacion", "Cursor, no offset, en colecciones grandes", "?cursor=...&limit=50"],
         ["Idempotencia", "Idempotency-Key en POST que crea dinero, orden o puja", "Header obligatorio; 409 si se repite con payload distinto"],
         ["Dinero", "bigint en centavos + currency ISO", "total_centavos=45000, currency=NIO"],
         ["Tiempo", "timestamptz en UTC; presentacion America/Managua", "created_at 2026-12-08T14:00:00Z → 08:00 en Ocotal"],
         ["Identificadores", "bigint interno, UUID v7 público", "id=42, uuid=0190f3..."],
         ["Eventos", "event_id, event_type versionado, occurred_at, payload, tenant_id", "orders.order.created.v1"],
         ["Archivos", "Storage S3 compatible con URL firmada; nunca binario en la DB", "proof_url expira en 15 min"],
         ["Logs", "JSON con request_id, tenant_id, resultado; sin datos personales", "{\"level\":\"info\",\"request_id\":\"...\"}"]],
    ))

    body += section("08", "NFR y presupuestos medibles", f"""
<p>Un NFR sin número no es un requisito. Estos son los presupuestos de la versión piloto y del primer
año; se miden con las métricas de E21 y se revisan al cerrar cada fase.</p>
{table(["Dimension", "Piloto Ocotal", "Año 1", "Como se mide"], [
    ["Usuarios concurrentes", "200", "2 000", "k6 en staging + métricas de producción"],
    ["API p95 (lecturas)", "< 300 ms", "< 200 ms", "Histograma por ruta en Prometheus"],
    ["Creacion de orden p95", "< 800 ms", "< 500 ms", "Traza OTel del caso de uso"],
    ["Oferta de despacho p95", "< 2 s", "< 1 s", "Tiempo entre created_at y offer.sent"],
    ["Disponibilidad", "99.5% mensual", "99.9% mensual", "Sonda externa cada minuto"],
    ["Tasa de error 5xx", "< 1%", "< 0.1%", "Conteo por request_id"],
    ["Ordenes por dia", "500", "10 000", "Métrica de negocio diaria"],
    ["Ingesta GPS", "20 riders cada 5 s", "500 riders cada 5 s", "Filas/s en fleet.ubicaciones_conductor"],
    ["Tamano de base", "< 20 GB", "< 200 GB", "pg_database_size"],
    ["RTO / RPO", "2 h / 15 min", "1 h / 5 min", "Simulacro trimestral de restauracion"],
    ["Entrega de notificación", "< 30 s", "< 15 s", "Marca de tiempo de envio vs recepcion"],
], "Presupuesto, no promesa: si no se mide, se reporta NO VERIFICADO.")}
{callout("Regla de capacidad: se escala cuando la señal de la sección 13 lo indica, con medicion "
         "anexada. Escalar antes de medir es gasto; escalar después del incidente es dano.", "warn")}
""")

    body += section("09", "Infraestructura, entornos y continuidad", f"""
{mermaid(INFRA_DSL, "Topologia objetivo del piloto: dos instancias de aplicación, PostgreSQL con réplica, Redis y Horizon.")}
{table(["Componente", "Piloto (Ocotal)", "Año 1", "Nota de operación"], [
    ["app", "2 x 2 vCPU / 4 GB", "4 x 4 vCPU / 8 GB", "Sin estado; escalado horizontal detras del balanceador"],
    ["PostgreSQL", "4 vCPU / 16 GB / 200 GB SSD", "8 vCPU / 32 GB / 1 TB SSD", "PgBouncer en modo transaction; réplica de lectura"],
    ["Redis", "1 GB, persistencia AOF", "4 GB, AOF + réplica", "Colas, cache, locks, sesiones de Reverb"],
    ["Reverb", "1 x 2 vCPU", "2 x 2 vCPU", "Clientes resincronizan por polling si cae"],
    ["Horizon", "2 workers, 4 procesos", "6 workers", "Supervisor por cola; dead letter revisada"],
    ["Storage", "S3 compatible 100 GB", "1 TB", "Comprobantes y fotos con URL firmada"],
], "Dimensionamiento inicial; se ajusta con la señal de la sección 13.")}
<h3>Entornos y secretos</h3>
{ul([
    "<strong>local:</strong> Docker Compose (app, PostgreSQL+PostGIS, Redis, Mailpit); datos sinteticos.",
    "<strong>staging:</strong> copia anonimizada de producción; mismas versiones de motor; pruebas de migración aquí primero.",
    "<strong>producción:</strong> acceso por VPN, sin SSH directo a la base, auditoria de accesos.",
    "<strong>secretos:</strong> gestor de secretos del proveedor o variables cifradas; rotacion trimestral; nunca en git ni en logs.",
    "<strong>respaldos:</strong> base diaria completa + WAL cada 15 min; retención 30 dias; restauracion probada cada trimestre.",
])}
{callout("Ningun despliegue se considera exitoso sin health check, migración reversible y rollback "
         "automático probado. El runbook RB-10 de R08 describe el procedimiento.", "rule")}
""")

    body += section("10", "Modelo de datos canónico (legible por máquina)", f"""
<p>Este es el núcleo del modelo en DSL Mermaid. El detalle de columnas, índices, constraints y politicas
de retención vive en <code>R03_Diccionario_Datos.html</code>; aquí esta la forma que un agente necesita
para razonar sobre relaciones sin interpretar una imagen.</p>
{mermaid(ER_DSL, "Agregados raiz y relaciones. Toda tabla de negocio lleva tenant_id con RLS.")}
{ul([
    "<strong>Fuente de nombres:</strong> R03. Si un nombre no esta en R03, no se crea la tabla.",
    "<strong>Propietario:</strong> cada tabla pertenece a un solo módulo (sección 04).",
    "<strong>Inmutables:</strong> pujas, movimientos_inventario, historial_estado_pedido, registros_auditoria, eventos_salida.",
        "<strong>Particionadas:</strong> ubicaciones_conductor (mensual), eventos_salida (mensual), registros_auditoria (mensual).",
    "<strong>Compatibilidad:</strong> la tabla <code>users</code> existente se migra de forma aditiva con <code>usuario_heredado_id</code>.",
])}
""")

    body += section("11", "Playbook: agregar funcionalidad después de la v1", f"""
<p>Este es el procedimiento obligatorio para cualquier funcionalidad nueva una vez lanzada la v1. Existe
para que crecer no rompa lo que ya funciona.</p>
{ol([
    "<strong>Requisito:</strong> escribe la funcionalidad como resultado observable y criterio de aceptación. Si no cabe, se parte.",
    "<strong>Clasifica:</strong> decide si es (a) nueva variante de un punto de extensión, (b) nuevo caso de uso en un módulo existente, o (c) módulo nuevo. La opcion (c) requiere ADR.",
    "<strong>Impacto:</strong> lista tablas, endpoints, permisos, eventos, pantallas y reportes afectados. Si toca más de 3 módulos, replantea.",
    "<strong>Contrato:</strong> define DTO, ruta, evento y errores antes de código. Nunca inventes nombres fuera de R03.",
    "<strong>Datos:</strong> migración aditiva con índices y constraints nombrados; sin rename ni drop en el mismo cambio.",
    "<strong>Dominio:</strong> implementa la regla con prueba unitaria propia; sin lógica en controlador ni job.",
    "<strong>Aplicación:</strong> caso de uso transaccional, idempotente y observable.",
    "<strong>Presentacion:</strong> ruta con FormRequest, Policy y Resource; sin exponer modelos.",
    "<strong>Eventos:</strong> pública por outbox con <code>tipo_evento</code> versionado dentro de la transacción.",
    "<strong>UI:</strong> si hay pantalla nueva, usa el componente compartido; un solo mapa por vista operativa.",
    "<strong>Flags:</strong> despliega apagado; documenta el flag y su condicion de retiro.",
    "<strong>Pruebas:</strong> unidad, integración con PostgreSQL real, concurrencia en lo que mueve dinero o estado.",
    "<strong>Documentacion:</strong> actualiza R01, R02/R03 si cambio el contrato, memoria y bitácora en el mismo commit.",
    "<strong>Observabilidad:</strong> agrega SLI, alerta con runbook y panel si aplica.",
    "<strong>Cierre:</strong> auditoria tipo PB-06; sin bloqueantes abiertos no hay cierre.",
])}
<h3>Checklist de impacto (se pega en el PR)</h3>
{table(["Pregunta", "Si la respuesta es si"], [
    ["Crea una tabla o columna", "Migración aditiva + R03 actualizado"],
    ["Expone o cambia un endpoint", "R02 actualizado + prueba de contrato + versión revisada"],
    ["Pública o consume un evento", "event_type versionado + prueba de contrato"],
    ["Mueve dinero o inventario", "Idempotencia + transacción + prueba de concurrencia"],
    ["Muestra datos de otra persona o tenant", "Policy + prueba con dos tenants"],
    ["Agrega una pantalla operativa", "Un solo mapa + estado vacio + estado de error"],
    ["Agrega una dependencia externa", "ADR + justificacion de peso + plan de fallo"],
    ["Toca más de 3 módulos", "Replantear el diseño antes de codificar"],
], "Si alguna respuesta deja un artefacto sin actualizar, el PR no se fusiona.")}
""")

    body += section("12", "Definition of Ready y Definition of Done de funcionalidad", f"""
<h3>Definition of Ready (antes de empezar)</h3>
{ul([
    "Resultado observable escrito en una frase, con criterio de aceptación binario.",
    "Módulo dueño identificado y punto de extensión decidido (nuevo, existente o módulo nuevo con ADR).",
    "Contratos nombrados: tablas, rutas, eventos y permisos, alineados con R02/R03.",
    "Impacto en las 8 plataformas identificado (que cambia en web, apps, paneles).",
    "Presupuesto de cambio dentro de 12 archivos y 3 módulos; si no, dividido.",
    "Datos de prueba definidos; sin datos personales reales.",
])}
<h3>Definition of Done (para cerrar)</h3>
{ul([
    "Prueba que falla si se rompe la regla de negocio, y suite completa en verde.",
    "PHPStan nivel 8 y Pint sin hallazgos; ESLint/TS estricto en web y móvil.",
    "Contrato de API y diccionario de datos actualizados en el mismo commit.",
    "Migración aditiva probada en staging con rollback documentado.",
    "Flag apagado verificado: el sistema se comporta igual que antes.",
    "Observabilidad: log con request_id, SLI y alerta con runbook si aplica.",
    "R01, memoria y bitácora actualizados; sin TODOs en rutas críticas.",
])}
{callout("Una funcionalidad 'casi lista' no se despliega encendida. Se despliega apagada, y se enciende "
         "cuando cumple el DoD completo. Esa es la diferencia entre crecer y romperse.", "ok")}
""")

    body += section("13", "Escalabilidad: señales, umbrales y acciones", table(
        ["Señal medible", "Umbral", "Accion inmediata", "Accion estructural"],
        [["Profundidad de cola Horizon", "> 1 000 durante 5 min", "Escalar workers", "Separar colas por dominio (dispatch, notify, media)"],
         ["p95 de consulta de catálogo", "> 150 ms", "Revisar plan y cache", "Índice compuesto + réplica de lectura"],
         ["Ofertas de despacho sin aceptar", "> 3 min en zona con riders", "Ampliar radio con aprobacion", "Revisar estrategia y turnos"],
         ["Filas en fleet.ubicaciones_conductor", "> 50 M por particion anual", "Verificar retención", "Particion mensual + agregados"],
         ["Tasa de 5xx", "> 1% durante 5 min", "Rollback del ultimo despliegue", "Prueba de carga en CI y limite de conexiones"],
         ["Latencia de Reverb", "> 2 s en eventos", "Resincronizar clientes por polling", "Segunda instancia y canales por zona"],
         ["Uso de disco de base", "> 75%", "Rotar y archivar", "Ampliar volumen y politica de retención"],
         ["Lag de réplica", "> 5 s", "Enviar lecturas al primario", "Revisar escritura por lote y red"],
         ["Costo de WhatsApp", "> presupuesto mensual", "Bajar plantillas no críticas", "Priorizar push y correo como fallback"]],
        "Escalar por señal, no por miedo ni por incidente."))

    body += section("14", "Cómo consumir este corpus con OpenCode", f"""
<p>No se lee todo: se lee lo que la tarea necesita. Esta tabla evita cargar contexto innecesario.</p>
{table(["Tipo de tarea", "Documentos obligatorios", "Documento auxiliar"], [
    ["Scaffold o estructura", "AGENTS.md, R11 (02–03), R05", "E00"],
    ["Modelo de datos", "R03, R11 (10), E01", "R02"],
    ["Endpoint nuevo", "R02, R03, R06 (PB-02), R11 (07)", "E02/E03"],
    ["Variante de negocio", "R11 (05), R06 (PB-03)", "Etapa del dominio"],
    ["Cambio de esquema", "R03, R11 (06), R06 (PB-04)", "R08"],
    ["Bug en producción", "R08, R06 (PB-05)", "E21"],
    ["Cierre de etapa", "R06 (PB-06), R01, R11 (12)", "Bitácora de la etapa"],
    ["Infraestructura", "R11 (08–09), E21, R08", "E22"],
], "Contexto por referencia: la ruta basta, no se pega el documento.")}
{callout("El corpus esta disenado para leerse por secciones y por referencias. Un agente que recibe "
         "rutas concretas trabaja mejor y cuesta menos que uno que recibe 34 documentos completos.", "info")}
{callout('<b>Vigencia.</b> Este documento es la base estructural vigente desde v2.2.0. Cualquier cambio '
         'a estas reglas requiere un ADR nuevo que derogue el criterio anterior; no se edita en silencio.',
         'rule')}
""")

    body += section("15", "Gate legal del Definition of Done (DoR y DoD)", f"""
<p><strong>Propósito.</strong> Todo entregable que implique tratamiento de datos personales o toma de
"
"decisiones automatizadas pasa por el filtro legal antes de considerarse terminado.</p>
<p><strong>Definition of Ready (DoR).</strong> Antes de iniciar un ticket que involucre datos personales, el
"
"equipo cumple cuatro pasos:</p>
{ol([
    "Identificar la base legal: Ley 787 de Protección de Datos Personales, consentimiento o interés "
    "legítimo.",
    "Definir la categoría del dato: pública, interna, confidencial o restrictida.",
    "Designar responsable y encargado del tratamiento.",
    "Establecer plazo de retención y criterio de borrado.",
])}
<p><strong>Definition of Done (DoD).</strong> Un ticket se cierra solo si:</p>
{ol([
    "Cumple el DoR legal.",
    "Cada dato tiene clasificación declarada.",
    "La política RLS del tenant está definida y probada.",
    "Hay responsable nombrado para una eventual brecha.",
    "El runbook de fuga de datos de R08 está enlazado.",
])}
{callout("Lo incompleto que toca requisitos legales se despliega apagado con <code>config/flags.php</code> "
         "y se activa por escrito después de la revisión legal.", "warn", "Regla")}
""")

    toc = [("s00", "Diagnóstico del escaneo"), ("s01", "Principios y reglas duras"),
           ("s02", "Estructura de repositorios"), ("s03", "Dependencias y fronteras"),
           ("s04", "Contextos delimitados"), ("s05", "Puntos de extensión"),
           ("s06", "Evolución sin ruptura"), ("s07", "Contratos transversales"),
           ("s08", "NFR y presupuestos"), ("s09", "Infraestructura y continuidad"),
           ("s10", "Modelo canónico"), ("s11", "Playbook post-v1"),
           ("s12", "DoR y DoD"), ("s13", "Escalabilidad"), ("s14", "Consumo con OpenCode"),
           ("s15", "Gate legal del DoD")]
    return page("R11 · Blueprint de ingenieria y extensibilidad",
                "Estructura canónica, reglas de dependencia, puntos de extensión, NFR medibles y playbook "
                "para crecer sin romper la plataforma.",
                body, toc, [("", "Referencia"), ("info", "Arquitectura"), ("ok", "Base extensible")],
                crumb='<a href="index.html">Índice</a> / Referencias / R11')
