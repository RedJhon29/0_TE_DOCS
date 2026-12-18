"""
reference_a.py - Documentos de referencia R00 a R05.
Mapa mental, trazabilidad, contratos API, diccionario de datos, ADRs, glosario.
"""

from ds import (page, section, table, ul, ol, cards, callout, kpis, e, escape, mermaid)
import sys
sys.path.insert(0, ".")
from versiones import LAREVEL, PHP, TAILWIND, BOOTSTRAP
from stage_common import (PLATFORM_MAP, GLOBAL_STACK, DB_TABLE_NAMING,
                          PHP_MODERN_STANDARDS, MAPS_REALTIME_POLICY, IA_ASSIGNMENT_POLICY)

# ---------------------------------------------------------------------------
# R00 - Mapa mental del ecosistema
# ---------------------------------------------------------------------------
def build_R00(stages):
    tree = r"""ECOSISTEMA SERVICIO EXPRESS THIMPSON
│
├── GOBIERNO (E00) ── ADRs, estándares, glosario, DoD
│
├── NÚCLEO DE DATOS
│   ├── E01 · Base de datos PostgreSQL (multi-tenant, RLS, particiones)
│   └── E02/E03 · API REST + Gateway (contratos, auth, rate limit)
│
├── OPERACIÓN INTERNA
│   ├── E04/E05 · Panel Administrativo (núcleo + consola operativa + IA)
│   └── E06/E07 · Panel de Negocios (núcleo + inventario avanzado)
│
├── CARA AL PÚBLICO
│   ├── E08 · Web base (SEO, accesibilidad, suscripción)
│   ├── E09 · Marketplace + checkout + entrega obligatoria
│   ├── E10 · Subastas (pujas, cierre 20 d, republicación 40%/50%)
│   └── E11 · CMS programable + formularios dinámicos
│
├── MÓVIL
│   ├── E12 · App Cliente (paridad con web)
│   ├── E13 · App Conductor (offline-first, ganancias)
│   └── E14 · App Negocios (publicación rápida)
│
├── AUTOMATIZACIÓN
│   ├── E15 · Chatbot web (flujo determinista + RAG)
│   ├── E16 · Chatbot WhatsApp (Cloud API, mismo cerebro)
│   ├── E17 · Motor de asignación (3.5 km, 3 órdenes)
│   └── E18 · Tiempo real, colas y notificaciones
│
├── MONETIZACIÓN Y CALIDAD
│   ├── E19 · Planes y facturación
│   ├── E20 · QA y estrés
│   ├── E21 · CI/CD y observabilidad
│   └── E22 · Seguridad y cumplimiento
│
└── LANZAMIENTO
    └── E23 · Piloto y lanzamiento en Ocotal"""
    body = ""
    body += section("00", "Cómo usar este mapa", f"""
<p>Este documento es la puerta de entrada al corpus. Si un desarrollador nuevo llega al proyecto, debe
poder responder en 15 minutos: qué es el ecosistema, qué plataformas lo componen, cómo se relacionan y
dónde está el documento de la etapa que va a tocar. El mapa mental es la respuesta visual; la matriz
de trazabilidad (<code>R01</code>) es la respuesta tabular.</p>
{callout("Regla: si una etapa nueva no aparece en este mapa y en la matriz de trazabilidad, no existe "
         "para el resto del equipo.", "rule", "Gobernanza")}
""")
    body += section("01", "Mapa mental del ecosistema", f'<pre class="tree">{e(tree)}</pre>')
    mindmap_dsl = """mindmap
  root((Thimpson Express))
    Gobierno
      E00 ADRs y estandares
    Núcleo de datos
      E01 PostgreSQL multi-tenant
      E02 API REST core
      E03 Gateway y seguridad
    Operación interna
      E04 Panel admin núcleo
      E05 Panel admin operativo
      E06 Panel negocios núcleo
      E07 Panel negocios avanzado
    Cara al público
      E08 Web base
      E09 Marketplace
      E10 Subastas
      E11 CMS y formularios
    Móvil
      E12 App cliente
      E13 App conductor
      E14 App negocios
    Automatizacion
      E15 Chatbot web
      E16 Chatbot WhatsApp
      E17 Motor de asignacion
      E18 Tiempo real y colas
    Monetizacion y calidad
      E19 Planes y facturacion
      E20 QA y estres
      E21 CI CD y observabilidad
      E22 Seguridad y cumplimiento
    Lanzamiento
      E23 Piloto Ocotal"""
    body += section("07", "Mapa mental visual (Mermaid)", f"""
<p>El mapa visual es <strong>texto Mermaid</strong>, no una imagen: se renderiza en el navegador y, si
no hay JS o lo lee un agente, queda como DSL estructurado con la jerarquía explícita. Se edita con
cualquier editor de texto y se versiona en git como el resto del corpus.</p>
{mermaid(mindmap_dsl, "Jerarquía de bloques y etapas. Fuente de verdad para agentes: indentación = nivel.")}
{callout("Cada rama es una etapa o grupo de etapas. Si una etapa nueva no aparece aquí y en R01, no "
         "existe para el resto del equipo.", "info")}
""")
    body += section("02", "Mapa de plataformas", PLATFORM_MAP)
    body += section("03", "Stack decidido", GLOBAL_STACK)
    body += section("04", "Flujo de datos de un pedido", f"""
<pre>{e('''Cliente (web/app/chat) --solicitud--> API --transacción--> PostgreSQL
                                      |                      |
                                      +--> outbox --> Redis --> Reverb --> seguimiento en vivo
                                      |
                                      +--> motor de asignación --> oferta a rider --> aceptación
                                      |
                                      +--> notificaciones (push/correo/WhatsApp) --> cliente y rider
                                      |
                                      +--> comisión --> facturación (E19)''')}</pre>
{mermaid('''flowchart TD
  C[Cliente: web, app o chat] -->|solicitud| A[API /api/v1]
  A -->|transaccion| DB[(PostgreSQL 18.3)]
  A -->|outbox| RD[(Redis 7)]
  RD --> RV[Reverb WebSocket]
  RV -->|seguimiento en vivo| C
  A --> D[Motor de asignacion]
  D -->|oferta 60 s| R[Rider]
  R -->|aceptacion| D
  D --> A
  A --> N[Notificaciones push, correo, WhatsApp]
  N --> C
  N --> R
  A --> F[Comision y facturacion E19]
  F --> DB''', "Mismo flujo en Mermaid: cada arista es un contrato observable, no una llamada implicita.")}
{callout("Toda flecha que cruza plataformas pasa por la API. Ninguna plataforma lee ni escribe tablas de otra.", "rule")}
""")
    body += section("05", "Dependencias entre etapas", table(
        ["Etapa", "Depende de", "Habilita"],
        [(f"<code>E{s['num']}</code>", e(", ".join(s.get("depends", ["—"]))),
          e(", ".join(s.get("related", ["—"])))) for s in stages]))
    body += section("06", "Lectura recomendada por rol", table(
        ["Rol", "Orden de lectura", "Objetivo"],
        [["CEO / Product Owner", "E00, R09, E23", "Entender alcance, roadmap y lanzamiento"],
         ["Arquitecto", "E00, E01, E02, E03, R04", "Decisiones y contratos"],
         ["Backend", "E01–E03, E17, E18, E19", "Datos, API, automatización"],
         ["Frontend web", "E08–E11", "Web pública y CMS"],
         ["Mobile", "E12–E14", "Apps cliente, conductor y negocios"],
         ["IA", "E15, E16", "Chatbots y canales"],
         ["QA / SRE", "E20, E21, R08", "Calidad y operación"],
         ["Seguridad / Legal", "E22, E03", "Cumplimiento y perímetro"]],
    ))
    platform_dsl = """flowchart LR
  subgraph Datos["P1 - Capa de datos"]
    P1[(P1 PostgreSQL 18.3 + PostGIS 3.7.0)]
  end
  subgraph NucleoApi["P2 - API REST + Gateway"]
    GW[Gateway: auth, rate limit, CORS]
    API[API /api/v1]
  end
  subgraph Consumo["Plataformas de consumo"]
    P3[P3 Panel administrativo]
    P4[P4 App web pública]
    P5[P5 App cliente]
    P6[P6 App conductor]
    P7[P7 App negocios]
    P8[P8 Panel de negocios]
  end
  GW --> API --> P1
  P3 --> GW
  P4 --> GW
  P5 --> GW
  P6 --> GW
  P7 --> GW
  P8 --> GW
  API -. eventos outbox .-> R[(Redis 7)]
  R -. WebSocket .-> P4
  R -. WebSocket .-> P5
  R -. WebSocket .-> P6
  R -. WebSocket .-> P3"""
    body += section("08", "Mapa de dependencia entre plataformas (Mermaid)", f"""
<p>Regla estructural verificable: ninguna plataforma de consumo habla con la base de datos; todas
atraviesan el gateway y la API. El diagrama es DSL, por lo que un agente puede comprobar la dirección
permitida de dependencias sin interpretar una imagen.</p>
{mermaid(platform_dsl, "Dependencias permitidas. Toda flecha que cruza plataformas pasa por la API.")}
{callout("Si un diagrama y una tabla se contradicen, gana la tabla de R01 y se corrige el diagrama en "
         "el mismo commit.", "warn")}
""")
    toc = [("s00", "Cómo usar este mapa"), ("s01", "Mapa mental"), ("s07", "Mapa mental Mermaid"),
           ("s08", "Dependencias entre plataformas"), ("s02", "Mapa de plataformas"), ("s03", "Stack"),
           ("s04", "Flujo de datos"), ("s05", "Dependencias"), ("s06", "Lectura por rol")]
    return page("R00 · Mapa mental del ecosistema", "Vista de conjunto del ecosistema Thimpson Express: "
                "plataformas, stack, flujo de datos y dependencias entre etapas.", body, toc,
                [("", "Referencia"), ("info", "Mapa mental")],
                crumb='<a href="index.html">Índice</a> / Referencias / R00')


# ---------------------------------------------------------------------------
# R04 - ADRs
# ---------------------------------------------------------------------------
ADRS = [
    ("ADR-001", "Monolito modular en lugar de microservicios", "Aceptado",
     "Ocho repositorios ya son suficientes complejidad. Los límites se garantizan por módulo y contrato, "
     "no por red.",
     "Se evaluó microservicios por dominio. Se descarta por complejidad operativa prematura: el equipo "
     "no tiene capacidad para operar 8+ servicios en producción. La extracción a servicio se justifica "
     "cuando exista una medición que demuestre el cuello de botella.",
     "Menor complejidad operativa, un solo despliegue por repositorio, transacciones locales simples. "
     "Costo: si un módulo crece mucho, la extracción será un proyecto propio."),
    ("ADR-002", "Multi-tenancy de esquema compartido con tenant_id y RLS", "Aceptado",
     "Se necesita aislar datos por negocio y por inquilino sin multiplicar bases de datos.",
     "Se evaluó schema-per-tenant y database-per-tenant. Se descarta por costo de respaldo, migración y "
     "operación con cientos de negocios pequeños. El esquema compartido con RLS da aislamiento real con "
     "una sola base.",
     "Un solo esquema, migraciones simples, respaldo único. Costo: RLS debe estar bien configurado o hay "
     "fuga de datos."),
    ("ADR-003", "Una sola API para todas las plataformas", "Aceptado",
     "Ocho clientes consumiendo los mismos datos necesitan un único contrato.",
     "Se evaluó una API por plataforma. Se descarta por duplicación de reglas y por 8 formas de paginar, "
     "autenticar y versionar. Un gateway único evita la divergencia.",
     "Un contrato, un lugar para las reglas, un punto de auditoría. Costo: la API es el cuello de "
     "botella único, por eso se mide y se escala horizontalmente."),
    ("ADR-004", "Laravel 13.45 + PHP 8.5.12 para backend", "Aceptado",
     "Se necesita un framework maduro con ORM, colas, scheduler y ecosistema.",
     "Se evaluó Node.js/NestJS y Django. Se descarta por la experiencia del equipo y por la madurez de "
     "Eloquent, Horizon y Sanctum para este tipo de proyecto.",
     "Equipo productivo desde el día uno, ecosistema estable. Costo: rendimiento inferior a Go/Rust en "
     "casos extremos, mitigado con caché y colas."),
    ("ADR-005", "PostgreSQL 16 + PostGIS", "Aceptado",
     "Se necesita integridad transaccional, geoespacial y particiones.",
     "Se evaluó MySQL y MongoDB. Se descarta MySQL por funciones geoespaciales y particiones más "
     "limitadas; MongoDB por falta de integridad referencial para dinero y pedidos.",
     "Integridad fuerte, geoespacial nativo, particiones. Costo: requiere DBA competente."),
    ("ADR-006", "React Native + Expo para móvil", "Aceptado",
     "Se necesita un código para Android e iOS con entrega OTA.",
     "Se evaluó Flutter y desarrollo nativo. Se descarta Flutter por el ecosistema JS existente y nativo "
     "por costo y tiempo.",
     "Un solo código, builds con EAS, actualizaciones OTA. Costo: dependencia de Expo y limitaciones "
     "nativas puntuales."),
    ("ADR-007", "WhatsApp Cloud API de Meta", "Aceptado",
     "Se necesita un canal oficial de WhatsApp sin intermediarios.",
     "Se evaluó Twilio y 360dialog. Se descarta por costo y por dependencia de intermediario; Cloud API "
     "es el canal oficial con plantillas aprobadas.",
     "Costo por conversación predecible, sin intermediario. Costo: gestión de plantillas y restricciones "
     "de ventana."),
    ("ADR-008", "Laravel Reverb para tiempo real", "Aceptado",
     "Se necesita WebSocket autoalojado con control total.",
     "Se evaluó Pusher y Ably. Se descarta por costo por conexión y por dependencia externa.",
     "Costo fijo, control total, integración nativa. Costo: operación propia y escalado manual."),
    ("ADR-009", "Laravel Horizon + Redis para colas", "Aceptado",
     "Se necesita colas confiables con supervisión.",
     "Se evaluó RabbitMQ y SQS. Se descarta por complejidad operativa adicional sin beneficio medible "
     "en esta escala.",
     "Integración nativa, supervisión visual, reintentos. Costo: Redis como punto único de fallo, "
     "mitigado con persistencia."),
    ("ADR-010", "Moneda en centavos (bigint)", "Aceptado",
     "El dinero no tolera errores de redondeo.",
     "Se evaluó decimal(12,2). Se descarta por ambigüedad en operaciones y por convención de la "
     "industria de guardar en la menor unidad.",
     "Cero errores de redondeo, comparaciones exactas. Costo: conversión en la presentación."),
    ("ADR-011", "Render en servidor para la web pública", "Aceptado",
     "Se necesita SEO real y rendimiento en gama media.",
     "Se evaluó SPA con React/Vue. Se descarta por SEO dependiente de JS y por peso en dispositivos "
     "modestos.",
     "SEO real, carga rápida, menos JavaScript. Costo: menos interactividad rica, resuelta con Livewire."),
    ("ADR-012", "Subastas sin extensión automática (anti-sniping) en v1", "Aceptado",
     "Se necesita validar el comportamiento real antes de agregar complejidad.",
     "Se evaluó extensión automática de 5 minutos. Se descarta en v1 para medir el comportamiento real "
     "y decidir con datos del piloto.",
     "Implementación más simple y predecible. Costo: posible ventaja para pujas de último segundo, a "
     "evaluar post-piloto."),
    ("ADR-013", "PHP 8.5.12 + Laravel 13.45 con sintaxis moderna y seguridad estricta", "Aceptado",
     "Se necesita código moderno, tipado y seguro para sostener el ecosistema a largo plazo.",
     "Se evaluó mantener PHP 7.x/8.0. Se descarta por falta de readonly, enums nativos y mejoras de "
     "seguridad; la migración se hace por módulo con paridad demostrable.",
     "Código más expresivo y seguro. Costo: requiere actualizar el panel PHP legado por etapas."),
    ("ADR-014", "Un solo mapa operativo con actividades en tiempo real acotadas", "Aceptado",
     "Los mapas consumen batería, datos y costo de tiles; no todo debe ser tiempo real.",
     "Se evaluó pintar toda la traza y todas las métricas en vivo. Se descarta por costo y ruido; "
     "solo posición de riders, órdenes activas, ofertas y alertas son tiempo real.",
     "Mapa útil y sostenible. Costo: el historial se consulta bajo demanda."),
    ("ADR-015", "Asignación por IA con restricciones duras no negociables", "Aceptado",
     "La IA debe optimizar tiempo y carga, pero nunca violar reglas de seguridad operativa.",
     "Se evaluó dejar que el modelo decida libremente. Se descarta por riesgo de asignar riders lejanos "
     "o sobrecargados; las restricciones (3.5 km, 3 órdenes) son código, no sugerencia.",
     "Optimización con garantías. Costo: el modelo v1 es heurístico; el ML llega con datos del piloto."),
    ("ADR-016", "Compatibilidad aditiva con la tabla users existente", "Aceptado",
     "Ya existe una base de datos en producción con usuarios; no se puede romper.",
     "Se evaluó reemplazar la tabla users. Se descarta por pérdida de datos y fricción; se migra por "
     "adición de columnas conservando usuario_heredado_id y forzando reset si el hash es débil.",
     "Migración segura y reversible. Costo: una migración dedicada con ventana de mantenimiento."),
    ("ADR-017", "Web pública renderizada en servidor (Blade/Livewire) por SEO y rendimiento", "Aceptado",
     "El público objetivo usa gama media/baja en Nicaragua; el SEO real es crítico para captación.",
     "Se evaluó SPA con React/Vue. Se descarta por SEO dependiente de JS y peso en dispositivos modestos; "
     "Livewire cubre la interactividad sin duplicar estado en el cliente.",
     "Carga rápida e indexación real. Costo: menos interactividad rica, resuelta con Livewire/Alpine."),
    ("ADR-018", "Arquitectura de 4 capas por módulo", "Aceptado",
     "El ecosistema crece por módulos y necesita cambiar infraestructura sin tocar las reglas de negocio.",
     "Se evaluó un Laravel clásico con controladores gordos. Se descarta porque mezcla reglas, persistencia "
     "y presentación, y hace imposible probar el dominio sin base de datos.",
     "Cada módulo vive en app/Modules/<Dominio>/ con Domain, Application, Infrastructure y Presentation; "
     "la dependencia va en una sola dirección. Costo: más archivos por funcionalidad y disciplina de fronteras.",
     "2026-12-08"),
    ("ADR-019", "Extensibilidad por registro + interfaz, sin switch en el núcleo", "Aceptado",
     "Aparecerán tipos de servicio, pasarelas de pago, canales y reglas de precio nuevos después de la v1.",
     "Se evaluó resolver cada variante con un if/switch dentro del servicio. Se descarta porque obliga a "
     "editar el núcleo y a volver a probar todo con cada variante nueva.",
     "Lo nuevo se registra en config/extensions.php contra una interfaz. Costo: una indirección más al leer "
     "el código y la obligación de mantener el registro actualizado.",
     "2026-12-08"),
    ("ADR-020", "Evolución aditiva: expand/contract, eventos versionados y feature flags", "Aceptado",
     "La plataforma opera en producción y no puede romper contratos de API, esquema ni eventos.",
     "Se evaluaron despliegues con ventana de corte total. Se descarta por costo operativo y riesgo de "
     "perder pedidos en curso.",
     "Todo cambio es aditivo; romper exige /api/v2, migración expand/contract en dos despliegues y 90 días "
     "de coexistencia. Lo incompleto se despliega apagado con feature flag. Costo: más pasos por cambio.",
     "2026-12-08"),
    ("ADR-021", "Diagramas del corpus en Mermaid/ASCII, sin imágenes", "Aceptado",
     "Los diagramas deben leerse, compararse y versionarse sin herramientas externas.",
     "Se evaluaron capturas y archivos binarios de diagramación. Se descarta porque no se revisan en un "
     "diff, no se buscan y se desactualizan sin aviso.",
     "Todo diagrama es texto que el agente y el humano leen igual. Costo: menos libertad visual y "
     "necesidad de mantener la sintaxis válida.",
     "2026-12-08"),
    ("ADR-022", "Modelo de datos centralizado en schema/model.yaml", "Aceptado",
     "R03, el ER de E01 y docs/openapi.yaml describían el mismo modelo y ya divergían entre sí.",
     "Se evaluó mantener las tres fuentes y sincronizarlas a mano. Se descarta porque la deriva es "
     "inevitable y silenciosa.",
     "schema/model.yaml es la fuente única; R03, el ER y el OpenAPI se generan con tools/build_docs.py y "
     "nunca se editan a mano. Costo: cambiar el modelo exige correr el generador y revisar el diff.",
     "2026-12-08"),
    ("ADR-023", "Auditoría crítica: modelo como fuente de verdad, config para registros, verificador blindado", "Aceptado",
     "La auditoría crítica encontró promesas de tablas inexistentes y regresiones estructurales que nadie "
     "detectaba.",
     "Se evaluó confiar en revisión manual por etapa. Se descarta porque el corpus crece más rápido que la "
     "revisión y el error llega al HTML publicado.",
     "El modelo manda, los registros viven en config y tools/verify_links.py revisa estructura, contratos, "
     "datos, trazabilidad, prompts e índices en cada cambio. Costo: un verificador que hay que mantener. "
     "Toda acción de negocio conserva además rastro de quién y cuándo.",
     "2026-12-08"),
    ("ADR-024", "Convención de idioma: español de Nicaragua en código y base de datos", "Aceptado",
     "El equipo y el dominio son nicaragüenses; mezclar inglés y español en el código agrega traducción mental.",
     "Se evaluó mantener inglés en código y base de datos. Se descarta porque el dominio se nombra en español "
     "y la traducción produce nombres ambiguos.",
     "Código, tablas, columnas y clases en español de Nicaragua con camelCase. Costo: los nombres ya "
     "publicados en schema/model.yaml siguen en inglés hasta la migración aditiva de E01 (expand/contract).",
     "2026-12-08"),
    ("ADR-025", "Tenant = sucursal departamental; negocio afiliado con visibilidad nacional", "Aceptado",
     "La operación crece por sucursales en la cabecera de cada departamento y cada negocio local se "
     "afilia a la sucursal de su municipio. Aun así, un negocio debe poder vender a todo el país.",
     "Se evaluó un tenant por negocio y otro tenant nacional único. Se descarta porque impide operar "
     "sucursales con inventario y equipo propios, o impide que un negocio de Ocotal venda en Managua.",
     "El tenant representa la sucursal (cabecera departamental) y el negocio vive dentro de su sucursal "
     "con un identificador propio. El catálogo publicado es visible en todo el país; solo la operación "
     "(pedidos, riders, inventario) queda aislada por sucursal. Costo: RLS por sucursal + filtro de "
     "visibilidad nacional en el marketplace.",
     "2026-12-17"),
    ("ADR-026", "Expansión geográfica gradual desde Ocotal hacia el Pacífico y Managua", "Aceptado",
     "El objetivo del CEO es crecer por fases, no lanzar en todo el país de golpe.",
     "Se evaluó lanzar varias ciudades en paralelo. Se descarta porque multiplica la operación de riders, "
     "soporte y negocios sin haber probado el modelo en Ocotal.",
     "Ruta de expansión: Ocotal (piloto) → resto de municipios de Nueva Segovia → Somoto y Madriz → "
     "todos los municipios de Madriz → departamentos del centro y el Pacífico → Managua. Cada salto "
     "se hace cuando el piloto anterior cumpla los KPIs de E23. El modelo multi-tenant por sucursal "
     "(ADR-025) ya soporta la apertura de una sucursal nueva sin cambiar el esquema.",
     "2026-12-17"),
    ("ADR-027", "Pagos en efectivo, reparto de ganancias y liquidación con umbral de 3.000 C$",
     "Aceptado",
     "Al inicio no hay pago en línea: el cliente paga en efectivo al conductor. Thimpson cobra comisión "
     "por servicio y los socioconductores usan medios propios que se deprecian. Se necesita un método "
     "justo, ecuánime y auditable para repartir ganancias y recolectarlas sin fugas.",
     "Se evaluó pago en línea desde el día uno (descartado por fricción y costo de pasarela) y reparto "
     "manual sin sistema (descartado por fugas y falta de trazabilidad).",
     "El cliente paga en efectivo al conductor, que registra el cobro en orders.pagos (método efectivo). "
     "La comisión de Thimpson se calcula por tipo de servicio (catalog.servicios) y se congela en "
     "billing.comisiones; el neto del conductor se registra en fleet.ganancias_conductor con la "
     "depreciación del medio (depreciacion_centavos) descontada del neto del conductor, no de la "
     "comisión de Thimpson, para que Thimpson no absorba el desgaste y el socioconductor vea su costo "
     "real. La liquidación ocurre por turno o al alcanzar 3.000 C$ (o su equivalente en USD) recolectados: "
     "la app notifica al conductor y a Thimpson, y el conductor reporta en oficina donde se calcula el "
     "reparto. Se registran fleet.liquidaciones_conductor y billing.liquidaciones_negocio. Si la "
     "diferencia entre lo esperado y lo entregado supera el umbral, se alerta y se bloquean nuevos "
     "turnos hasta conciliar. Todo queda en core.registros_auditoria. La tasa de depreciación se revisa "
     "trimestralmente para que sea justa para el socioconductor sin que Thimpson salga perdiendo ni "
     "ajustado.",
     "2026-12-17"),
    ("ADR-028", "Base de datos creada desde cero; se deroga ADR-016", "Aceptado",
     "La aclaración de negocio vigente es que la base de datos del ecosistema se crea desde cero en "
     "PostgreSQL 16 + PostGIS, sin migrar una tabla users existente ni conservar usuario_heredado_id. "
     "ADR-016 asumía una base ya en producción con usuarios; esa premisa ya no aplica.",
     "Se evaluó mantener ADR-016 y migrar la tabla users por adición de columnas. Se descarta porque no "
     "existe una tabla users publicada que conservar: el esquema se construye completo desde las "
     "migraciones de E01, con core.usuarios como única tabla de identidad.",
     "Se crea la base desde cero con core.usuarios como tabla de identidad única. No se usa "
     "usuario_heredado_id ni migración aditiva de users. ADR-016 queda derogado. Costo: ninguna "
     "migración de compatibilidad; si en el futuro aparece una base legacy, se escribe un ADR nuevo.",
     "2026-12-17"),
    ("ADR-029", "Superadministrador global con RBAC y RLS, sin tenant fijo", "Aceptado",
     "El dueño del ecosistema necesita ver y operar todo (todas las sucursales, negocios y datos), "
     "mientras que el admin de un negocio solo gestiona su negocio y nunca ve datos ajenos.",
     "Se evaluó un tenant especial para el superadmin o saltarse RLS por código. Se descarta el tenant "
     "especial por complejidad y el salto por código por riesgo de fuga; se usa un rol superadmin con "
     "política RLS que permite ver todas las filas solo a ese rol, validado en cada consulta.",
     "El superadministrador tiene un rol global (sin tenant fijo) que bypassa RLS de lectura; el admin "
     "de negocio queda limitado a su tenant y a business.miembros_negocio. La sucursal de Thimpson es "
     "un tenant operativo, no un negocio afiliado; un negocio afiliado es un cliente del marketplace "
     "que publica productos y gestiona su propio horario. Costo: una política RLS adicional y pruebas "
     "de aislamiento por rol.",
      "2026-12-17"),
     ("ADR-030", "Stack ejecutado: PostgreSQL 18.3 + PostGIS 3.7.0", "Aceptado",
      "E01 se ejecutó sobre PostgreSQL 18.3 con PostGIS 3.7.0 porque esa es la instalación "
      "disponible y parcheada en el servidor local. El corpus declaraba PostgreSQL 16, lo que "
      "creaba dos fuentes de verdad incompatibles.",
      "Se evaluó rebajar el entorno a PostgreSQL 16 y reinstalar PostGIS compatible. Se descarta "
      "por riesgo sobre una base ya migrada y verificada, y porque retrasa E02 sin beneficio "
      "funcional. Se evalúa mantener el corpus en 16; se descarta por contradecir la evidencia.",
      "ADR-005 queda derogado solo en la versión de PostgreSQL; su decisión de usar PostgreSQL y "
      "PostGIS se mantiene. La versión mínima verificada es PostgreSQL 18.3 con PostGIS 3.7.0. "
      "Laravel 13.45 pasa a ser piso y la versión instalada y verificada es 13.48.0. Costo: "
      "actualizar las declaraciones de stack del corpus y de los repositorios; ningún cambio de esquema.",
      "2026-12-18"),
]

def build_R04():
    body = section("00", "Cómo usar los ADRs", f"""
<p>Un ADR (Architecture Decisión Record) documenta una decisión con su contexto, alternativas y "
"consecuencias. No es una opinión: es un registro. Cuando una decisión se cuestiona, se escribe un "
"nuevo ADR que deroga al anterior; nunca se edita en silencio.</p>
{callout("Si una decisión no tiene ADR, no se puede implementar. Si se implementó sin ADR, se escribe "
         "retroactivamente en la misma semana.", "rule", "Regla")}
""")
    for i, adr in enumerate(ADRS, 1):
        adr_id, title, status, context, alternatives, consequences = adr[:6]
        fecha = adr[6] if len(adr) > 6 else "2026-12-05"
        body += section(f"{i:02d}", f"{adr_id} · {title}", f"""
<p><strong>Estado:</strong> {status} · <strong>Fecha:</strong> {fecha}</p>
<h3>Contexto</h3><p>{context}</p>
<h3>Alternativas consideradas</h3><p>{alternatives}</p>
<h3>Consecuencias</h3><p>{consequences}</p>
""")
    toc = [("s00", "Cómo usar los ADRs")] + [(f"s{i:02d}", a[0]) for i, a in enumerate(ADRS, 1)]
    return page("R04 · Registro de decisiones arquitectónicas (ADRs)", "Decisiones estructurales del "
                "ecosistema Thimpson Express con contexto, alternativas y consecuencias.", body, toc,
                [("", "Referencia"), ("info", "ADRs")],
                crumb='<a href="index.html">Índice</a> / Referencias / R04')


# ---------------------------------------------------------------------------
# R05 - Glosario y convenciones
# ---------------------------------------------------------------------------
GLOSSARY = [
    ("Tenant", "Inquilino lógico del ecosistema; un negocio o el propio Thimpson."),
    ("SaaS", "Software como servicio con múltiples inquilinos compartiendo la misma instancia."),
    ("RLS", "Row Level Security: políticas de PostgreSQL que filtran filas por tenant."),
    ("Outbox", "Tabla de eventos pendientes de publicar, escrita en la misma transacción del negocio."),
    ("Idempotencia", "Propiedad por la que repetir una operación produce el mismo resultado."),
    ("Puja", "Oferta económica sobre un artículo en subasta."),
    ("Rider", "Conductor/repartidor (motorizado) de la flota."),
    ("Mandado", "Servicio de diligencia o compra por encargo; C$40 por parada."),
    ("Delivery", "Entrega de un paquete de un punto a otro; C$40 por parada."),
    ("Encomienda", "Envío de paquete entre ciudades o zonas; C$40 por parada."),
    ("Kardex", "Registro inmutable de movimientos de inventario."),
    ("CMS", "Sistema de gestión de contenido programable."),
    ("RAG", "Retrieval Augmented Generation: respuestas ancladas a datos reales."),
    ("Handoff", "Transferencia de una conversación del bot a un humano."),
    ("DoD", "Definition of Done: criterios para cerrar una etapa."),
    ("SLI/SLO", "Indicador y objetivo de nivel de servicio."),
    ("p95", "Percentil 95 de una distribución de latencias."),
    ("ADR", "Architecture Decisión Record."),
    ("NIO", "Córdoba nicaragüense, moneda del ecosistema."),
    ("Ocotal", "Ciudad de operación inicial: Ocotal, Nueva Segovia, Nicaragua."),
    ("Sucursal", "Tenant operativo en la cabecera departamental; así llama el documento maestro al inquilino."),
    ("Usuario", "Cuenta base del ecosistema (cliente, colaborador, conductor, negocio o staff); en el modelo es la tabla <code>core.usuarios</code>."),
    ("Colaborador", "Empleado de Servicio Express Thimpson; en el modelo es un <code>core.usuarios</code> con rol de staff."),
    ("Conductor", "Motorizado propio o socio conductor; en el modelo es un <code>core.usuarios</code> con perfil de conductor."),
    ("Socioconductor", "Conductor externo afiliado a la plataforma que no es empleado; usa la misma app con rol distinto."),
    ("Suscriptor", "Cliente o solicitante de servicios registrado con correo y contraseña; en el modelo es un <code>core.usuarios</code> cliente."),
    ("Servicio", "Cada prestación que ofrece Servicio Express Thimpson (mandado, delivery, encomienda, viaje expreso, transporte, acarreo, mudanza); en el modelo es <code>catalog.servicios</code> y cada solicitud la referencia con <code>servicio_id</code>."),
    ("Solicitud de servicio", "Pedido de mandado, delivery, encomienda, viaje expreso, transporte, acarreo o mudanza; en el modelo es <code>orders.pedidos</code>."),
    ("Horario de operación", "Horario de operación de los riders de entrega en motocicleta de Thimpson Express: lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00 (America/Managua). Thimpson Express no opera 24/7 para entregas en motocicleta. Los repartidores y conductores propios de Thimpson Express y los socioconductores se apegan al horario de la plataforma; los servicios que realicen los socioconductores fuera de ese horario no son responsabilidad de Servicio Express Thimpson. Los negocios afiliados gestionan su propio horario de atención (pueden adoptar el de la plataforma) y los riders de Thimpson Express se apegan al horario de la plataforma. Fuera del horario de los riders de entrega, no se despachan entregas en motocicleta."),
    ("Negocio afiliado", "Farmacia, almacén, pulpería, restaurante, miscelánea o cualquier rubro del comercio que publica en el marketplace."),
    ("Superadministrador", "Dueño del ecosistema con rol global sin tenant fijo; ve y opera todas las sucursales, negocios y datos (ADR-029)."),
    ("Sucursal de Thimpson", "Tenant operativo en la cabecera departamental; es una oficina de Servicio Express Thimpson, no un negocio afiliado (ADR-025, ADR-029)."),
    ("Administrador de negocio", "Usuario con rol owner/admin dentro de business.miembros_negocio; gestiona solo su negocio y nunca ve datos de otros negocios (ADR-029)."),
]

CONVENTIONS = [
    ("Código y base de datos", "Español de Nicaragua en camelCase (ADR-024); las tablas y columnas ya "
                               "publicadas en schema/model.yaml siguen en inglés hasta la migración "
                               "aditiva de E01."),
    ("Interfaz y documentación", "Español de Nicaragua."),
    ("Moneda", "NIO en centavos (bigint) en toda la cadena."),
    ("Zona horaria", "Almacenamiento en UTC, presentación en America/Managua."),
    ("Commits", "Conventional Commits: feat, fix, docs, refactor, test, chore."),
    ("Ramas", "trunk-based: ramas cortas (< 2 días) desde main."),
    ("Versionado", "Semver para releases; rutas de API versionadas (/api/v1)."),
    ("Identificadores", "UUID v7 públicos; bigint internos."),
    ("Teléfonos", "E.164 (+505...)."),
    ("Correos", "Minúsculas y validados."),
    ("Archivos", "kebab-case para archivos, PascalCase para clases."),
    ("Tests", "Un test por criterio de aceptación, nombrado con su ID."),
]

def build_R05():
    body = section("00", "Glosario del dominio", table(["Término", "Definición"], GLOSSARY))
    body += section("01", "Convenciones del proyecto", table(["Ámbito", "Convención"], CONVENTIONS))
    body += section("02", "Reglas de estilo de código", ul([
        "PSR-12 para PHP; Laravel Pint como formateador obligatorio.",
        "PHPStan nivel 8 sin errores ni warnings.",
        "ESLint con configuración estricta y Prettier para JS/TS.",
        "TypeScript en modo strict, sin <code>any</code> implícito.",
        "Máximo 15 líneas por método de controlador; la lógica va en acciones de dominio.",
        "Sin consultas en vistas ni en componentes de UI.",
    ]))
    body += section("03", "Reglas de nombres de tablas y columnas", ul([
        "Esquema por dominio: <code>core</code>, <code>business</code>, "
        "<code>catalog</code>, <code>orders</code>, <code>fleet</code>, <code>auction</code>, "
        "<code>cms</code>, <code>chat</code>, <code>billing</code>, <code>notifications</code>, "
        "<code>dispatch</code>, <code>analytics</code>, <code>support</code>.",
        "Tablas en plural y snake_case: <code>orders.paradas_pedido</code>, <code>fleet.ubicaciones_conductor</code>.",
        "Claves foráneas: <code>{tabla_singular}_id</code>.",
        "Timestamps: <code>created_at</code>, <code>updated_at</code>, <code>deleted_at</code> (si aplica).",
        "Dinero: <code>{concepto}_centavos</code> en bigint.",
        "Estados: enum nativo de PostgreSQL con valores en snake_case.",
    ]))
    body += section("04", "Estándares PHP modernos", PHP_MODERN_STANDARDS)
    body += section("05", "Política de mapas y tiempo real", MAPS_REALTIME_POLICY)
    body += section("06", "Política de asignación por IA", IA_ASSIGNMENT_POLICY)
    toc = [("s00", "Glosario"), ("s01", "Convenciones"), ("s02", "Estilo de código"), ("s03", "Nombres de datos"),
           ("s04", "PHP moderno"), ("s05", "Mapas y tiempo real"), ("s06", "Asignación IA")]
    return page("R05 · Glosario y convenciones", "Glosario del dominio logístico y convenciones de "
                "código, datos y commits del ecosistema.", body, toc,
                [("", "Referencia"), ("info", "Glosario")],
                crumb='<a href="index.html">Índice</a> / Referencias / R05')


# ---------------------------------------------------------------------------
# R02 - Contratos de API (builder)
# ---------------------------------------------------------------------------
def build_R02(stages):
    all_eps = []
    for s in stages:
        for row in s.get("endpoints", []):
            all_eps.append((s["num"], row))
    body = section("00", "Envelope de respuesta", f"""
<pre>{e('''{
  "data": { ... } | [ ... ],
  "meta": { "cursor": "...", "per_page": 20, "total": 1234 },
  "links": { "self": "...", "next": "...", "prev": "..." },
  "request_id": "req_01J8Z8Q9K2"
}''')}</pre>
<p>Toda respuesta, incluidos los errores, incluye <code>request_id</code>. Los errores usan un envelope
distinto para que el cliente pueda distinguirlos:</p>
<pre>{e('''{
  "error": {
    "code": "ORDER_STATE_INVALID",
    "message": "La orden no permite esta transición.",
    "details": { "from": "delivered", "to": "in_transit" },
    "request_id": "req_01J8Z8Q9K2"
  }
}''')}</pre>
""")
    body += section("01", "Códigos de error estables", table(
        ["Código", "HTTP", "Significado"],
        [["UNAUTHENTICATED", "401", "Sin token o token inválido"],
         ["FORBIDDEN", "403", "Sin permiso para el recurso"],
         ["NOT_FOUND", "404", "Recurso inexistente (también para recursos ajenos, por seguridad)"],
         ["VALIDATION_FAILED", "422", "Entrada inválida"],
         ["CONFLICT", "409", "Transición de estado inválida o recurso en uso"],
         ["RATE_LIMITED", "429", "Límite de uso alcanzado, incluye Retry-After"],
         ["IDEMPOTENCY_REPLAY", "200/201", "Repetición de un request ya procesado"],
         ["INTERNAL_ERROR", "500", "Fallo no recuperable del servidor"]],
    ))
    body += section("02", "Reglas de contrato", ul([
        "Versionado en la ruta: <code>/api/v1/...</code>. Un contrato no se rompe: se crea <code>/api/v2</code>.",
        "Paginación por cursor con <code>?cursor=&limit=</code>, máximo 100 elementos.",
        "Filtros y ordenamientos declarados y validados; nada libre llega a SQL.",
        "Idempotency-Key obligatoria en POST que crean dinero, órdenes o pujas.",
        "Toda respuesta incluye <code>request_id</code> y toda excepción lo conserva.",
        "Compresión gzip y ETag en lecturas públicas.",
        "Errores 429 incluyen <code>Retry-After</code>.",
        "Deprecación con cabecera <code>Sunset</code> y periodo de coexistencia.",
    ]))
    body += section("03", "Autenticación y autorización", ul([
        "Tokens con Sanctum para apps y paneles; sesión para la web pública.",
        "Scopes/abilities por tipo de actor: cliente, rider, negocio, staff, servicio.",
        "Autorización por política en cada método; prohibido <code>authorize</code> implícito.",
        "Verificación de tenant en cada consulta, incluso si el ID es válido.",
        "Un recurso ajeno devuelve 404, no 403, para evitar enumeración.",
    ]))
    body += section("04", "Catálogo de endpoints por etapa", table(
        ["Etapa", "Método", "Ruta", "Propósito", "Autorización"],
        [(f"<code>E{s['num']}</code>", r[0], f"<code>{r[1]}</code>", r[2], r[3]) for s in stages for r in s.get("endpoints", []) if r[0] != "—"],
    ))
    body += section("05", "Canales de tiempo real (Reverb)", ul([
        "<code>private-tenant.{tenant_id}</code>: eventos globales del tenant.",
        "<code>private-order.{pedido_id}</code>: estado, posición del rider y ETA para cliente y admin.",
        "<code>private-rider.{rider_id}</code>: ofertas de despacho y mensajes.",
        "<code>presence-dispatch.{tenant_id}</code>: riders en línea para el panel de despacho.",
        "Eventos: <code>order.status.changed</code>, <code>rider.location.updated</code>, <code>dispatch.offer.created</code>, <code>incident.raised</code>.",
        "Frecuencia máxima de ubicación: 1 evento cada 5 s o movimiento &gt; 20 m.",
    ]))
    body += section("06", "Rate limiting", table(
        ["Tipo de actor", "Lectura", "Escritura", "Sensible (login, OTP, pago)"],
        [["Anónimo", "60/min por IP", "10/min por IP", "5/min por IP"],
         ["Cliente", "120/min por usuario", "30/min", "10/min"],
         ["Rider", "120/min", "60/min", "10/min"],
         ["Negocio", "120/min", "60/min", "10/min"],
         ["Staff", "300/min", "120/min", "30/min"],
         ["Servicio interno", "1000/min", "500/min", "—"]],
    ))
    toc = [("s00", "Envelope"), ("s01", "Códigos de error"), ("s02", "Reglas de contrato"),
           ("s03", "Auth"), ("s04", "Catálogo de endpoints"), ("s05", "Tiempo real"), ("s06", "Rate limiting")]
    return page("R02 · Contratos de API", "Contrato único de la API REST del ecosistema: envelope, "
                "errores, paginación, idempotencia, autenticación, rate limiting y catálogo de endpoints.",
                body, toc, [("", "Referencia"), ("info", "Contratos API")],
                crumb='<a href="index.html">Índice</a> / Referencias / R02')


# ---------------------------------------------------------------------------
# R03 - Diccionario de datos (agregado)
# ---------------------------------------------------------------------------
def build_R03(stages):
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
    import schema_model

    model = schema_model.load()
    tables = list(schema_model.tables(model))

    # ---- s00 ----
    body = section("00", "Cómo usar el diccionario", f"""
<p>Este diccionario se genera desde <code>schema/model.yaml</code>, la fuente única del modelo de
datos. Cada tabla, columna, tipo, nulabilidad, default, FK y política de retención proviene de ese
archivo. Si un documento y el modelo discrepan, gana el modelo y el documento se regenera.</p>
{callout("El documento maestro usa nombres de negocio (servicios, solicitudes_servicio, suscriptores, socioconductores, "
         "colaboradores, sucursal). En el esquema físico esos conceptos viven como catalog.servicios, orders.pedidos, "
         "core.usuarios, fleet.*, core.inquilinos y business.negocios; el mapeo está en R05.", "info", "Vocabulario")}
{callout("Si una tabla aparece en código y no en este diccionario, la etapa que la creó no cerró "
         "correctamente.", "warn", "Regla")}
""")

    # ---- s01 Tablas por etapa ----
    # Agrupa las tablas del modelo por etapa para cruzar con la matriz de trazabilidad.
    by_stage = {f"{i:02d}": [] for i in range(24)}
    for t in tables:
        for st in t.get("stages", []):
            key = str(st).replace("E", "").strip()
            if key in by_stage:
                by_stage[key].append(t["name"])
    rows = []
    for s in stages:
        num = s["num"]
        toks = by_stage.get(num, [])
        cell = " ".join(f"<code>{e(t)}</code>" for t in toks) if toks else "—"
        rows.append((f"<code>E{num}</code>", cell,
                     f"{len(toks)} tabla(s) de dominio",
                     "Ver sección 04 para columnas y tipos"))
    body += section("01", "Tablas por etapa", table(
        ["Etapa", "Tabla / entidad", "Cantidad", "Detalle"], rows))

    # ---- s02 Esquemas ----
    schema_rows = []
    for name, info in model.get("schemas", {}).items():
        tabs = [t["name"] for t in tables if t["name"].split(".")[0] == name]
        schema_rows.append((f"<code>{name}</code>", info.get("dominio", ""),
                            ", ".join(t.split(".", 1)[1] for t in tabs) or "—"))
    body += section("02", "Esquemas de la base de datos", table(
        ["Esquema", "Dominio", "Contenido principal"], schema_rows))

    # ---- s03 Invariantes ----
    body += section("03", "Invariantes globales", ul([
        "Toda tabla multi-tenant tiene <code>tenant_id NOT NULL</code> y política RLS.",
        "Toda FK tiene índice.",
        "Todo dinero en <code>bigint</code> de centavos.",
        "Toda fecha de negocio en <code>timestamptz</code>, presentación en America/Managua.",
        "Borrado lógico solo donde hay valor legal o contable.",
        "Historial inmutable en pujas, movimientos de inventario y estados de orden.",
        "Los estados se definen una sola vez en <code>enums</code> de <code>schema/model.yaml</code>.",
    ]))

    # ---- s04 Columnas por tabla (completo) ----
    def col_text(col):
        parts = [f"<code>{e(col['name'])}</code>: {e(col['type'])}"]
        if col.get("key") == "pk":
            parts.append("PK")
        if col.get("fk"):
            parts.append(f"FK→{col['fk']}")
        if col.get("unique"):
            parts.append("UK")
        if col.get("null") is False:
            parts.append("NOT NULL")
        if col.get("default") not in (None, ""):
            parts.append(f"default {col['default']}")
        if col.get("note"):
            parts.append(col["note"])
        return " · ".join(parts)
    col_rows = []
    for t in tables:
        cols = ", ".join(col_text(c) for c in t["columns"])
        col_rows.append((f"<code>{e(t['name'])}</code>", cols,
                         f"retención: {t.get('retention', '—')} · tenant: {t.get('tenant', True)}"))
    body += section("04", "Columnas y tipos por tabla (modelo completo)", table(
        ["Tabla", "Columnas (nombre: tipo · restricciones)", "Notas"], col_rows))

    # ---- s05 compatibilidad ----
    from stage_common import DB_TABLE_NAMING
    body += section("05", "Base de datos creada desde cero (ADR-028)", f"""
<p>La base de datos del ecosistema se crea desde cero en PostgreSQL 18.3 + PostGIS 3.7.0. No se migra ni se "
"conserva una tabla <code>users</code> existente, ni se usa <code>usuario_heredado_id</code>. "
"La tabla de identidad es <code>core.usuarios</code>. Cualquier necesidad futura de compatibilidad "
"con una base legacy exige un ADR nuevo.</p>
{callout("ADR-028 deroga ADR-016.", "rule")}
""")
    body += section("06", "Convención de nombres de tablas y campos", DB_TABLE_NAMING)

    # ---- s07 Relaciones (FK) ----
    rel_rows = []
    for t in tables:
        for c in t["columns"]:
            if c.get("fk"):
                null = "opcional" if c.get("null") else "obligatoria"
                rel_rows.append((f"<code>{e(t['name'])}.{e(c['name'])}</code>",
                                 f"<code>{e(c['fk'])}</code>", null))
    body += section("07", "Relaciones (claves foráneas)", table(
        ["FK", "Referencia", "Nulabilidad"], rel_rows))

    toc = [("s00", "Cómo usar"), ("s01", "Tablas por etapa"), ("s02", "Esquemas"),
           ("s03", "Invariantes"), ("s04", "Columnas"), ("s05", "Compatibilidad DB existente"),
           ("s06", "Convención de nombres"), ("s07", "Relaciones")]
    return page("R03 · Diccionario de datos", "Diccionario completo del modelo de datos del ecosistema "
                "Thimpson Express, generado desde schema/model.yaml.", body, toc,
                [("", "Referencia"), ("info", "Datos")],
                crumb='<a href="index.html">Índice</a> / Referencias / R03')
