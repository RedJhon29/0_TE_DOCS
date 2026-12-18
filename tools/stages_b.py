"""
stages_b.py - Datos de las etapas E02 a E05.
API core, gateway de seguridad, panel administrativo (núcleo y módulos).
"""

S = []

# ---------------------------------------------------------------------------
E02 = {
    "num": "02",
    "title": "API REST core: dominio, capas y contratos",
    "platform": "Plataforma 2 · API",
    "pill": "P2",
    "repo": "2-ThimpsonExpressAPI",
    "phase": "Fase 1 · Núcleo de datos",
    "sprint": "Sprints 3–5 (semanas 5–10)",
    "criticality": "Crítica · es el único camino a los datos",
    "owner": "Backend Senior + Arquitecto",
    "depends": ["E01"],
    "related": ["E03", "E04", "E08", "E12", "E17"],
    "kpi_primary": ("p95 < 250 ms",             "respuesta de endpoints de lectura"),
    "kpi_secondary": ("≥ 99.9%", "disponibilidad mensual objetivo"),
    "build_path": "C:\\SERVIDOR\\Apache24\\htdocs\\2-ThimpsonExpressAPI\\",
    "rule": "La API es la única puerta a la base de datos. Ninguna plataforma —ni la web, ni los "
            "paneles, ni las apps— consulta PostgreSQL directamente. Toda regla de negocio que deba "
            "cumplirse siempre se implementa aquí, no en el cliente.",
    "exec": "Con el esquema listo, la API se convierte en el contrato central del ecosistema. Ocho "
            "clientes distintos van a consumir los mismos datos con expectativas distintas: la web "
            "necesita HTML y metadatos, las apps necesitan JSON compacto con paginación por cursor y "
            "los paneles necesitan tablas filtrables con totales. Si cada cliente improvisa, aparecen "
            "ocho APIs de facto. Esta etapa define una arquitectura por capas (ruta → middleware → "
            "FormRequest → controlador delgado → acción de dominio → repositorio), un envelope de "
            "respuesta uniforme, códigos de error estables, idempotencia y versionado. También "
            "establece el catálogo de endpoints que los demás equipos consumirán como contrato. La API se "
            "construye en <code>C:\\SERVIDOR\\Apache24\\htdocs\\2-ThimpsonExpressAPI\\</code> con PHP "
            "moderno y seguro, con todos sus parches de seguridad (php2shell incluido).",
    "objective": "Construir la API REST v1 completa del ecosistema con arquitectura por capas, "
                 "contratos estables, validación estricta, idempotencia y rendimiento medido, de modo "
                 "que todos los clientes consuman una sola verdad.",
    "krs": [
        "Envelope único de respuesta: <code>data</code>, <code>meta</code>, <code>links</code>, "
        "<code>request_id</code>, con errores <code>{error:{code,message,details}}</code>.",
        "Catálogo de 120+ endpoints documentado con OpenAPI 3.1 y ejemplos reales.",
        "Cobertura de pruebas de contrato que detecta cualquier cambio incompatible antes del merge.",
        "p95 &lt; 250 ms en lecturas y &lt; 600 ms en escrituras sobre el dataset de 1 M de órdenes.",
        "Cero consultas N+1 detectadas por Laravel Debugbar/Telescope en el flujo de listados.",
        "Idempotencia obligatoria en creación de órdenes, pagos y pujas.",
    ],
    "in_scope": [
        "Estructura modular obligatoria: <code>app/Modules/&lt;Dominio&gt;/{Domain,Application,Infrastructure,Presentation}</code> (ADR-018).",
        "Módulos canónicos: Identity, Business, Catalog, Orders, Dispatch, Fleet, Auction, CMS, Chat, Billing, Notifications, Ops.",
        "Capa HTTP: controladores delgados, FormRequest por endpoint, Resources para transformar salida.",
        "Capa Domain: acciones y servicios con transacciones, sin dependencia de Laravel, HTTP ni UI.",
        "Capa Infrastructure: repositorios con Eloquent y consultas optimizadas.",
        "Autenticación por tokens (Sanctum) para apps y paneles; sesión para la web pública.",
        "Autorización por políticas y scopes, con verificación de tenant en cada consulta.",
        "Paginación por cursor, filtros, ordenamientos y búsqueda con <code>pg_trgm</code>.",
        "Versionado <code>/api/v1</code>, deprecación con cabecera <code>Sunset</code>.",
        "Webhooks salientes firmados (HMAC) y reintentos con backoff exponencial.",
        "OpenAPI, colección de pruebas y generación de SDK interno.",
    ],
    "out_scope": [
        "Rate limiting avanzado y WAF (E03).",
        "Reglas de IA conversacional y WhatsApp (E15, E16).",
        "Motor de asignación geoespacial completo (E17) — aquí solo su contrato.",
    ],
    "interfaces": [
        ["E01", "Consume", "Esquema, repositorios base y transacciones"],
        ["E03", "Expone", "Superficie que el gateway protege"],
        ["E04–E14", "Provee", "Todos los endpoints de negocio"],
        ["E19", "Provee", "Contratos de suscripción y pago"],
    ],
    "diagram": """Cliente (web / app / panel)
   |
   v
[Gateway E03] -- auth, rate limit, WAF, firma
   |
   v
Ruta /api/v1/... --> Middleware (inquilino, auth, idempotencia)
   |
   v
FormRequest (validación) --> Controlador delgado
   |
   v
Acción de dominio (transacción + reglas) --> Repositorio --> PostgreSQL
   |                                   |
   +--> Evento de dominio --> salida --> cola (Horizon) --> notificación / webhook
   |
   v
Resource (JSON) + request_id""",
    "arch": [
        ["Router", "Declarar rutas por módulo y versión", "Laravel Route", "Un archivo por dominio; sin closures"],
        ["Middleware", "Resolver tenant, autenticar, idempotencia, throttle", "Laravel", "Orden explícito y probado"],
        ["FormRequest", "Validar y normalizar entrada", "Laravel Validation", "Ninguna validación vive en el controlador"],
        ["Controller", "Traducir HTTP a llamada de dominio", "—", "Máximo 15 líneas por método"],
        ["Action / Service", "Ejecutar regla de negocio en transacción", "PHP puro", "Sin Request ni Response dentro"],
        ["Repository", "Encapsular consultas complejas", "Eloquent / Query Builder", "Sin lógica de negocio"],
        ["Resource", "Formatear salida estable", "API Resource", "Nunca devolver el modelo crudo"],
        ["Outbox worker", "Publicar eventos tras commit", "Horizon", "Reintentos y dead letter"],
    ],
    "decisions": [
        "<strong>Acciones de dominio, no servicios gigantes.</strong> Una acción = un caso de uso.",
        "<strong>Sin lógica de negocio en modelos Eloquent.</strong> Los modelos describen datos y relaciones.",
        "<strong>Envelope uniforme, sin excepciones.</strong> Un solo formato para todos los clientes.",
        "<strong>Cursor pagination por defecto.</strong> La paginación por offset se reserva para paneles con totales.",
        "<strong>Errores de negocio con código estable</strong> (no mensajes): el cliente traduce, el servidor no adivina.",
    ],
    "tables": [
        ["<code>core.claves_idempotencia</code>", "Registro de claves idempotentes", "Única por (tenant, key); expiración 24 h"],
        ["<code>core.tokens_acceso_personal</code>", "Tokens de apps y paneles", "Hashes, expiración, abilities"],
        ["<code>core.eventos_salida</code>", "Eventos de dominio", "Publicación al menos una vez; consumidores idempotentes"],
        ["<code>core.endpoints_webhook</code>", "Suscriptores externos", "Secreto HMAC, estado, reintentos"],
        ["<code>core.entregas_webhook</code>", "Intentos de entrega", "Código, latencia, respuesta truncada"],
        ["<code>core.trabajos_fallidos</code>", "Trabajos fallidos", "Revisión diaria obligatoria"],
    ],
    "data_invariants": [
        "Toda escritura que toque más de una tabla ocurre dentro de <code>DB::transaction()</code>.",
        "Un evento solo se publica después del commit; jamás dentro de la transacción.",
        "Ningún endpoint devuelve datos de otro tenant, incluso si el ID es válido.",
        "Toda respuesta incluye <code>request_id</code> y toda excepción lo conserva.",
    ],
    "endpoints": [
        ["POST", "/api/v1/auth/login", "Autenticación de apps y paneles", "Pública + throttle 5/min por IP"],
        ["POST", "/api/v1/auth/refresh", "Renovar token", "Token válido"],
        ["POST", "/api/v1/auth/logout", "Revocar token actual", "Token válido"],
        ["GET", "/api/v1/me", "Perfil y permisos del actor", "Autenticado"],
        ["GET", "/api/v1/services", "Catálogo de servicios con precios base", "Autenticado o público según canal"],
        ["POST", "/api/v1/orders", "Crear orden de servicio", "Cliente + Idempotency-Key"],
        ["GET", "/api/v1/orders", "Listar órdenes del actor", "Autenticado (filtrado por rol)"],
        ["GET", "/api/v1/orders/{id}", "Detalle con paradas e historial", "Dueño, rider asignado o staff"],
        ["PATCH", "/api/v1/orders/{id}/status", "Transición de estado", "Rider asignado o staff"],
        ["POST", "/api/v1/orders/{id}/proofs", "Evidencia de entrega", "Rider asignado"],
        ["GET", "/api/v1/businesses/{id}/catalog", "Catálogo público de negocio", "Público"],
        ["POST", "/api/v1/businesses/{id}/products", "Crear producto", "Dueño del negocio + plan que lo permita"],
        ["GET", "/api/v1/auctions", "Subastas activas", "Público"],
        ["POST", "/api/v1/auctions/{id}/bids", "Registrar puja", "Usuario verificado + Idempotency-Key"],
        ["GET", "/api/v1/cms/blocks", "Bloques vigentes por fecha", "Público"],
        ["POST", "/api/v1/forms/{slug}/submissions", "Enviar formulario dinámico", "Público + throttle"],
        ["GET", "/api/v1/admin/metrics/overview", "KPIs del panel", "Staff con permiso analytics.view"],
        ["POST", "/api/v1/webhooks/{provider}", "Recepción de webhooks externos", "Firma HMAC verificada"],
    ],
    "api_rules": [
        "Versionado en ruta; cambios incompatibles crean <code>/api/v2</code>.",
        "<code>Idempotency-Key</code> en POST de dinero, órdenes y pujas; repetir devuelve la misma respuesta.",
        "Paginación por cursor con <code>?cursor=&limit=</code>, máximo 100 elementos.",
        "Filtros declarados y validados; ningún parámetro libre llega a SQL.",
        "Compresión gzip y ETag en lecturas públicas.",
        "Errores 429 incluyen <code>Retry-After</code>.",
    ],
    "rules": [
        ["API-01", "El controlador no contiene reglas de negocio ni consultas.", "Revisión de código + límite de líneas"],
        ["API-02", "Toda entrada se valida con FormRequest y reglas explícitas.", "Prueba por endpoint con payload inválido"],
        ["API-03", "Toda respuesta de error usa el catálogo de códigos.", "Prueba de contrato del envelope"],
        ["API-04", "Ningún endpoint de listado ejecuta más de 5 consultas.", "Telescope en CI"],
        ["API-05", "Toda escritura es transaccional y deja evento en outbox.", "Prueba de rollback y de evento"],
        ["API-06", "Un cliente nunca puede inferir la existencia de datos de otro tenant (404, no 403).", "Prueba de enumeración de IDs"],
    ],
    "edge": [
        "Doble tap en 'confirmar pedido' desde la app: la idempotency key evita dos órdenes.",
        "Token expirado a mitad de una subasta: la puja se rechaza con 401 y el cliente renueva sin perder el monto.",
        "Rider sin señal envía el cambio de estado dos veces: la segunda transición inválida devuelve 409, no duplica historial.",
        "Webhook de pago repetido: el handler detecta el mismo <code>event_id</code> y responde 200 sin duplicar.",
        "Cliente pide 1000 registros: el límite lo fuerza a 100 y el <code>meta</code> indica cómo paginar.",
    ],
    "tasks": [
        ("Crear el esqueleto modular y la convención de carpetas por dominio.", "Estructura + ADR de capas", "0.5 d", "—"),
        ("Implementar el envelope de respuesta, manejador global de excepciones y códigos de error.", "Middleware + catálogo de errores", "1 d", "T-02.01"),
        ("Implementar autenticación con Sanctum, scopes y revocación.", "Endpoints auth + pruebas", "1.5 d", "T-02.02"),
        ("Implementar resolución de tenant y política de aislamiento.", "Middleware tenant + pruebas", "1 d", "T-02.03"),
        ("Construir el módulo de servicios y precios base (C$40 por parada, precios manuales).", "CRUD + cálculo de total", "1.5 d", "T-02.04"),
        ("Construir el módulo de órdenes con paradas, estados e historial.", "Endpoints + máquina de estados", "2.5 d", "T-02.05"),
        ("Construir catálogo de negocios y productos.", "Endpoints catálogo", "2 d", "T-02.06"),
        ("Construir el módulo de subastas con pujas idempotentes.", "Endpoints + pruebas de concurrencia", "2 d", "T-02.06"),
        ("Construir CMS y formularios dinámicos (solo lectura/escritura de contrato).", "Endpoints CMS/forms", "1.5 d", "T-02.02"),
        ("Implementar idempotencia y webhooks salientes firmados.", "Middleware + tabla de entregas", "1.5 d", "T-02.07"),
        ("Implementar outbox worker y eventos de dominio.", "Worker + pruebas de reintento", "1.5 d", "T-02.10"),
        ("Generar OpenAPI 3.1 y publicar el catálogo R02.", "openapi.json válido", "1 d", "T-02.08"),
        ("Optimizar listados: eliminar N+1, agregar índices y caché de lectura.", "Reporte de consultas", "1.5 d", "T-02.09"),
        ("Pruebas de contrato, carga y seguridad de endpoints.", "Suite + reporte de carga", "2 d", "T-02.12"),
    ],
    "prompts": [{
        "id": "P-02-B",
        "name": "Implementar la API core por capas",
        "when": "etapa 02, después de E01 cerrada",
        "role": "Backend Senior Laravel con experiencia en APIs consumidas por múltiples clientes.",
        "context": [
            "Esquema ya existe en PostgreSQL 18.3 desde E01; no lo modifiques salvo migración aditiva justificada.",
            "Clientes: web pública (sesión), apps móviles (token), paneles (token), chatbot (token de servicio).",
            "Precios: mandado, delivery y encomienda C$40 por parada, más costo del contenido enviado; viaje expreso, transporte, acarreo y mudanza con precio definido por el CEO.",
        ],
        "goal": "Implementar 6 módulos verticales (auth, servicios, órdenes, catálogo, subastas, CMS) con arquitectura por capas y contrato uniforme.",
        "files": ["routes/api.php y routes/api/*.php", "app/Modules/*", "tests/Feature/*"],
        "avoid": ["Lógica de negocio en controladores o modelos", "Devolver modelos Eloquent crudos",
                  "Consultas dentro de bucles", "Validación manual en el controlador"],
        "rules": [
            "Controlador máximo 15 líneas por método; toda regla va en una acción de dominio.",
            "Toda escritura en transacción y con evento en outbox.",
            "Toda respuesta con <code>request_id</code>; todo error con código estable.",
            "Paginación por cursor; máximo 100 por página.",
        ],
        "steps": [
            "Crea la estructura modular por dominio (Domain/Application/Infrastructure/Presentation) y el middleware de tenant y de request_id.",
            "Implementa el envelope, el manejador de excepciones y el catálogo de códigos de error.",
            "Implementa auth (login, refresh, logout, me) con Sanctum y scopes.",
            "Implementa servicios y precios con cálculo de total por parada.",
            "Implementa órdenes con máquina de estados y validación de transiciones.",
            "Implementa catálogo y subastas; en pujas usa transacción con bloqueo de fila.",
            "Implementa CMS y formularios; añade idempotencia a los POST críticos.",
            "Genera OpenAPI y entrega el resumen de endpoints con sus pruebas.",
        ],
        "verify": ["php artisan test --testsuite=Feature", "phpstan analyse --level=8",
                   "php artisan route:list --path=api/v1", "Prueba de dos órdenes simultáneas con la misma Idempotency-Key"],
        "accept": ["Cada endpoint del alcance responde según el envelope.", "Cero N+1 en listados.",
                   "Transiciones de estado inválidas devuelven 409.", "OpenAPI generado sin errores."],
        "output": "Lista de endpoints implementados, pruebas y resultados.",
        "budget": "Sin tocar migraciones existentes. Máximo 40 archivos nuevos.",
    }],
    "tests": {
        "unit": ["Cálculo de totales por parada y por servicio con precio manual.",
                 "Máquina de estados: toda transición permitida y prohibida.",
                 "Normalización de teléfonos y correos.", "Serialización estable de recursos."],
        "integration": ["Aislamiento de tenant en cada endpoint de lectura y escritura.",
                        "Idempotencia: el mismo POST dos veces produce un solo registro.",
                        "Rollback: si falla la segunda escritura, no queda rastro en la primera.",
                        "Webhook firmado: firma inválida devuelve 401 sin procesar."],
        "stress": ["500 usuarios concurrentes durante 5 min: p95 &lt; 250 ms, error &lt; 0.5%.",
                   "100 pujas simultáneas: precios y ganador correctos.",
                   "Ráfaga de 1 000 creaciones de orden con idempotencia: cero duplicados."],
        "acceptance": [
            ("Envelope uniforme en todos los endpoints.", "Prueba de contrato automatizada"),
            ("Idempotencia verificada en órdenes, pagos y pujas.", "Prueba de doble envío"),
            ("p95 dentro del umbral.", "Reporte de carga con fecha"),
            ("OpenAPI 3.1 válido.", "Validación en CI"),
            ("Cero N+1 en listados.", "Salida de Telescope"),
            ("Catálogo R02 actualizado con 100% de endpoints.", "Diff del catálogo"),
        ],
    },
    "security": [
        "Sanctum con expiración corta y refresh; tokens revocables por dispositivo.",
        "Autorización por política en cada método; prohibido <code>authorize</code> implícito.",
        "Validación estricta de tipos y tamaños; límite de payload por endpoint.",
        "Protección contra enumeración de IDs: 404 uniforme para recursos ajenos.",
        "Webhooks entrantes verificados por firma y ventana de tiempo.",
        "Sin datos sensibles en logs ni en respuestas de error.",
    ],
    "observ": [
        ["Latencia p95 por endpoint", "&lt; 250 ms lectura, &lt; 600 ms escritura", "Middleware de timing + Prometheus"],
        ["Tasa de error 5xx", "&lt; 0.1%", "Logs + Sentry"],
        ["Ratio de 429", "&lt; 1% del tráfico legítimo", "Métricas de throttle"],
        ["Profundidad de cola", "&lt; 500 por 5 min", "Horizon"],
        ["Consultas por request", "&lt; 8 en listados", "Telescope"],
    ],
    "business_metrics": ["Órdenes creadas por canal", "Conversión de carrito a orden", "Tiempo de creación de orden"],
    "risks": [
        ["Contratos inconsistentes entre clientes", "Alta", "Ocho implementaciones divergentes y soporte imposible", "OpenAPI como contrato único + pruebas de contrato"],
        ["N+1 en listados", "Alta", "Caída de rendimiento al crecer el volumen", "Límite de consultas por endpoint en CI"],
        ["Reglas de negocio duplicadas en el cliente", "Media", "Datos inconsistentes y disputas con clientes", "Regla solo en dominio; el cliente solo presenta"],
        ["Idempotencia mal implementada", "Alta", "Cobros y órdenes duplicadas", "Prueba obligatoria de doble envío"],
    ],
    "dod": [
        "Módulos del alcance implementados y probados.",
        "OpenAPI 3.1 publicado y validado en CI.",
        "Pruebas de carga con resultados medidos.",
        "Cero N+1 en listados operativos.",
        "Catálogo R02 actualizado y enlazado.",
        "Revisión de seguridad de endpoints completada.",
    ],
    "artifacts": ["Código de la API", "openapi.json", "Suite de pruebas", "Reporte de carga", "Catálogo R02"],
    "nav": [["E03 · Gateway", "E03_API_Gateway_Seguridad.html"], ["R02 · Contratos de API", "R02_Contratos_API.html"], ["E17 · Asignación", "E17_Motor_Asignacion_Logistica.html"]],
}
S.append(E02)

# ---------------------------------------------------------------------------
E03 = {
    "num": "03",
    "title": "API Gateway, autenticación y seguridad perimetral",
    "platform": "Plataforma 2 · API",
    "pill": "P2",
    "repo": "2-ThimpsonExpressAPI",
    "phase": "Fase 1 · Núcleo de datos",
    "sprint": "Sprints 5–6 (semanas 9–12)",
    "criticality": "Crítica · primer y último control de acceso",
    "owner": "Seguridad + Backend Senior",
    "depends": ["E02"],
    "related": ["E04", "E12", "E22"],
    "kpi_primary": ("0", "accesos cruzados entre tenants"),
    "kpi_secondary": ("< 5 ms", "overhead del gateway por request"),
    "rule": "El gateway es la aduana del ecosistema: identifica, limita, registra y bloquea. No "
            "contiene reglas de negocio y no puede ser evitado por ningún cliente: si una ruta no "
            "pasa por él, no existe.",
    "exec": "Un ecosistema con clientes públicos, apps móviles, paneles internos, chatbots y webhooks "
            "externos necesita una frontera explícita. El gateway resuelve cuatro problemas que, si se "
            "dejan a cada endpoint, se implementan mal y de forma distinta: identificación del actor y "
            "del tenant, límites de uso justos, protección contra abuso automatizado y trazabilidad "
            "completa de cada petición. Esta etapa define el flujo de autenticación de punta a punta "
            "(incluida la recuperación de contraseña y la verificación de teléfono), los límites por "
            "tipo de actor, la rotación de secretos y el procedimiento de respuesta a incidentes de "
            "credenciales comprometidas.",
    "objective": "Implementar la capa de seguridad perimetral de la API: identificación de actor y "
                 "tenant, rate limiting diferenciado, protección contra abuso, auditoría de acceso y "
                 "respuesta a incidentes de credenciales.",
    "krs": [
        "100% de rutas detrás del gateway, verificado por prueba que falla si aparece una ruta sin middleware.",
        "Rate limiting por actor y por ruta con límites documentados y respuesta 429 con <code>Retry-After</code>.",
        "Registro de acceso con <code>request_id</code>, actor, tenant, ruta, latencia y resultado.",
        "Bloqueo progresivo tras intentos fallidos de login y verificación de teléfono obligatoria para riders.",
        "Rotación de secretos documentada y ejecutada sin downtime.",
        "Procedimiento de revocación masiva probado en menos de 5 minutos.",
    ],
    "in_scope": [
        "Middleware de identificación de tenant por cabecera firmada o dominio.",
        "Rate limiting por IP, por usuario, por token de servicio y por ruta sensible.",
        "Protección de fuerza bruta en login, OTP y recuperación de contraseña.",
        "Verificación de teléfono por OTP para riders y negocios.",
        "Gestión de sesiones y dispositivos activos; revocación selectiva y global.",
        "Cabeceras de seguridad, CORS por origen permitido y política de contenido.",
        "Registro de auditoría de accesos denegados.",
        "Rotación de claves de aplicación y de secretos de webhooks.",
    ],
    "out_scope": [
        "Reglas de negocio de cada dominio (E02 y etapas de plataforma).",
        "Política legal de privacidad y consentimiento (E22).",
        "Infraestructura de red, TLS y WAF físico (E21).",
    ],
    "interfaces": [
        ["E02", "Protege", "Toda la superficie de endpoints"],
        ["E04/E06", "Provee", "Sesiones de panel y permisos efectivos"],
        ["E12–E14", "Provee", "Tokens de dispositivo y refresh"],
        ["E21", "Requiere", "TLS, WAF y terminación en el balanceador"],
    ],
    "diagram": """Request
  |
  v
[TLS / WAF] -> [Rate limit IP] -> [Resolver de inquilino] -> [Auth: token o sesión]
  |                                                        |
  |                                                   [Scopes / abilities]
  v                                                        v
[Auditoría de acceso] <-- [Autorización por política] --> [Dominio E02]
  |
  +--> 401 / 403 / 429 con request_id y motivo""",
    "arch": [
        ["Tenant resolver", "Determinar inquilino por dominio o cabecera firmada", "Middleware", "Nunca por parámetro libre del cliente"],
        ["Auth guard", "Sesión web o token de API", "Sanctum", "Guardas separadas por tipo de actor"],
        ["Throttle", "Límites por actor y ruta", "RateLimiter Redis", "Ventanas deslizantes, no fijas"],
        ["OTP service", "Verificación de teléfono", "SMS/WhatsApp", "Códigos de 6 dígitos, 5 min, 5 intentos"],
        ["Access log", "Trazabilidad de cada request", "Canal dedicado", "Retención 30 días, sin datos personales"],
        ["Secret manager", "Entrega de secretos en runtime", "Variables de entorno", "Rotación documentada"],
    ],
    "decisions": [
        "<strong>Un gateway lógico dentro de la misma aplicación Laravel.</strong> Sin salto de red adicional ni nuevo punto de fallo.",
        "<strong>Rate limit en Redis con ventana deslizante.</strong> Evita ráfagas en el borde de la ventana fija.",
        "<strong>OTP por WhatsApp para riders.</strong> Ya existe el canal y el costo es menor que SMS.",
        "<strong>Tokens de corta vida + refresh rotativo.</strong> Un token filtrado sirve por minutos, no por meses.",
    ],
    "tables": [
        ["<code>core.intentos_inicio_sesion</code>", "Intentos fallidos por identificador e IP", "Índice (identifier, created_at); purga a 30 días"],
        ["<code>core.codigos_otp</code>", "Códigos de verificación", "Hash del código; expiración; contador de intentos"],
        ["<code>core.dispositivos</code>", "Dispositivos con sesión activa", "Token hash, plataforma, última actividad"],
        ["<code>core.registros_acceso</code>", "Registro de acceso", "Particionada por día; sin PII"],
        ["<code>core.identidades_bloqueadas</code>", "Bloqueos temporales", "Motivo, expiración, actor que bloqueó"],
    ],
    "data_invariants": [
        "Un código OTP nunca se almacena en claro y se invalida al usarse.",
        "Un token revocado no vuelve a ser válido, aunque no haya expirado.",
        "El tenant resuelto se registra en el contexto de la petición y no puede cambiar a mitad del request.",
    ],
    "endpoints": [
        ["POST", "/api/v1/auth/register", "Registro de cliente", "Pública, throttle 3/h por IP"],
        ["POST", "/api/v1/auth/otp/request", "Solicitar código", "Pública, throttle 3/10 min"],
        ["POST", "/api/v1/auth/otp/verify", "Verificar código", "Pública, 5 intentos"],
        ["POST", "/api/v1/auth/password/forgot", "Recuperación", "Pública, throttle 3/h"],
        ["POST", "/api/v1/auth/password/reset", "Nueva contraseña", "Token de un solo uso"],
        ["GET", "/api/v1/auth/sessions", "Sesiones activas", "Autenticado"],
        ["DELETE", "/api/v1/auth/sessions/{id}", "Cerrar sesión remota", "Dueño del token"],
        ["POST", "/api/v1/admin/security/revoke-all", "Revocación masiva", "Super admin + confirmación"],
        ["GET", "/api/v1/admin/security/access-logs", "Consulta de accesos", "Permiso security.audit"],
    ],
    "rules": [
        ["SEC-01", "Ninguna ruta puede registrarse sin middleware de autenticación o marca explícita de pública.", "Prueba que enumera rutas"],
        ["SEC-02", "Login bloquea el identificador tras 5 fallos en 15 minutos.", "Prueba de fuerza bruta"],
        ["SEC-03", "OTP expira en 5 minutos y admite 5 intentos.", "Prueba de expiración e intentos"],
        ["SEC-04", "Todo 403 y 429 se registra en access_logs con request_id.", "Consulta de auditoría"],
        ["SEC-05", "Los límites se aplican por actor autenticado, no solo por IP.", "Prueba con dos tokens tras NAT"],
        ["SEC-06", "Ningún secreto se devuelve en respuestas ni se escribe en logs.", "Prueba de serialización"],
    ],
    "edge": [
        "Varios usuarios detrás de la misma IP (cibercafé de Ocotal): el límite por IP no debe bloquear a todos.",
        "Reloj del servidor desfasado: la expiración de tokens usa tiempo del servidor, nunca del cliente.",
        "Cambio de número de teléfono: requiere OTP en el nuevo número y notificación al anterior.",
        "Token robado: se revoca por dispositivo sin afectar las demás sesiones del usuario.",
        "Ataque de credential stuffing desde 500 IPs: bloqueo por identificador además de por IP.",
    ],
    "tasks": [
        ("Implementar resolución de tenant por dominio y cabecera firmada.", "Middleware + pruebas", "1 d", "—"),
        ("Implementar guards separados por tipo de actor con Sanctum.", "Configuración + pruebas", "1 d", "T-03.01"),
        ("Implementar rate limiting por actor y ruta con Redis.", "Limitadores + pruebas", "1.5 d", "T-03.02"),
        ("Implementar registro, login, refresh y logout con rotación de token.", "Endpoints + pruebas", "2 d", "T-03.02"),
        ("Implementar OTP para teléfono con expiración y bloqueo.", "Servicio + endpoints", "1.5 d", "T-03.04"),
        ("Implementar recuperación de contraseña con token de un solo uso.", "Flujo completo", "1 d", "T-03.04"),
        ("Implementar sesiones por dispositivo y revocación selectiva/global.", "Endpoints + pruebas", "1 d", "T-03.04"),
        ("Implementar access logs sin PII y su consulta administrativa.", "Tabla + endpoint", "1 d", "T-03.03"),
        ("Configurar cabeceras de seguridad, CORS y política de contenido.", "Configuración + verificación", "0.5 d", "T-03.02"),
        ("Documentar rotación de secretos y probar revocación masiva.", "Runbook + evidencia", "1 d", "T-03.08"),
        ("Pruebas de abuso: fuerza bruta, enumeración y ráfagas.", "Suite de seguridad", "1.5 d", "T-03.06"),
    ],
    "prompts": [{
        "id": "P-03-B",
        "name": "Construir el gateway y la autenticación completa",
        "when": "etapa 03, después de E02 cerrada",
        "role": "Ingeniero de Seguridad de Aplicaciones Senior.",
        "context": [
            "La API ya existe con endpoints de negocio. No cambies sus contratos.",
            "Actores: cliente, rider, negocio, staff administrativo, servicio interno (chatbot), webhooks externos.",
            "Operación en Nicaragua; muchos usuarios comparten IP por redes móviles y cibercafés.",
        ],
        "goal": "Añadir identificación de actor y tenant, límites justos, OTP, sesiones y auditoría de acceso sin degradar la API.",
        "files": ["app/Modules/Identity/Presentation/Middleware/*", "app/Modules/Identity/Domain/*", "config/auth.php", "routes/api.php", "tests/Feature/Security/*"],
        "avoid": ["Bloquear por IP únicamente", "Guardar OTP o tokens en claro", "Romper contratos existentes",
                  "Deshabilitar throttling en pruebas para que pasen"],
        "rules": [
            "Toda ruta declara explícitamente si es pública o protegida.",
            "Límites en Redis con ventana deslizante y cabecera Retry-After.",
            "OTP hasheado, 6 dígitos, 5 minutos, 5 intentos, un solo uso.",
            "Access log sin PII y con request_id en cada entrada.",
        ],
        "steps": [
            "Implementa el middleware de tenant y el contexto de petición.",
            "Separa guards y abilities por tipo de actor.",
            "Implementa rate limiters por IP, actor y ruta sensible.",
            "Completa el flujo auth: registro, login, refresh rotativo, logout, sesiones.",
            "Implementa OTP y recuperación de contraseña con tokens de un solo uso.",
            "Añade access logs, cabeceras de seguridad y CORS restringido.",
            "Escribe pruebas de fuerza bruta, enumeración y ráfagas.",
            "Documenta la rotación de secretos y la revocación masiva.",
        ],
        "verify": ["php artisan test --testsuite=Security", "php artisan route:list --json y verificación de middleware",
                   "Prueba de 100 intentos de login fallidos", "Prueba de 200 requests/min con dos tokens"],
        "accept": ["Cero rutas sin declaración de acceso.", "Bloqueo tras 5 fallos verificado.",
                   "OTP de un solo uso verificado.", "Revocación global en menos de 5 minutos."],
        "output": "Endpoints de seguridad, límites aplicados y evidencia de pruebas.",
        "budget": "Sin nuevas funcionalidades de negocio. Máximo 20 archivos.",
    }],
    "tests": {
        "unit": ["Generación y expiración de OTP.", "Rotación de refresh token.", "Cálculo de ventana deslizante."],
        "integration": ["Ruta protegida sin token devuelve 401.", "Token de otro tenant no accede a recursos ajenos.",
                        "Revocación invalida el token de inmediato.", "Access log registra 403 y 429."],
        "stress": ["1 000 intentos de login por minuto: bloqueo efectivo y sin caída.",
                   "5 000 requests con 100 tokens: límites por actor respetados."],
        "acceptance": [
            ("Toda ruta clasificada como pública o protegida.", "Reporte de route:list"),
            ("Fuerza bruta mitigada.", "Prueba con 100 intentos"),
            ("OTP con expiración e intentos limitados.", "Prueba de tiempo y contador"),
            ("Revocación masiva operativa.", "Evidencia de ejecución cronometrada"),
            ("Sin PII en logs.", "Muestreo de 1 000 entradas"),
            ("Overhead del gateway medido.", "Comparativa antes/después"),
        ],
    },
    "security": [
        "Contraseñas con Argon2id y política mínima de longitud y bloqueo.",
        "Tokens con expiración corta, refresh rotativo y detección de reutilización.",
        "Cabeceras: HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, CSP.",
        "CORS restringido a orígenes conocidos por entorno.",
        "Auditoría de accesos denegados y alerta por picos anómalos.",
        "Procedimiento documentado de respuesta a credenciales comprometidas.",
    ],
    "observ": [
        ["Intentos de login fallidos", "&lt; 5% del total", "Métrica por identificador"],
        ["Ratio 429", "&lt; 1% del tráfico legítimo", "Throttle metrics"],
        ["Latencia del gateway", "&lt; 5 ms", "Timing middleware"],
        ["Tokens revocados por día", "Visible y explicable", "Reporte de seguridad"],
        ["Cobertura de rutas protegidas", "100%", "Prueba en CI"],
    ],
    "business_metrics": ["Registros completados", "Verificaciones de teléfono", "Sesiones activas por plataforma"],
    "risks": [
        ["Límites por IP bloquean usuarios legítimos", "Alta", "Pérdida de pedidos en hora pico", "Límite por actor + revisión semanal de 429"],
        ["OTP no llega (WhatsApp caído)", "Media", "Riders sin poder iniciar turno", "Canal alterno por SMS y reintento controlado"],
        ["Secreto filtrado en repositorio", "Alta", "Compromiso total de la API", "Escaneo pre-commit + rotación inmediata"],
    ],
    "dod": [
        "Gateway y autenticación completos y probados.",
        "Límites documentados por ruta y actor.",
        "OTP y recuperación operativos.",
        "Access logs sin PII y consultables.",
        "Runbook de rotación y revocación publicado en R08.",
        "Pruebas de abuso en verde.",
    ],
    "artifacts": ["Middleware y guards", "Tablas de seguridad", "Suite de pruebas de seguridad", "Runbook de credenciales", "Reporte de límites"],
    "nav": [["E02 · API core", "E02_API_REST_Core.html"], ["E22 · Seguridad integral", "E22_Seguridad_Privacidad_Cumplimiento.html"], ["R08 · Runbooks", "R08_Runbooks_SRE.html"]],
}
S.append(E03)

# ---------------------------------------------------------------------------
E04 = {
    "num": "04",
    "title": "Panel administrativo Laravel: construcción desde cero y núcleo operativo",
    "platform": "Plataforma 3 · Panel Administrativo",
    "pill": "P3",
    "repo": "3-ThimpsonExpressPanelAdministrativo",
    "phase": "Fase 2 · Operación interna",
    "sprint": "Sprints 7–9 (semanas 13–18)",
    "criticality": "Alta · centro de control del negocio",
    "owner": "Tech Lead + Fullstack Laravel",
    "depends": ["E02", "E03"],
    "related": ["E05", "E17", "E18"],
    "kpi_primary": ("100%", "de los módulos operativos sobre Laravel y AdminLTE"),
    "kpi_secondary": ("< 2 s", "carga de dashboard con datos reales"),
    "rule": "El panel administrativo es el centro de control del ecosistema, pero no es dueño de los "
            "datos: consume la misma API que todos los demás. Su valor es la vista operativa y la "
            "capacidad de actuar, no una segunda base de datos paralela.",
    "exec": "El panel administrativo se construye desde cero con Laravel 13.45, PostgreSQL y PHP 8.5 "
            "parcheado contra php2shell, usando la plantilla AdminLTE de "
            "<code>Plantillas_Referencia\\AdminLTE\\</code> y creando el proyecto en "
            "<code>3-ThimpsonExpressPanelAdministrativo\\</code>. No es un CRUD: es el centro de control "
            "que gestiona la aplicación web pública (contenido, comportamiento y cambios programados), "
            "los negocios, los conductores, las solicitudes y el agente de IA administrativo. Debe "
            "incluir las tecnologías necesarias para geolocalización, notificaciones en tiempo real y "
            "cambios de estado en vivo de las entidades. El resultado es un panel con roles reales, "
            "auditoría de cada acción y un dashboard que responde con datos de la API en menos de dos "
            "segundos.",
    "objective": "Construir desde cero el panel administrativo con Laravel 13.45 + AdminLTE en "
                 "<code>3-ThimpsonExpressPanelAdministrativo\\</code>, con roles, auditoría, "
                 "geolocalización, tiempo real y control total de la web pública y de la operación.",
    "krs": [
        "Inventario de 100% de pantallas y acciones del panel PHP actual con estado de migración.",
        "Cero regresiones funcionales: matriz de paridad con evidencia por pantalla.",
        "RBAC con al menos 6 roles y permisos por módulo, verificado por pruebas.",
        "Auditoría de toda acción administrativa con actor, antes/después y request_id.",
        "Dashboard con p95 &lt; 2 s sobre 1 M de órdenes.",
        "Código con PHPStan nivel 8 y cobertura ≥ 85% en módulos migrados.",
    ],
    "in_scope": [
        "Arquitectura Laravel del panel: rutas, controladores, vistas Blade, componentes, AdminLTE de <code>Plantillas_Referencia\\AdminLTE\\</code>.",
        "Geolocalización (mapa operativo único) y notificaciones/estados en tiempo real con Reverb.",
        "Control total de la aplicación web pública: contenidos, comportamiento y programación.",
        "Autenticación de staff, RBAC y menú dinámico por permisos.",
        "Dashboard operativo: órdenes del día, riders activos, ingresos, incidencias.",
        "Módulos de usuarios, clientes, negocios y riders (CRUD con auditoría).",
        "Configuración de servicios y precios base.",
        "Bandeja de solicitudes entrantes (formularios y chatbots) como vista de solo lectura inicial.",
        "Auditoría transversal y registro de actividad.",
    ],
    "out_scope": [
        "Despacho avanzado y mapa en vivo (E05).",
        "Motor de asignación (E17).",
        "Facturación y planes (E19).",
        "Cambios de identidad visual no aprobados por el CEO.",
    ],
    "interfaces": [
        ["E02", "Consume", "Endpoints de usuarios, negocios, riders, órdenes, métricas"],
        ["E05", "Habilita", "Módulos operativos sobre esta base"],
        ["E17", "Invoca", "Asignación manual y automática"],
        ["E19", "Requiere", "Estado de suscripción de cada negocio"],
    ],
    "diagram": """[Panel PHP actual] --inventario--> matriz de paridad
        |
        v
Laravel 13.45 + AdminLTE (continuidad visual)
        |
        +--> Auth staff --> RBAC --> menú dinámico
        |
        +--> Dashboard (API métricas)
        |
        +--> Usuarios / Clientes / Negocios / Conductores
        |
        +--> Servicios y precios
        |
        +--> Auditoría (todo lo que cambia estado)
        |
        v
[API E02] --> PostgreSQL""",
    "arch": [
        ["Blade + AdminLTE", "Interfaz administrativa", "Laravel Blade", "Componentes reutilizables; sin lógica en la vista"],
        ["Livewire", "Tablas y formularios interactivos", "Livewire 4", "Evita SPA separada; menos superficie de error"],
        ["RBAC", "Permisos por módulo y acción", "Spatie Permission", "Roles: super admin, operaciones, despacho, soporte, finanzas, auditor"],
        ["Service layer", "Consumo de la API", "HTTP Client", "Timeout, reintentos y manejo de errores explícito"],
        ["Auditoría", "Registro de cambios", "Observers + audit_logs", "Guarda valores anteriores y nuevos"],
        ["Reportes", "Vistas materializadas", "PostgreSQL", "Refresco programado; nunca consultas pesadas en vivo"],
    ],
    "decisions": [
        "<strong>Se conserva la piel visual</strong> (paleta, iconografía y flujo) para no reentrenar al equipo.",
        "<strong>Livewire en lugar de SPA</strong>: menor complejidad, misma interactividad donde se necesita.",
        "<strong>El panel no escribe en tablas directamente</strong>: usa la API para mantener una sola lógica.",
        "<strong>Roles granulares desde el inicio</strong>: el costo de agregarlos después es rehacer permisos.",
    ],
    "tables": [
        ["<code>core.usuarios</code> + <code>core.roles</code>", "Staff y permisos", "Roles con scope por tenant"],
        ["<code>core.registros_auditoria</code>", "Auditoría de acciones", "Particionada; índice por actor y entidad"],
        ["<code>core.preferencias_usuario</code>", "Preferencias de interfaz", "Tema, columnas visibles, filtros guardados"],
        ["<code>analytics.instantaneas_kpi</code>", "Foto diaria de KPIs", "Permite dashboard rápido sin agregar en vivo"],
        ["<code>core.vistas_guardadas</code>", "Vistas guardadas de listados", "Compartibles por rol"],
    ],
    "data_invariants": [
        "Toda acción administrativa queda auditada con actor, IP y request_id.",
        "Un usuario no puede elevar sus propios permisos.",
        "El dashboard nunca calcula agregados sobre la tabla completa en vivo: usa snapshots o vistas materializadas.",
    ],
    "endpoints": [
        ["GET", "/api/v1/admin/dashboard", "KPIs y series del día", "Permiso dashboard.view"],
        ["GET", "/api/v1/admin/users", "Listado de usuarios con filtros", "Permiso users.view"],
        ["POST", "/api/v1/admin/users", "Alta de usuario staff", "Permiso users.create"],
        ["PATCH", "/api/v1/admin/users/{id}", "Edición con auditoría", "Permiso users.update"],
        ["GET", "/api/v1/admin/businesses", "Negocios y estado de aprobación", "Permiso businesses.view"],
        ["GET", "/api/v1/admin/riders", "Riders, documentos y estado", "Permiso riders.view"],
        ["PUT", "/api/v1/admin/services/{id}/price", "Precio manual de servicio", "Permiso services.pricing"],
        ["GET", "/api/v1/admin/audit", "Consulta de auditoría", "Permiso audit.view"],
        ["GET", "/api/v1/admin/requests", "Solicitudes entrantes", "Permiso requests.view"],
        ["GET", "/api/v1/admin/map/state", "Estado del mapa en vivo (riders, órdenes activas, zonas, incidentes)", "Permiso dispatch.view"],
        ["GET", "/api/v1/admin/map/rider/{id}/trail", "Traza reciente de un rider (bajo demanda)", "Permiso dispatch.view"],
    ],
    "rules": [
        ["ADM-01", "Toda pantalla del panel viejo tiene equivalente nuevo antes de retirarlo.", "Matriz de paridad al 100%"],
        ["ADM-02", "Cada acción destructiva exige confirmación explícita y motivo.", "Prueba de flujo"],
        ["ADM-03", "El panel nunca modifica datos por SQL directo.", "Revisión de código"],
        ["ADM-04", "El dashboard responde en menos de 2 s con 1 M de órdenes.", "Medición con dataset real"],
        ["ADM-05", "Ningún usuario puede asignarse permisos a sí mismo.", "Prueba de escalada"],
        ["ADM-06", "Toda vista de datos personales enmascara documentos y teléfonos por defecto.", "Revisión de UI + prueba"],
    ],
    "edge": [
        "Dos administradores editan el mismo negocio: se detecta conflicto por versión y se avisa.",
        "Un staff pierde permisos mientras tiene la sesión abierta: la siguiente acción se rechaza.",
        "El CEO quiere un precio temporal: se programa vigencia en lugar de sobrescribir el histórico.",
        "Panel viejo y nuevo activos: se redirige por módulo y se registra qué versión atendió la acción.",
    ],
    "tasks": [
        ("Inventariar pantallas, formularios y reportes del panel PHP actual.", "Matriz de paridad", "1.5 d", "—"),
        ("Instalar Laravel 13.45 con AdminLTE y replicar la piel visual.", "Layout base aprobado", "1.5 d", "T-04.01"),
        ("Implementar autenticación de staff y RBAC con 6 roles.", "Auth + permisos", "2 d", "T-04.02"),
        ("Implementar menú dinámico y preferencias de usuario.", "Navegación por permisos", "1 d", "T-04.03"),
        ("Implementar dashboard con snapshots de KPIs.", "Dashboard &lt; 2 s", "2 d", "T-04.03"),
        ("Migrar módulo de usuarios y clientes.", "CRUD + auditoría", "2 d", "T-04.05"),
        ("Migrar módulo de negocios y aprobación de afiliación.", "CRUD + flujo de aprobación", "2 d", "T-04.05"),
        ("Migrar módulo de riders y documentos.", "CRUD + validación de documentos", "2 d", "T-04.05"),
        ("Migrar configuración de servicios y precios.", "Formulario de precios", "1 d", "T-04.05"),
        ("Implementar bandeja de solicitudes entrantes.", "Listado + detalle", "1.5 d", "T-04.05"),
        ("Implementar auditoría transversal y consulta.", "Vista de auditoría", "1.5 d", "T-04.03"),
        ("Pruebas de paridad, permisos y rendimiento.", "Matriz + reporte", "2 d", "T-04.10"),
    ],
    "prompts": [{
        "id": "P-04-B",
        "name": "Migrar el panel administrativo a Laravel conservando la piel",
        "when": "etapa 04, tras inventario del panel PHP",
        "role": "Fullstack Laravel Senior con criterio de UX administrativa.",
        "context": [
            "Existe un panel PHP MVC funcional con HTML5, CSS3, JS, SweetAlert y PostgreSQL. Se migra, no se reinventa.",
            "Consume la API existente; no dupliques lógica de negocio.",
            "Roles iniciales: super_admin, operaciones, despacho, soporte, finanzas, auditor.",
        ],
        "goal": "Construir desde cero el núcleo del panel con Laravel 13.45 + AdminLTE (auth, RBAC, dashboard, usuarios, negocios, riders, servicios, auditoría, geolocalización y tiempo real) en 3-ThimpsonExpressPanelAdministrativo.",
        "files": ["app/Modules/Ops/Presentation/Controllers/Admin/*", "resources/views/admin/*", "routes/web.php", "app/Modules/Ops/Presentation/Livewire/*", "tests/Feature/Admin/*"],
        "avoid": ["Rediseñar la interfaz sin aprobación", "Acceder a la base de datos desde el panel",
                  "Implementar módulos de E05 o E19", "Dejar rutas sin permiso"],
        "rules": [
            "Cada vista Blade usa componentes; ninguna consulta en la vista.",
            "Cada acción sensible exige permiso + confirmación + motivo.",
            "Toda acción queda auditada con actor y request_id.",
            "Tablas con paginación del servidor y filtros validados.",
        ],
        "steps": [
            "Crea el proyecto Laravel en 3-ThimpsonExpressPanelAdministrativo con el layout AdminLTE de Plantillas_Referencia\\AdminLTE\\ y la paleta aprobada.",
            "Implementa auth de staff y RBAC con políticas y menú dinámico.",
            "Implementa el dashboard con snapshots y series diarias.",
            "Migra usuarios, clientes, negocios y riders con CRUD auditado.",
            "Migra servicios y precios con vigencia y motivo de cambio.",
            "Implementa auditoría transversal y su consulta filtrable.",
            "Escribe pruebas de permisos por rol y de no escalada.",
            "Entrega la matriz de paridad con el estado de cada pantalla.",
        ],
        "verify": ["php artisan test --testsuite=Admin", "phpstan analyse --level=8",
                   "Prueba de carga del dashboard con 1 M de órdenes", "Auditoría de una edición de negocio"],
        "accept": ["Toda pantalla del inventario tiene equivalente.", "Cero rutas sin permiso.",
                   "Dashboard bajo 2 s.", "Auditoría completa verificada."],
        "output": "Módulos migrados, matriz de paridad y evidencia de pruebas.",
        "budget": "Sin tocar E05/E19. Máximo 45 archivos.",
    }],
    "tests": {
        "unit": ["Cálculo de KPIs del dashboard.", "Reglas de aprobación de negocio.", "Formateo de moneda y fechas es-NI."],
        "integration": ["Cada rol ve solo su menú y sus datos.", "Toda edición genera registro de auditoría.",
                        "Intento de escalada de permisos se rechaza.", "Sesión sin permiso recibe 403 y se audita."],
        "stress": ["Dashboard con 1 M de órdenes y 50 usuarios concurrentes: p95 &lt; 2 s.",
                   "Listado de 500 000 usuarios con filtros: respuesta &lt; 1.5 s."],
        "acceptance": [
            ("Paridad funcional demostrada pantalla por pantalla.", "Matriz de paridad firmada"),
            ("RBAC correcto en 6 roles.", "Prueba matricial rol × permiso"),
            ("Auditoría de acciones completa.", "Consulta de auditoría con evidencia"),
            ("Dashboard bajo umbral.", "Reporte de carga"),
            ("Cero acceso directo a base de datos.", "Búsqueda de <code>DB::</code> en el panel"),
            ("Piel visual conservada.", "Comparativa de capturas aprobada por el CEO"),
        ],
    },
    "security": [
        "Sesiones de staff con expiración corta y segundo factor para super admin.",
        "Permisos verificados en servidor, nunca solo en el menú.",
        "Confirmación + motivo en acciones destructivas o financieras.",
        "Enmascarado de datos personales por defecto, con revelado auditado.",
        "Restricción de acceso al panel por red o VPN cuando sea posible.",
    ],
    "observ": [
        ["Tiempo de carga del dashboard", "p95 &lt; 2 s", "Middleware de timing"],
        ["Acciones auditadas", "100%", "Comparación con log de cambios"],
        ["Errores 5xx del panel", "&lt; 0.1%", "Sentry"],
        ["Sesiones activas de staff", "Visible", "Panel de seguridad"],
    ],
    "business_metrics": ["Solicitudes atendidas por hora", "Afiliaciones aprobadas", "Tiempo medio de gestión"],
    "risks": [
        ["Regresión funcional al migrar", "Alta", "Pérdida de operación diaria", "Matriz de paridad + convivencia de paneles"],
        ["Permisos demasiado amplios", "Alta", "Fraude interno o error costoso", "Roles mínimos + auditoría + revisión trimestral"],
        ["Dashboard lento con datos reales", "Media", "Pérdida de confianza en el panel", "Snapshots y vistas materializadas"],
    ],
    "dod": [
        "Matriz de paridad al 100% con evidencia.",
        "RBAC y auditoría operativos.",
        "Dashboard bajo el umbral medido.",
        "Pruebas de permisos y escalada en verde.",
        "Aprobación visual del CEO registrada.",
        "Documentación del panel actualizada.",
    ],
    "artifacts": ["Código del panel", "Matriz de paridad", "Configuración de roles", "Reporte de rendimiento", "Manual de uso interno"],
    "nav": [["E05 · Módulos operativos", "E05_Panel_Administrativo_Modulos_Operativos.html"], ["E03 · Gateway", "E03_API_Gateway_Seguridad.html"], ["E19 · Facturación", "E19_Planes_Suscripciones_Facturacion.html"]],
}
S.append(E04)

# ---------------------------------------------------------------------------
E05 = {
    "num": "05",
    "title": "Panel administrativo: módulos operativos, despacho y agente de IA",
    "platform": "Plataforma 3 · Panel Administrativo",
    "pill": "P3",
    "repo": "3-ThimpsonExpressPanelAdministrativo",
    "phase": "Fase 2 · Operación interna",
    "sprint": "Sprints 9–11 (semanas 17–22)",
    "criticality": "Alta · aquí se ejecuta la operación diaria",
    "owner": "Tech Lead + Backend Senior",
    "depends": ["E04", "E17", "E18"],
    "related": ["E15", "E16", "E23"],
    "kpi_primary": ("< 90 s", "asignación manual de una orden"),
    "kpi_secondary": ("0", "órdenes sin seguimiento"),
    "rule": "Este es el puesto de mando: aquí se ve la operación en vivo y se interviene cuando el "
            "automático falla. El agente de IA propone y ejecuta tareas repetitivas, pero toda acción "
            "con impacto económico o legal queda auditada y es reversible.",
    "exec": "Con el núcleo del panel listo, la operación real necesita una consola: tablero de órdenes "
            "en vivo, mapa de flota, despacho manual asistido, gestión de incidencias, seguimiento de "
            "negocios y riders, y un centro de conversaciones donde llegan las solicitudes de los dos "
            "chatbots y de los formularios web. El agente administrativo de IA es la pieza que absorbe "
            "lo repetitivo: clasifica, prioriza, sugiere asignación y responde consultas internas, "
            "siempre con límites explícitos y registro de lo que hizo. Esta etapa define esos límites: "
            "qué puede hacer solo, qué requiere aprobación humana y qué está prohibido.",
    "objective": "Construir la consola operativa del ecosistema: monitoreo en vivo de órdenes y flota, "
                 "despacho manual asistido, gestión de incidencias, centro de conversaciones y agente "
                 "de IA administrativo con límites auditables.",
    "krs": [
        "Tablero de órdenes en vivo con actualización &lt; 3 s y filtros por estado, zona y rider.",
        "Mapa de flota con última posición de cada rider y estado de carga de trabajo.",
        "Despacho manual con sugerencia automática de candidatos (distancia y capacidad).",
        "Centro de conversaciones unificado: web, WhatsApp y formularios en una sola bandeja.",
        "Agente de IA con 3 niveles de autonomía definidos y 100% de acciones auditadas.",
        "SLA de atención: primera respuesta &lt; 2 min en horario operativo.",
    ],
    "in_scope": [
        "Tablero de órdenes en tiempo real con cambios de estado y reasignación.",
        "Mapa de flota y lista de riders con carga, distancia y disponibilidad.",
        "Despacho manual y reasignación con motivo obligatorio.",
        "Gestión de incidencias: retrasos, daños, direcciones erradas, cancelaciones.",
        "Centro de conversaciones y bandeja única de solicitudes.",
        "Agente de IA administrativo: clasificación, resumen, sugerencias y tareas programadas.",
        "Consola de supervisión de chatbots y escalamiento a humano.",
        "Reportes operativos diarios y semanales (base para E19 y E21).",
        "Vigencia del horario de los riders de entrega (lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00, America/Managua): el panel bloquea el despacho de entregas en motocicleta fuera de horario; los negocios gestionan su propio horario.",
    ],
    "out_scope": [
        "Algoritmo de asignación automática completo (E17).",
        "Entrenamiento de modelos de IA (E15).",
        "Facturación y cobros (E19).",
        "Operación de despacho de entregas en motocicleta fuera del horario de los riders; los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E17", "Consume", "Candidatos de asignación y reglas de capacidad"],
        ["E18", "Consume", "Canales de tiempo real y notificaciones"],
        ["E15/E16", "Consume", "Sesiones y mensajes de chatbot"],
        ["E23", "Provee", "Consola para el piloto y la operación diaria"],
    ],
    "diagram": """Chatbot web / WhatsApp / Formularios
        |                |            |
        +----------------+------------+
                         v
             Bandeja única de solicitudes
                         |
                [Agente IA administrativo]
                 | clasifica | prioriza | sugiere
                         v
                 Consola de operación
        +--------+--------+---------+---------+
        | Órdenes|  Mapa  |Despacho |Incidencias|
        +--------+--------+---------+---------+
                         |
                    [API E02/E17] --> PostgreSQL
                         |
                 [Tiempo real E18] --> clientes""",
    "arch": [
        ["Tablero en vivo", "Estado de órdenes y flota", "Livewire + Reverb", "Suscripción por tenant; reconexión automática"],
        ["Mapa", "Posición y carga de riders", "Leaflet + PostGIS", "Tiles autohospedados o proveedor con caché"],
        ["Despacho manual", "Selección y confirmación de rider", "Servicio de despacho", "Registra motivo y actor"],
        ["Bandeja unificada", "Conversaciones de todos los canales", "Livewire + colas", "Orden por antigüedad y prioridad"],
        ["Agente IA", "Clasificar, resumir y sugerir", "LLM + herramientas internas", "Nunca ejecuta pagos ni cambios de precio"],
        ["Reportes", "Cortes diarios y semanales", "Vistas materializadas", "Exportación a CSV/PDF"],
    ],
    "decisions": [
        "<strong>El agente propone, el humano aprueba</strong> en acciones con impacto económico.",
        "<strong>Autonomía por niveles:</strong> L1 informa, L2 ejecuta tareas reversibles, L3 requiere aprobación.",
        "<strong>Una sola bandeja</strong> para todos los canales: evita que WhatsApp y web compitan por atención.",
        "<strong>Mapa con posiciones cada 15 s</strong>, no streaming continuo: suficiente para operar y barato en datos.",
    ],
    "tables": [
        ["<code>orders.pedidos</code>", "Estado y asignación", "Índices por estado y zona"],
        ["<code>fleet.ubicaciones_conductor</code>", "Última posición conocida", "Vista materializada de última posición"],
        ["<code>support.tiquetes</code>", "Incidencias y casos", "Prioridad, SLA, responsable"],
        ["<code>chat.sesiones_chat</code>", "Sesiones de conversación", "Canal, estado, agente asignado"],
        ["<code>dispatch.eventos_despacho</code>", "Historial de asignaciones", "Actor, motivo, resultado"],
        ["<code>analytics.instantaneas_kpi</code>", "Cortes diarios", "Refresco programado"],
    ],
    "data_invariants": [
        "Toda reasignación deja rastro del rider anterior, el nuevo y el motivo.",
        "Una incidencia no se cierra sin resolución escrita.",
        "El agente de IA registra cada acción con su nivel de autonomía y la evidencia usada.",
    ],
    "endpoints": [
        ["GET", "/api/v1/admin/ops/board", "Órdenes activas por estado", "Permiso ops.view"],
        ["GET", "/api/v1/admin/ops/riders", "Riders con posición y carga", "Permiso ops.view"],
        ["POST", "/api/v1/admin/orders/{id}/assign", "Asignación manual", "Permiso ops.dispatch"],
        ["POST", "/api/v1/admin/orders/{id}/reassign", "Reasignación con motivo", "Permiso ops.dispatch"],
        ["POST", "/api/v1/admin/orders/{id}/incidents", "Registrar incidencia", "Permiso ops.incidentes"],
        ["GET", "/api/v1/admin/conversations", "Bandeja unificada", "Permiso support.view"],
        ["POST", "/api/v1/admin/conversations/{id}/handoff", "Tomar conversación", "Permiso support.reply"],
        ["POST", "/api/v1/admin/ai/tasks", "Solicitar tarea al agente", "Permiso ai.use"],
        ["GET", "/api/v1/admin/ai/audit", "Auditoría del agente", "Permiso ai.audit"],
    ],
    "rules": [
        ["OPS-01", "Ninguna orden puede quedar sin responsable más de 3 minutos en horario operativo.", "Alerta y reporte"],
        ["OPS-02", "Toda reasignación exige motivo de catálogo.", "Validación de request"],
        ["OPS-03", "El agente no puede cambiar precios, aprobar pagos ni borrar datos.", "Revisión de herramientas expuestas"],
        ["OPS-04", "Una incidencia abierta bloquea el cierre de la orden.", "Prueba de flujo"],
        ["OPS-05", "Toda conversación escalada conserva el historial completo.", "Prueba de handoff"],
        ["OPS-06", "Fuera del horario de los riders de entrega no se despachan órdenes nuevas de entrega en motocicleta; el panel lo indica y queda auditado.", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "Rider se desconecta con 3 órdenes: se marcan para reasignación prioritaria.",
        "WhatsApp cae: la bandeja sigue operando y las solicitudes se acumulan con reintento.",
        "Orden duplicada del mismo cliente en 2 minutos: se detecta y se vincula.",
        "Mapa con 300 riders: se agrupa por zona para no saturar el navegador.",
    ],
    "tasks": [
        ("Construir el tablero de órdenes en vivo con Reverb.", "Tablero funcional", "2 d", "—"),
        ("Construir el mapa de flota con última posición y carga.", "Mapa + leyenda", "2 d", "T-05.01"),
        ("Implementar despacho manual y reasignación con motivo.", "Flujo completo", "1.5 d", "T-05.02"),
        ("Implementar gestión de incidencias con SLA.", "Módulo de casos", "1.5 d", "T-05.03"),
        ("Construir bandeja unificada de conversaciones.", "Bandeja con filtros", "2 d", "T-05.03"),
        ("Implementar handoff de chatbot a humano.", "Flujo de escalamiento", "1 d", "T-05.05"),
        ("Implementar agente de IA con 3 niveles de autonomía.", "Herramientas + auditoría", "2.5 d", "T-05.05"),
        ("Implementar reportes operativos diarios y semanales.", "Reportes exportables", "1.5 d", "T-05.04"),
        ("Pruebas de carga del tablero y del mapa.", "Reporte de rendimiento", "1.5 d", "T-05.08"),
    ],
    "prompts": [{
        "id": "P-05-B",
        "name": "Consola operativa, despacho y agente administrativo",
        "when": "etapa 05, después de E04",
        "role": "Backend Senior + especialista en operaciones logísticas.",
        "context": [
            "Panel Laravel ya operativo con RBAC y auditoría.",
            "Reglas: máximo 3 órdenes por rider, radio de 3.5 km, precios C$40 por parada.",
            "El agente de IA nunca mueve dinero ni cambia precios.",
        ],
        "goal": "Entregar tablero en vivo, mapa, despacho manual, incidencias, bandeja unificada y agente administrativo con auditoría.",
        "files": ["app/Modules/Ops/Presentation/Livewire/*", "app/Modules/Dispatch/Domain/*", "resources/views/admin/ops/*", "tests/Feature/Ops/*"],
        "avoid": ["Implementar el motor automático de E17", "Dar al agente permisos de escritura sobre precios o pagos",
                  "Consultar la base directamente desde el frontend"],
        "rules": [
            "Toda acción operativa se audita con actor, motivo y request_id.",
            "El tablero se actualiza por eventos, no por polling agresivo.",
            "La bandeja unifica canales sin perder el identificador de origen.",
            "El agente usa herramientas explícitas y registra cada llamada.",
        ],
        "steps": [
            "Implementa el tablero con suscripción a canales por tenant.",
            "Implementa el mapa con última posición y carga de trabajo.",
            "Implementa despacho y reasignación con motivo obligatorio.",
            "Implementa incidencias con SLA y bloqueo de cierre.",
            "Implementa la bandeja unificada y el handoff.",
            "Implementa el agente con herramientas L1/L2/L3 y auditoría.",
            "Agrega reportes operativos y exportación.",
            "Prueba con 300 riders y 1 000 órdenes activas.",
        ],
        "verify": ["php artisan test --testsuite=Ops", "Prueba de carga del tablero",
                   "Auditoría de 20 acciones del agente", "Verificación de que el agente no accede a precios"],
        "accept": ["Tablero bajo 3 s de latencia de actualización.", "Cero órdenes sin responsable en la prueba.",
                   "Agente sin permisos prohibidos.", "Reportes exportables correctos."],
        "output": "Módulos operativos y evidencia de pruebas.",
        "budget": "Máximo 35 archivos. Sin tocar E17.",
    }],
    "tests": {
        "unit": ["Prioridad de bandeja.", "Nivel de autonomía por tipo de acción.", "Cálculo de SLA de incidencia."],
        "integration": ["Tablero recibe evento al cambiar estado de orden.", "Reasignación deja historial completo.",
                        "Agente registra auditoría de cada herramienta usada.", "Handoff conserva historial."],
        "stress": ["300 riders y 1 000 órdenes activas: tablero estable.", "500 conversaciones concurrentes sin pérdida."],
        "acceptance": [
            ("Tablero en vivo funcionando.", "Video o captura con fecha"),
            ("Mapa con última posición y carga.", "Verificación con 300 riders"),
            ("Despacho manual con motivo.", "Prueba de flujo"),
            ("Bandeja unificada operativa.", "Prueba con 3 canales"),
            ("Agente auditado y limitado.", "Revisión de herramientas y logs"),
            ("Reportes exportables.", "CSV y PDF generados"),
        ],
    },
    "security": [
        "El agente opera con una cuenta de servicio con permisos mínimos.",
        "Toda herramienta expuesta al agente valida tenant y permisos igual que un humano.",
        "Datos de conversaciones con retención definida y acceso auditado.",
        "Ubicaciones de riders tratadas como dato sensible.",
    ],
    "observ": [
        ["Latencia del tablero", "&lt; 3 s", "Eventos + métricas"],
        ["Órdenes sin asignar", "0 por más de 3 min", "Alerta"],
        ["SLA de primera respuesta", "&lt; 2 min", "Reporte de soporte"],
        ["Acciones del agente", "100% auditadas", "Tabla de auditoría"],
    ],
    "business_metrics": ["Órdenes despachadas por hora", "Incidencias por 100 órdenes", "Tiempo medio de resolución"],
    "risks": [
        ["Agente con permisos excesivos", "Alta", "Cambios automáticos costosos o irreversibles", "Permisos mínimos + auditoría + pruebas negativas"],
        ["Bandeja saturada en hora pico", "Media", "Clientes sin respuesta", "Priorización automática y plantillas"],
        ["Mapa lento en equipos modestos", "Media", "Operación a ciegas", "Agrupación por zona y posiciones cada 15 s"],
    ],
    "dod": [
        "Consola operativa completa y probada.",
        "Agente con límites documentados y auditados.",
        "Reportes operativos disponibles.",
        "Pruebas de carga en verde.",
        "Manual de operación actualizado.",
    ],
    "artifacts": ["Módulos operativos", "Configuración del agente", "Reportes", "Manual de operación", "Reporte de carga"],
    "nav": [["E17 · Motor de asignación", "E17_Motor_Asignacion_Logistica.html"], ["E15 · Chatbot web", "E15_Chatbot_Web_IA.html"], ["E23 · Operación", "E23_Operacion_Lanzamiento_Ocotal.html"]],
}
S.append(E05)
