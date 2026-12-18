"""
stages_a.py - Datos de las etapas E00 a E05.
Gobierno, base de datos, API core, gateway y panel administrativo.
"""

from ds import callout, ul

S = []

# ---------------------------------------------------------------------------
E00 = {
    "num": "00",
    "title": "Gobierno, arquitectura y decisiones del ecosistema",
    "platform": "Transversal",
    "pill": "tr",
    "repo": "1 al 8 (todos)",
    "phase": "Fase 0 · Fundación",
    "sprint": "Sprint 0 (semana 1)",
    "criticality": "Bloqueante para todo el proyecto",
    "owner": "CEO + Arquitecto Principal + Tech Lead",
    "depends": ["Documento maestro THIMPSON_EXPRESS_DOCUMENTACION.docx", "Diagrama de base de datos"],
    "related": ["E01 a E23"],
    "kpi_primary": ("8", "repositorios bajo un mismo gobierno"),
    "kpi_secondary": ("12", "ADRs firmados"),
    "rule": "Esta etapa no implementa funcionalidad de negocio: fija las reglas que TODAS las "
            "plataformas deben obedecer. Si una decisión no está escrita aquí, no existe y cada "
            "equipo la improvisará de forma distinta.",
    "exec": "El ecosistema nace con ocho repositorios que deben comportarse como una sola máquina: "
            "una base de datos PostgreSQL como fuente única de verdad, una API que expone las reglas "
            "del negocio, un panel administrativo que lo controla todo, una web pública con "
            "marketplace, subastas y CMS, tres aplicaciones móviles y un panel de negocios. El riesgo "
            "número uno no es técnico sino organizativo: ocho bases de código evolucionando sin "
            "contratos comunes producen ocho verdades distintas. Esta etapa congela lenguaje, "
            "límites, stack, entornos, ramas y criterios de aceptación antes de escribir la primera "
            "migración. El resultado es un marco de gobierno que cualquier desarrollador nuevo puede "
            "leer en 40 minutos y aplicar sin preguntar.",
    "objective": "Congelar las decisiones estructurales del ecosistema (naturaleza SaaS multi-tenant, "
                 "límites entre plataformas, stack, entornos, ramas, estándares y documentación viva) "
                 "para que las 23 etapas siguientes se construyan sin retrabajo por ambigüedad.",
    "krs": [
        "Mapa de las 8 plataformas con usuario principal, repositorio, responsabilidad y contrato de "
        "entrada/salida, aprobado por el CEO y el Tech Lead.",
        "12 ADRs firmados que cubren: monolito modular, multi-tenancy, API única, tiempo real, colas, "
        "autenticación, IA conversacional, WhatsApp, pagos, subastas, CMS y observabilidad.",
        "Convención de nombres, commits, ramas y versionado publicada y aplicada en los 8 repos.",
        "Matriz de entornos (local, staging, producción) con variables obligatorias y política de secretos.",
        "Glosario de 60 términos del dominio logístico y comercial en español de Nicaragua.",
        "Plantilla de documentación viva y bitácora instalada en cada repositorio.",
    ],
    "in_scope": [
        "Arquitectura objetivo y clasificación del ecosistema como <strong>SaaS multi-tenant con módulo "
        "de marketplace y subastas</strong> (no es IaaS ni BaaS puro).",
        "Mapa de plataformas y matriz de comunicación permitida entre ellas.",
        "ADRs iniciales con contexto, decisión, alternativas descartadas y consecuencias.",
        "Estándares de código: PSR-12, Laravel Pint, PHPStan nivel 8, ESLint + Prettier, Conventional Commits.",
        "Estrategia Git: trunk-based con ramas cortas, protección de <code>main</code>, releases por tag semver.",
        "Matriz de entornos, política de secretos y rotación de credenciales.",
        "Glosario, convenciones de idioma (es-NI), moneda (NIO) y zona horaria (America/Managua).",
        "Horario de operación de los riders de entrega en motocicleta de Thimpson Express: lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00 (America/Managua); Thimpson Express no opera 24/7 para entregas en motocicleta. Los repartidores y conductores propios de Thimpson Express y los socioconductores se apegan al horario de la plataforma; los servicios que realicen los socioconductores fuera de ese horario no son responsabilidad de Servicio Express Thimpson. Los negocios afiliados gestionan su propio horario de atención (pueden adoptar el de la plataforma) y los riders de Thimpson Express se apegan al horario de la plataforma. Fuera del horario de los riders de entrega, no se despachan entregas en motocicleta; el canal informa el horario de los riders y la solicitud se retoma el siguiente día operativo.",
        "Ruta de expansión geográfica acordada: Ocotal (piloto) → Nueva Segovia → Somoto y Madriz → Madriz → centro y Pacífico → Managua (ADR-026).",
        "Definición de Terminado global y plantilla de bitácora.",
        "Arranque único para agentes en <code>README.md</code> (guía consolidada): orden de lectura, "
        "protocolo de cambio y tabla de propagación hacia este corpus.",
    ],
    "out_scope": [
        "Cualquier tabla, migración, endpoint o pantalla.",
        "Configuración real de servidores y dominios (se ejecuta en E21).",
        "Decisiones de precios, planes comerciales y contratos legales (se formalizan en E19 y E22).",
    ],
    "interfaces": [
        ["E01 a E23", "Heredan", "Estándares, ADRs, glosario y DoD de este documento"],
        ["E21", "Ejecuta", "La matriz de entornos definida aquí"],
        ["E22", "Audita", "El cumplimiento de las decisiones de seguridad aquí fijadas"],
    ],
    "diagram": """GOBIERNO (E00)
  |
  +-- ADRs + estándares + glosario + DoD global
  |
  +--> DATOS (E01) --> API (E02, E03) --> PANELES (E04-E07)
  |                                        |
  +--> WEB PÚBLICA (E08-E11) --------------+
  |                                        |
  +--> MÓVIL (E12-E14) --------------------+
  |                                        |
  +--> IA Y DESPACHO (E15-E18) ------------+
  |                                        |
  +--> DINERO (E19) --> CALIDAD (E20) --> INFRA (E21)
                                           |
                                      SEGURIDAD (E22)
                                           |
                                      LANZAMIENTO (E23)""",
    "arch": [
        ["Cliente web", "Servir contenido indexable y transacciones del marketplace", "Laravel + Blade/Livewire", "Render en servidor por SEO; islas de interactividad con Alpine"],
        ["Aplicaciones móviles", "Paridad funcional con la web en iOS y Android", "React Native + Expo", "Comparten API; nunca acceden a la base de datos"],
        ["Paneles", "Operación interna y autogestión de negocios", "Laravel + AdminLTE 3.2", "Autorización por rol y por tenant"],
        ["API", "Única puerta de entrada a los datos", "Laravel 13.45, REST /api/v1", "Contratos versionados, idempotencia, rate limiting"],
        ["Base de datos", "Fuente única de verdad", "PostgreSQL 18.3 + PostGIS 3.7.0", "RLS por tenant, particiones por fecha, outbox transaccional"],
        ["Asíncrono", "Trabajo pesado fuera del request", "Redis + Horizon + Scheduler", "Colas por dominio con prioridad y reintentos"],
        ["Tiempo real", "Estado vivo de órdenes y flota", "Laravel Reverb", "Canales privados por tenant y por orden"],
    ],
    "decisions": [
        "<strong>Monolito modular, no microservicios.</strong> Ocho despliegues ya son suficientes; "
        "la modularidad se garantiza con límites de dominio y contratos, no con red.",
        "<strong>Una sola API.</strong> Un gateway para todas las plataformas evita ocho esquemas de "
        "autenticación y ocho formas de paginar.",
        "<strong>Multi-tenancy de esquema compartido con <code>tenant_id</code> y RLS.</strong> "
        "Más simple de operar y de respaldar que un esquema por inquilino en esta escala.",
        "<strong>Nombres de dominio en español de Nicaragua.</strong> Código, base de datos, tablas, "
        "columnas, variables, funciones, métodos y clases en español; todo lo que ve el usuario, en español de Nicaragua.",
        "<strong>El dinero se guarda en enteros (centavos de córdoba).</strong> Nunca en punto flotante.",
    ],
    "tables": [["—", "Esta etapa no crea tablas. Define los dominios que E01 modelará.", "Los dominios se listan en el mapa de datos de E01"]],
    "data_invariants": [
        "Todo dato de negocio pertenece a un <code>tenant_id</code>; ninguna consulta cruza tenants sin rol de super administrador.",
        "Los identificadores públicos son UUID v7; los internos pueden ser bigint.",
        "Las fechas se almacenan en UTC y se presentan en America/Managua.",
    ],
    "endpoints": [["—", "—", "No aplica: la API se especifica en E02 y E03.", "—"]],
    "api_rules": ["Los contratos se definen en E02 y se catalogan en <code>R02_Contratos_API.html</code>."],
    "rules": [
        ["G-01", "Ninguna plataforma accede a la base de datos de otra; todo pasa por la API.", "Revisión de código + análisis de cadenas de conexión"],
        ["G-02", "Un cambio de contrato requiere nueva versión de ruta y periodo de coexistencia.", "Prueba de contrato en CI"],
        ["G-03", "Ningún secreto vive en el repositorio.", "Escaneo de secretos en pre-commit y CI"],
        ["G-04", "Toda decisión arquitectónica se registra como ADR antes de implementarse.", "Revisión de PR contra <code>R04</code>"],
        ["G-05", "Toda etapa cerrada actualiza su bitácora y la matriz de trazabilidad.", "Checklist de release"],
    ],
    "edge": [
        "Dos equipos necesitan el mismo dato con nombres distintos: se resuelve en el glosario, no con un alias.",
        "Un requerimiento nuevo contradice un ADR: se escribe un ADR que deroga al anterior, nunca se ignora en silencio.",
        "Un repositorio queda sin responsable: la etapa se bloquea hasta asignar dueño.",
    ],
    "tasks": [
        ("Inventariar los 8 repositorios: estado real, stack, deuda y responsable.", "Inventario con semáforo por repo", "0.5 d", "—"),
        ("Clasificar el ecosistema y escribir el ADR de monolito modular.", "ADR-001 firmado", "0.5 d", "T-00.01"),
        ("Definir el mapa de plataformas y la matriz de comunicación.", "Diagrama + tabla de contratos", "1 d", "T-00.02"),
        ("Escribir los 12 ADRs fundacionales.", "12 ADRs en <code>R04</code>", "2 d", "T-00.03"),
        ("Publicar estándares de código y configuración de linters.", "Configuración en los 8 repos", "1 d", "T-00.02"),
        ("Definir estrategia Git, protección de ramas y plantilla de PR.", "Documento + ramas protegidas", "0.5 d", "T-00.05"),
        ("Definir matriz de entornos y política de secretos.", "Tabla de variables por entorno", "1 d", "T-00.02"),
        ("Construir el glosario de 60 términos.", "Glosario en <code>R05</code>", "1 d", "T-00.03"),
        ("Instalar plantilla de bitácora y DoD global.", "Plantillas en los 8 repos", "0.5 d", "T-00.05"),
        ("Revisión de gobierno con el CEO y cierre de la etapa.", "Acta de aprobación", "0.5 d", "T-00.08"),
    ],
    "prompts": [{
        "id": "P-00-B",
        "name": "Construir el marco de gobierno del ecosistema",
        "when": "primera sesión del proyecto",
        "role": "Arquitecto de Software Principal con experiencia en plataformas multi-tenant de logística y marketplace.",
        "context": [
            "Proyecto: Servicio Express Thimpson, Ocotal, Nicaragua. Delivery, mandados, encomiendas, viajes expresos, transporte, acarreo y mudanzas; más marketplace y subastas.",
            "8 repositorios: DB, API, Panel Administrativo, App Web, App Cliente, App Conductor, App Negocios, Panel de Negocios.",
            "Stack decidido: Laravel 13.45 / PHP 8.5.12 (parcheado contra php2shell), PostgreSQL 18.3 + PostGIS 3.7.0, Redis + Horizon, Reverb, React Native + Expo, AdminLTE 3.2, WhatsApp Cloud API.",
            "No inventes requisitos: si falta información, anótala en preguntas abiertas y continúa con el supuesto más conservador.",
        ],
        "goal": "Producir el paquete de gobierno técnico que regirá las 23 etapas siguientes, sin escribir código de negocio.",
        "files": ["docs/00-gobierno/ (nuevo)", "AGENTS.md (nuevo)", ".editorconfig", "phpstan.neon", ".github/pull_request_template.md"],
        "avoid": ["Crear migraciones, controladores, modelos o vistas", "Definir precios o reglas comerciales nuevas",
                  "Copiar plantillas genéricas de internet sin adaptarlas al dominio"],
        "rules": [
            "Cada decisión con dos alternativas viables se documenta como ADR: contexto, decisión, alternativas, consecuencias.",
            "Los nombres de dominio van en español y en singular en código; la documentación de negocio también en español de Nicaragua.",
            "Toda regla debe ser verificable por una persona o por una prueba automatizada.",
        ],
        "steps": [
            "Crea la estructura docs/00-gobierno con: arquitectura.md, mapa-plataformas.md, entornos.md, git.md, glosario.md, adr/.",
            "Escribe el ADR-001 (monolito modular) y el ADR-002 (multi-tenancy con tenant_id + RLS).",
            "Redacta el mapa de las 8 plataformas con usuario, repositorio, responsabilidad y contrato de entrada/salida.",
            "Define la matriz de entornos y la lista de variables de entorno obligatorias por servicio.",
            "Configura .editorconfig, PHPStan nivel 8 y Laravel Pint; documenta cómo se ejecutan.",
            "Crea la plantilla de PR y la de bitácora de etapa.",
            "Cierra con una lista de preguntas abiertas al CEO (máximo 10, ordenadas por impacto).",
        ],
        "verify": ["Todos los archivos creados existen y son legibles", "phpstan analyse --level=8 sin errores en el esqueleto",
                   "La matriz de entornos cubre 100% de las variables usadas en .env.example"],
        "accept": ["Un desarrollador nuevo entiende límites y stack leyendo solo docs/00-gobierno en menos de 40 minutos.",
                   "No existe ambigüedad sobre qué plataforma posee cada dato.",
                   "Los 12 ADRs están numerados y fechados."],
        "output": "Árbol de archivos creado, decisiones tomadas, preguntas abiertas.",
        "budget": "Máximo 8 archivos nuevos. Sin código ejecutable salvo configuración de linters.",
    }],
    "tests": {
        "unit": ["No aplica en esta etapa: no hay lógica ejecutable."],
        "integration": ["Verificación de que los 8 repositorios existen, clonan y compilan su esqueleto."],
        "stress": ["No aplica."],
        "acceptance": [
            ("Existe el mapa de las 8 plataformas con responsable y contrato.", "Archivo <code>mapa-plataformas.md</code> versionado"),
            ("Existen 12 ADRs con contexto, decisión y consecuencias.", "Directorio <code>adr/</code> completo"),
            ("Los linters corren en los 8 repos sin errores.", "Salida de Pint y PHPStan"),
            ("Toda variable de entorno está documentada.", "Diff de <code>.env.example</code> contra la matriz"),
            ("El glosario tiene al menos 60 términos.", "Conteo en <code>R05</code>"),
            ("La plantilla de bitácora está instalada.", "Commit en cada repositorio"),
        ],
    },
    "security": [
        "Política de secretos escrita y aplicada desde el primer commit.",
        "Acceso a los repositorios por equipo, no por persona; revisión obligatoria de PR.",
        "Clasificación de datos: público, interno, confidencial, sensible (documento, dirección, teléfono).",
        "Registro de responsables de tratamiento de datos desde el día uno (base para E22).",
    ],
    "observ": [
        ["Cobertura de ADRs", "100% de decisiones estructurales documentadas", "Revisión en cada release"],
        ["Deriva de estándares", "0 PR fusionados sin linter", "Reglas de rama protegida"],
        ["Tiempo de onboarding", "≤ 40 minutos para entender el marco", "Prueba real con un desarrollador nuevo"],
    ],
    "business_metrics": ["Repositorios con CI verde", "Etapas con bitácora al día"],
    "risks": [
        ["Ocho equipos interpretan distinto el mismo dominio", "Alta", "Retrabajo masivo y datos incompatibles", "Glosario + ADRs + revisión de contratos en PR"],
        ["Se elige microservicios por moda", "Media", "Complejidad operativa prematura sin equipo para sostenerla", "ADR-001 con criterio explícito de extracción futura"],
        ["Documentación que nadie actualiza", "Alta", "Pérdida de memoria del proyecto en 3 meses", "Bitácora obligatoria en el mismo commit; auditoría en E20"],
    ],
    "dod": [
        "Mapa de plataformas aprobado por el CEO.",
        "12 ADRs firmados y enlazados desde el índice.",
        "Estándares y linters activos en los 8 repositorios.",
        "Matriz de entornos y política de secretos publicadas.",
        "Glosario y plantillas instalados.",
        "Matriz de trazabilidad inicializada en <code>R01</code>.",
    ],
    "artifacts": ["docs/00-gobierno/ completo", "AGENTS.md", "README.md", "ADRs en adr/", "Glosario", "Plantilla de bitácora", "Matriz de entornos"],
    "nav": [["E01 · Modelo de datos", "E01_Base_Datos_PostgreSQL.html"], ["R04 · ADRs", "R04_ADR_Decisiones.html"], ["R05 · Glosario", "R05_Glosario_Convenciones.html"]],
}
S.append(E00)

# ---------------------------------------------------------------------------
E01 = {
    "num": "01",
    "title": "Base de datos PostgreSQL, multi-tenancy y modelo relacional",
    "platform": "Plataforma 1 · Base de Datos",
    "pill": "P1",
    "repo": "1-ThimpsonExpressDB",
    "phase": "Fase 1 · Núcleo de datos",
    "sprint": "Sprints 1–2 (semanas 2–5)",
    "criticality": "Crítica · un error aquí cuesta meses",
    "owner": "DBA + Backend Senior",
    "depends": ["E00"],
    "related": ["E02", "E09", "E10", "E17", "E19"],
    "kpi_primary": ("≥ 45", "tablas en 95+ migraciones"),
    "kpi_secondary": ("< 80 ms", "p95 de consultas de catálogo"),
    "rule": "La base de datos es la fuente única de verdad y el último guardián de la integridad. "
            "Aquí se define el esquema completo del ecosistema, pero NO se implementa lógica de "
            "negocio: las reglas viven en la API y se protegen con constraints, transacciones e índices.",
    "exec": "El esquema es el activo más caro de cambiar del proyecto. Un <code>tenant_id</code> "
            "olvidado o un índice ausente se descubren con el sistema en producción y con clientes "
            "reales. Esta etapa construye el modelo por dominios (identidad, geografía, negocios, "
            "catálogo, órdenes, flota, subastas, contenido, conversaciones, facturación, auditoría), "
            "aplica RLS, particiona las tablas que crecen sin límite y deja un diccionario de datos "
            "que cualquiera puede leer sin abrir PostgreSQL. Se incluye el diseño de concurrencia para "
            "pujas y asignación, que es donde el sistema puede perder dinero si se hace mal.",
    "objective": "Construir el esquema PostgreSQL normalizado, multi-tenant, particionado e indexado "
                 "que soporte las 8 plataformas con integridad total, consultas rápidas y capacidad de "
                 "crecer diez veces sin rediseño.",
    "krs": [
        "Esquema completo en migraciones Laravel reproducibles desde cero en menos de 3 minutos.",
        "RLS activo en el 100% de tablas con <code>tenant_id</code>, con pruebas que demuestran aislamiento.",
        "Particiones mensuales en <code>pedidos</code>, <code>historial_estado_pedido</code>, "
        "<code>ubicaciones_conductor</code>, <code>registros_auditoria</code> y <code>eventos_salida</code>.",
        "Índices que cubren el 100% de las consultas de los listados operativos con p95 &lt; 80 ms sobre 1 M de filas.",
        "Diccionario de datos con tipo, nulabilidad, default, índices y política de retención por columna.",
        "Pruebas de concurrencia que demuestran cero pujas perdidas y cero doble asignación.",
    ],
    "in_scope": [
        "Esquema <code>core</code>: inquilinos, usuarios, roles, permisos, registros_auditoria, eventos_salida, claves_idempotencia, registros_acceso.",
        "Esquema <code>business</code>: negocios, miembros_negocio, documentos_negocio, horarios_negocio, sucursales.",
        "Modelo de sucursal (ADR-025): cada inquilino es una sucursal en la cabecera departamental; los negocios se afilian a la sucursal de su municipio y su catálogo es visible en todo el país.",
        "Horario de operación en <code>core.inquilinos.configuracion</code>: el de los riders de entrega en motocicleta (lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00, America/Managua), con seeds deterministas; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
        "Mapeo del vocabulario del documento maestro al esquema físico: usuarios → <code>core.usuarios</code>; colaboradores y conductores → <code>core.usuarios</code> con rol; suscriptores/clientes → <code>core.usuarios</code>; servicios → <code>catalog.servicios</code>; solicitudes_servicio → <code>orders.pedidos</code>; socioconductores → conductores con tipo socio; negocios → <code>business.negocios</code>; productos → <code>catalog.productos</code>; subastas → <code>auction.subastas</code>.",
        "Rubros de negocios afiliados (farmacias, almacenes, pulperías, restaurantes, misceláneas y comercio en general) con atributos y límites por negocio sin duplicar tablas.",
        "Esquema <code>catalog</code>: categorias, servicios, productos, variantes_producto, niveles_stock, movimientos_inventario, promociones, canjes_promocion.",
        "Esquema <code>orders</code>: pedidos, paradas_pedido, items_pedido, historial_estado_pedido, pruebas_pedido, asignaciones_pedido, pagos, direcciones, carritos, items_carrito, pedidos_entrega, resenas.",
        "Esquema <code>fleet</code>: turnos_conductor, ubicaciones_conductor, ganancias_conductor, penalizaciones_conductor.",
        "Esquema <code>auction</code>: subastas, lotes_subasta, pujas_subasta, cierres_subasta, republicaciones_subasta.",
        "Esquema <code>cms</code>: paginas_cms, bloques_cms, versiones_bloque_cms, programaciones_cms, plantillas_formulario, campos_formulario, envios_formulario, valores_envio_formulario.",
        "Esquema <code>chat</code>: sesiones_chat, mensajes_chat, intenciones_chat, transferencias_chat, metricas_conversacion, plantillas_wa, consentimientos_wa, mensajes_salientes.",
        "Esquema <code>billing</code>: planes, caracteristicas_plan, suscripciones, facturas, lineas_factura, pagos, metodos_pago, tasas_impuesto, comisiones.",
        "Índices, constraints, triggers de auditoría, particiones, RLS y seeds deterministas.",
    ],
    "out_scope": [
        "Endpoints, controladores y reglas de aplicación (E02).",
        "Pantallas de cualquier tipo.",
        "Reportes analíticos materializados (E05 y E19 los consumen, no los crean aquí).",
    ],
    "interfaces": [
        ["E02", "Provee", "Esquema, constraints y repositorios base"],
        ["E10", "Provee", "Tablas de subastas con bloqueo optimista y pujas inmutables"],
        ["E17", "Provee", "Índice geoespacial GiST en <code>ubicaciones_conductor</code> y <code>pedidos</code>"],
        ["E19", "Provee", "Tablas de planes, suscripciones y facturas"],
    ],
    "diagram": """core (inquilinos, usuarios, roles)
  |
  +--> negocio ---> catalogo ---> pedidos ---> flota
  |                    |            |           |
  |                    |            +--> pagos / facturas
  |                    +--> lotes_subasta --> pujas_subasta
  |                                          |
  +--> cms (paginas, bloques, programaciones)         +--> cierres_subasta
  |
  +--> chat (sesiones, mensajes) --> eventos_webhook_wa
  |
  +--> billing (planes, suscripciones, facturas)
  |
  +--> auditoría: registros_auditoria + eventos_salida (particionados)""",
    "er_diagram": """ER (simplificado, normalizado 3NF)

core.inquilinos (1) ──< core.usuarios (N) ──< orders.pedidos (N) ──< orders.paradas_pedido (N)
   │                      │                     │
   │                      │                     ├──< orders.items_pedido (N) ──> catalog.productos (1)
   │                      │                     ├──< orders.historial_estado_pedido (N)
   │                      │                     ├──< orders.pruebas_pedido (N)
   │                      │                     └──< pagos (N)
   │                      │
   │                      └──< business.miembros_negocio (N) ──> business.negocios (1)
   │                                              │
   │                                              └──< catalog.productos (N) ──< catalog.variantes_producto (N)
   │                                                              │
   │                                                              └──< catalog.movimientos_inventario (N)
   │
   └──< fleet.rider_profiles (N) ──< fleet.turnos_conductor (N)
                          │
                          ├──< fleet.ubicaciones_conductor (N)
                          ├──< fleet.ganancias_conductor (N) ──> orders.pedidos (1)
                          ├──< fleet.liquidaciones_conductor (N) ──> core.usuarios (1)
                          └──< orders.asignaciones_pedido (N) ──> orders.pedidos (1)

auction.subastas (1) ──< auction.lotes_subasta (N) ──< auction.pujas_subasta (N) ──> core.usuarios (1)
   │
   └──< auction.cierres_subasta (1) ──< auction.republicaciones_subasta (N)

cms.paginas_cms (1) ──< cms.bloques_cms (N) ──< cms.programaciones_cms (N)

billing.planes (1) ──< billing.suscripciones (N) ──> core.inquilinos (1)
   │
   └──< billing.facturas (N) ──< billing.lineas_factura (N) ──> catalog.productos (1)
   └──< billing.liquidaciones_negocio (N) ──> business.negocios (1)

chat.sesiones_chat (1) ──< chat.mensajes_chat (N) ──> core.usuarios (1)""",
    "arch": [
        ["PostgreSQL 18.3", "Motor relacional único", "—", "Extensiones: postgis, pg_trgm, pgcrypto, unaccent"],
        ["PgBouncer", "Pool de conexiones en modo transaction", "—", "Evita agotar conexiones con 8 servicios"],
        ["Migraciones Laravel", "Versionado del esquema", "Artisan", "Una migración por cambio lógico; nunca editar una migración ya aplicada en staging"],
        ["RLS", "Aislamiento por tenant a nivel de motor", "Políticas SQL", "Segunda línea de defensa tras la política de aplicación"],
        ["Particiones", "Control del crecimiento", "PARTITION BY RANGE", "Mantenimiento mensual automatizado"],
        ["Outbox", "Publicación confiable de eventos", "Tabla + worker", "Evita eventos perdidos entre transacción y cola"],
    ],
    "decisions": [
        "<strong>UUID v7 como clave pública.</strong> Ordenable por tiempo, sin filtrar volumen de negocio.",
        "<strong>Dinero en <code>bigint</code> de centavos.</strong> Cero errores de redondeo.",
        "<strong>Estados como enums nativos de PostgreSQL.</strong> Validación en el motor, no solo en PHP.",
        "<strong>Borrado lógico solo donde hay valor legal o contable.</strong> El resto se borra de verdad para no arrastrar basura.",
        "<strong>Historial inmutable</strong> en <code>orders.historial_estado_pedido</code> y <code>auction.pujas_subasta</code>: solo INSERT, nunca UPDATE.",
        "<strong>RLS por tenant con lectura pública del catálogo:</strong> <code>catalog.productos</code> y <code>business.negocios</code> exponen solo campos públicos a lectura anónima; la operación (pedidos, riders, inventario) queda aislada por sucursal (ADR-025).",
        "<strong>Superadministrador:</strong> rol global sin tenant fijo que bypassa RLS de lectura y puede operar todo, con auditoría; el admin de negocio queda limitado a su tenant y a <code>business.miembros_negocio</code> (ADR-029).",
    ],
    "tables": [
        ["<code>core.inquilinos</code>", "Inquilino raíz del ecosistema", "PK uuid; <code>slug</code> único; estado; plan vigente"],
        ["<code>core.usuarios</code>", "Identidad única para clientes, riders, negocios y staff", "Columnas: id, uuid, tenant_id, correo, telefono, hash_contrasena, estado, idioma_local, zona_horaria, ultimo_acceso_at, created_at, updated_at, deleted_at. Índice único en <code>lower(email)</code>; teléfono E.164"],
        ["<code>core.roles</code> / <code>core.permisos</code>", "Autorización RBAC", "Spatie Permission; roles por tenant con scope"],
        ["<code>core.registros_auditoria</code>", "Trazabilidad de acciones", "Particionada por mes; índice (tenant_id, created_at)"],
        ["<code>core.eventos_salida</code>", "Eventos pendientes de publicar", "Particionada; índice parcial <code>WHERE published_at IS NULL</code>"],
        ["<code>business.negocios</code>", "Negocio afiliado", "Estado de aprobación; <code>plan_id</code>; unicidad de RUC"],
        ["<code>catalog.categorias</code>", "Árbol de categorías", "parent_id self-FK; slug único por tenant"],
        ["<code>catalog.servicios</code>", "Catálogo de servicios de Servicio Express Thimpson (mandado, delivery, encomienda, viaje expreso, transporte, acarreo, mudanza)", "Catálogo global; <code>tipo_servicio</code> enum; precios en centavos (<code>precio_base_centavos</code>, <code>precio_parada_centavos</code>); <code>activo</code> controla disponibilidad"],
        ["<code>catalog.productos</code>", "Producto del marketplace", "FK negocio; <code>stock</code> con CHECK &gt;= 0; <code>vector_busqueda</code>"],
        ["<code>catalog.movimientos_inventario</code>", "Kardex de inventario", "Solo INSERT; tipo entrada/salida/ajuste"],
        ["<code>orders.pedidos</code>", "Solicitud de servicio o pedido", "Columnas: id, uuid, tenant_id, cliente_id, tipo_servicio, servicio_id, estado, direccion_origen_id, direccion_destino_id, tipo_vehiculo, pasajeros, notas, precio_centavos, propina_centavos, moneda, programado_at, aceptado_at, recogido_at, entregado_at, cancelado_at, motivo_cancelacion, calificacion, created_at, updated_at. Particionada por created_at; estado enum; totales en centavos"],
        ["<code>orders.paradas_pedido</code>", "Paradas origen/destino", "Orden secuencial único por orden; <code>geom geography(Point,4326)</code>"],
        ["<code>orders.historial_estado_pedido</code>", "Historial inmutable de estados", "Solo INSERT; from/to/actor"],
        ["<code>fleet.ubicaciones_conductor</code>", "Última posición y traza del rider", "Columnas: id, conductor_id, pedido_id, latitud, longitud, geom geography(Point,4326), precision_m, velocidad_mps, rumbo_deg, bateria_pct, registrado_at. Particionada por día; índice GiST; retención 90 días"],
        ["<code>auction.pujas_subasta</code>", "Pujas inmutables", "Columnas: id, uuid, subasta_id, postor_id, monto_centavos, moneda, realizado_at, retirado_at, motivo_retiro. Índice (subasta_id, monto_centavos DESC); CHECK monto &gt; base; inmutable (solo INSERT)"],
        ["<code>cms.programaciones_cms</code>", "Programación de contenido por fechas", "EXCLUDE para evitar solapamientos por bloque"],
        ["<code>billing.facturas</code>", "Documento fiscal", "Serie + correlativo único por tenant; estado; totales en centavos"],
    ],
    "data_invariants": [
        "Toda tabla multi-tenant tiene <code>tenant_id NOT NULL</code> y política RLS <code>USING (tenant_id = current_setting('app.tenant_id')::uuid)</code>.",
        "El tenant es la sucursal departamental (ADR-025); el negocio afiliado pertenece a una sucursal y su visibilidad de catálogo es nacional (lectura pública sin cruzar datos operativos).",
        "La base de datos se llama <code>thimpsonexpress</code> y el script.sql y el modelo ER se versionan en el repo de base de datos con acceso restringido.",
        "Los totales de una orden son la suma de sus líneas y paradas; se recalculan en la API y se validan con trigger.",
        "Una puja nunca se actualiza ni se borra: se inserta y, si aplica, se marca como retirada en tabla aparte.",
        "El stock nunca baja de cero: CHECK a nivel de columna y transacción con bloqueo de fila.",
        "Las fechas de negocio usan <code>timestamptz</code>; las fechas de calendario, <code>date</code>.",
    ],
    "endpoints": [
        ["—", "—", "Esta etapa no expone endpoints. Entrega repositorios y modelos a E02.", "—"],
        ["SQL", "Vistas de reporte", "<code>analytics.v_order_daily</code>, <code>analytics.v_rider_earnings</code>", "Solo lectura para paneles"],
    ],
    "rules": [
        ["DB-01", "Ninguna tabla de negocio se crea sin <code>tenant_id</code>.", "Prueba que lista tablas sin la columna y debe devolver cero"],
        ["DB-02", "Toda FK tiene índice.", "Consulta a <code>pg_indexes</code> en CI"],
        ["DB-03", "Toda columna usada en <code>WHERE</code> de un listado tiene índice que la cubra.", "EXPLAIN de las 20 consultas más frecuentes"],
        ["DB-04", "Las migraciones son idempotentes en entorno limpio y reversibles cuando es seguro.", "<code>migrate:fresh --seed</code> en CI"],
        ["DB-05", "Ningún borrado físico en <code>facturas</code>, <code>pagos</code> ni <code>registros_auditoria</code>.", "Trigger que bloquea DELETE"],
        ["DB-06", "Los enums no se alteran destructivamente: se agrega valor, nunca se elimina uno en uso.", "Revisión de migración"],
    ],
    "edge": [
        "Dos pujas con el mismo monto en el mismo milisegundo: gana la de <code>id</code> menor (UUIDv7), definido por contrato.",
        "Un rider se mueve entre zonas de servicio: la asignación usa distancia real, no zona.",
        "Un negocio se desafilia con órdenes abiertas: las órdenes se completan, el catálogo se despublica.",
        "Cambio de plan a mitad de mes: la suscripción anterior se cierra con fecha, no se sobrescribe.",
        "Zona horaria en el cambio de día: los cortes de caja se calculan en America/Managua, no en UTC.",
    ],
    "tasks": [
        ("Crear la estructura de esquemas y extensiones (postgis, pg_trgm, pgcrypto).", "Migración base aplicada", "0.5 d", "—"),
        ("Modelar identidad: tenants, users, roles, permissions, sessions.", "5 migraciones + factories", "1.5 d", "T-01.01"),
        ("Modelar geografía y direcciones con PostGIS.", "Migraciones geo + seeds de Ocotal", "1 d", "T-01.01"),
        ("Modelar negocios, miembros y documentos.", "Migraciones business", "1 d", "T-01.02"),
        ("Modelar catálogo, variantes e inventario con kardex.", "Migraciones catalog", "1.5 d", "T-01.04"),
        ("Modelar órdenes, paradas, ítems, historial y pruebas de entrega.", "Migraciones orders + particiones", "2 d", "T-01.04"),
        ("Modelar flota: perfiles, turnos, ubicaciones particionadas, ganancias.", "Migraciones fleet + índice GiST", "1.5 d", "T-01.03"),
        ("Modelar subastas, pujas y republicaciones.", "Migraciones auction", "1.5 d", "T-01.06"),
        ("Modelar CMS, programación y formularios dinámicos.", "Migraciones cms", "1.5 d", "T-01.02"),
        ("Modelar conversaciones, mensajes e intenciones de chatbot.", "Migraciones chat", "1 d", "T-01.02"),
        ("Modelar planes, suscripciones, facturas y pagos.", "Migraciones billing", "1.5 d", "T-01.04"),
        ("Aplicar RLS, triggers de auditoría y políticas de retención.", "Migraciones de seguridad", "2 d", "T-01.05"),
        ("Construir seeds deterministas y dataset de 1 M de órdenes para pruebas.", "Seeder + script de carga", "1.5 d", "T-01.06"),
        ("Escribir pruebas de aislamiento, concurrencia y EXPLAIN de consultas críticas.", "Suite de base de datos", "2 d", "T-01.12"),
        ("Publicar diccionario de datos y ERD.", "R03 + diagrama", "1.5 d", "T-01.12"),
    ],
    "prompts": [{
        "id": "P-01-B",
        "name": "Modelo relacional completo y migraciones",
        "when": "etapa 01, sesión de diseño de datos",
        "role": "Arquitecto de Datos Senior especializado en PostgreSQL para plataformas logísticas multi-tenant.",
        "context": [
            "Dominios: identidad, geografía, negocios, catálogo, órdenes, flota, subastas, CMS, chat, facturación, auditoría.",
            "Reglas del negocio: mandado/delivery/encomienda C$40 por parada; viaje expreso, transporte, acarreo y mudanza con precio manual; subastas de 20 días con republicación escalonada (2da -20%, 3ra -20%, 4ta -50%, sin 5ta); rider a máximo 3.5 km con máximo 3 órdenes asignadas.",
            "RLS por tenant con lectura pública del catálogo (catalog.productos, business.negocios) y bypass de lectura para el superadministrador (ADR-029).",
            "Stack: PostgreSQL 18.3 + PostGIS 3.7.0, Laravel 13.45 migrate, PgBouncer.",
        ],
        "goal": "Entregar el esquema completo por dominios con constraints, índices, particiones, RLS y seeds, sin lógica de aplicación.",
        "files": ["database/migrations/", "database/seeders/", "database/factories/", "docs/01-datos/"],
        "avoid": ["Escribir controladores o endpoints", "Usar floats para dinero", "Crear tablas sin tenant_id",
                  "Editar migraciones ya publicadas"],
        "rules": [
            "Una migración por cambio lógico, nombre descriptivo y <code>down()</code> implementado.",
            "Toda FK indexada; todo listado operativo con índice compuesto (tenant_id, estado, fecha).",
            "Particionar por rango mensual lo que crezca sin techo: órdenes, historial, ubicaciones, auditoría, outbox.",
            "Enums nativos para estados; CHECK para invariantes numéricos.",
            "RLS en todas las tablas con tenant_id, con prueba de aislamiento entre dos tenants.",
        ],
        "steps": [
            "Crea la migración base con extensiones y esquemas.",
            "Implementa identidad y autorización (users, roles, permissions, sessions, password_reset_tokens).",
            "Implementa geografía (departamentos, municipios, zonas, direcciones, geo_points) y carga Ocotal.",
            "Implementa negocios, catálogo, inventario y kardex.",
            "Implementa órdenes, paradas, ítems, historial, pruebas y asignaciones; agrega particiones.",
            "Implementa flota, subastas, CMS, chat y facturación.",
            "Agrega triggers de auditoría, políticas RLS, retención y seeds deterministas.",
            "Ejecuta migrate:fresh --seed y entrega el conteo de tablas, índices y políticas creadas.",
        ],
        "verify": ["php artisan migrate:fresh --seed termina sin errores",
                   "SELECT count(*) FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema')",
                   "Prueba de aislamiento RLS entre tenant A y B",
                   "EXPLAIN ANALYZE de las 10 consultas de listado principales"],
        "accept": ["Cero tablas sin tenant_id cuando corresponda.", "Cero FK sin índice.",
                   "migrate:fresh completa en menos de 3 minutos.", "RLS probado con dos tenants."],
        "output": "Lista de migraciones, conteo de objetos y resultados de verificación.",
        "budget": "Sin controladores ni vistas. Máximo 95 migraciones.",
    }],
    "tests": {
        "unit": ["Modelos con casts correctos (fechas, dinero, enums).", "Scopes de tenant aplicados por defecto.",
                 "Mutadores de teléfono a E.164 y de correo a minúsculas."],
        "integration": ["Aislamiento RLS: usuario de tenant A no ve datos de B ni con consulta directa.",
                        "migrate:fresh --seed reproducible y sin warnings.", "Trigger de auditoría registra actor y cambios.",
                        "Kardex mantiene stock consistente tras 1 000 movimientos aleatorios."],
        "stress": ["1 M de órdenes y 5 M de eventos: listados operativos con p95 &lt; 80 ms.",
                   "200 pujas simultáneas sobre una subasta: cero pujas perdidas, orden consistente.",
                   "10 000 inserciones/segundo en <code>ubicaciones_conductor</code> durante 5 minutos sin degradar."],
        "acceptance": [
            ("Esquema completo y reproducible.", "Salida de <code>migrate:fresh --seed</code>"),
            ("Aislamiento entre tenants demostrado.", "Prueba de integración RLS"),
            ("Consultas críticas bajo el umbral.", "10 archivos EXPLAIN ANALYZE"),
            ("Concurrencia de pujas sin pérdida.", "Reporte de prueba de carga"),
            ("Diccionario de datos publicado.", "<code>R03</code> generado desde el esquema"),
            ("Particiones creadas y mantenimiento documentado.", "Listado de particiones + job de mantenimiento"),
        ],
    },
    "security": [
        "Cifrado en reposo del volumen y en tránsito con TLS obligatorio.",
        "Roles de base de datos separados: aplicación, solo lectura para reportes, migraciones, respaldo.",
        "RLS como segunda línea; la API sigue filtrando por tenant en cada consulta.",
        "Datos sensibles (documento de identidad, licencia) cifrados a nivel de columna con pgcrypto.",
        "Respaldo diario completo + WAL archivado; restauración probada mensualmente.",
    ],
    "observ": [
        ["Latencia de consultas críticas", "p95 &lt; 80 ms", "pg_stat_statements + panel"],
        ["Uso de conexiones", "&lt; 70% del pool", "PgBouncer stats"],
        ["Crecimiento de tabla", "&lt; 20% mensual no planificado", "Reporte de tamaño por tabla"],
        ["Deadlocks", "0 por día", "Log de PostgreSQL + alerta"],
        ["Lag de réplica", "&lt; 2 s", "pg_stat_replication"],
    ],
    "business_metrics": ["Órdenes almacenadas por día", "Pujas registradas", "Movimientos de inventario"],
    "risks": [
        ["Falta de tenant_id en una tabla", "Alta", "Fuga de datos entre clientes", "Prueba automatizada que falla si aparece una tabla sin la columna"],
        ["Índices insuficientes", "Alta", "Listados lentos con crecimiento y caída en hora pico", "EXPLAIN obligatorio antes de cerrar cada consulta"],
        ["Particiones sin mantenimiento", "Media", "Inserciones fallan al no existir la partición del mes", "Job mensual con alerta a 7 días"],
        ["Migración destructiva", "Alta", "Pérdida de datos irreversible", "Revisión obligatoria de <code>down()</code> y respaldo previo"],
    ],
    "dod": [
        "95+ migraciones aplican desde cero sin error.",
        "RLS probado con dos tenants y documentado.",
        "Particiones y job de mantenimiento operativos.",
        "Diccionario de datos y ERD publicados.",
        "Seeds deterministas y dataset de estrés disponibles.",
        "Respaldo y restauración probados al menos una vez.",
    ],
    "artifacts": ["Migraciones", "Seeders y factories", "ERD", "R03 Diccionario de datos", "Reportes EXPLAIN", "Script de carga de 1 M de órdenes"],
    "nav": [["E02 · API core", "E02_API_REST_Core.html"], ["R03 · Diccionario de datos", "R03_Diccionario_Datos.html"], ["E17 · Motor de asignación", "E17_Motor_Asignacion_Logistica.html"]],
}
S.append(E01)
