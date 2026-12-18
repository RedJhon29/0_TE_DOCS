"""
stages_e.py - Datos de las etapas E14 a E17.
App Negocios, chatbots (web y WhatsApp) y motor de asignación logística.
"""

S = []

# ---------------------------------------------------------------------------
E14 = {
    "num": "14",
    "title": "App Negocios React Native: gestión móvil del negocio",
    "platform": "Plataforma 7 · App Negocios",
    "pill": "P7",
    "repo": "7-ThimpsonExpressAppNegocios",
    "phase": "Fase 4 · Móvil",
    "sprint": "Sprints 30–32 (semanas 59–64)",
    "criticality": "Media-alta · adopción del negocio pequeño",
    "owner": "Mobile Lead + Producto",
    "depends": ["E06", "E07"],
    "related": ["E09", "E19"],
    "kpi_primary": ("100%", "paridad con el panel de negocios"),
    "kpi_secondary": ("< 5 s", "publicar un producto desde el móvil"),
    "rule": "La app de negocios no es una versión recortada: es el mismo panel con las mismas "
            "credenciales y los mismos permisos. Un negocio que opera desde el teléfono debe poder "
            "hacer todo lo que hace desde el escritorio, según su plan.",
    "exec": "Muchos negocios de Ocotal no tienen computadora, pero sí un teléfono. Si la gestión "
            "depende de un panel web, esos negocios no publican catálogo ni atienden pedidos con "
            "rapidez. Esta etapa construye la app móvil del negocio reutilizando la API y respetando "
            "los límites del plan: alta rápida de productos con foto, control de stock, bandeja de "
            "pedidos con alertas, y métricas básicas del día. La prioridad es velocidad de publicación "
            "y notificación confiable de pedidos nuevos, que es donde se pierde dinero.",
    "objective": "Construir la App Negocios con paridad funcional respecto al panel web, publicación "
                 "rápida de catálogo, control de pedidos y notificaciones confiables.",
    "krs": [
        "Publicar un producto con foto en menos de 5 pasos y menos de 2 minutos.",
        "Notificación de pedido nuevo en menos de 5 segundos desde su creación.",
        "Paridad funcional verificada con el panel web por módulo.",
        "Límites de plan aplicados y comunicados con claridad.",
        "Gestión de stock y pedidos sin errores de concurrencia.",
        "Onboarding de negocio en la app en menos de 3 minutos.",
    ],
    "in_scope": [
        "Login con credenciales del panel y selección de sucursal.",
        "Alta y edición de productos con cámara y compresión.",
        "Control de stock y movimientos rápidos.",
        "Bandeja de pedidos con aceptar, preparar y entregar a rider.",
        "Notificaciones push por pedido nuevo y cambios de estado.",
        "Perfil público del negocio editable.",
        "Métricas del día: pedidos, ventas, productos agotados.",
        "Gestión de miembros con permisos según rol.",
    ],
    "out_scope": [
        "Funciones exclusivas del panel administrativo.",
        "Promociones avanzadas (solo lectura en v1 móvil).",
        "Facturación del plan (E19).",
        "Atención de pedidos de entrega en motocicleta fuera del horario de los riders de Thimpson Express; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E06/E07", "Reutiliza", "Reglas, catálogo e inventario"],
        ["E18", "Consume", "Push y eventos de pedido"],
        ["E19", "Consulta", "Plan y límites"],
    ],
    "diagram": """Negocio (móvil)
   |
   +-- Catálogo --> foto --> publicación (5 pasos)
   +-- Stock --> movimientos
   +-- Pedidos --> aceptar --> preparar --> entregar a conductor
   +-- Métricas del día
   |
   v
API E02 (mismas reglas que el panel web)""",
    "arch": [
        ["Expo", "Base compartida con app cliente", "EAS", "Monorepo de componentes si aplica"],
        ["Cámara", "Fotos de producto", "expo-image-picker", "Compresión y recorte antes de subir"],
        ["Push", "Pedidos nuevos", "FCM + Expo", "Canal de alta prioridad"],
        ["Estado remoto", "Caché y sincronización", "TanStack Query", "Invalidación al recibir push"],
        ["Permisos", "Roles internos", "API + guardas locales", "El servidor decide, la app refleja"],
    ],
    "decisions": [
        "<strong>Mismas credenciales que el panel web</strong>: sin cuentas paralelas.",
        "<strong>Publicación guiada en 5 pasos</strong> con foto obligatoria y datos mínimos.",
        "<strong>Push de alta prioridad para pedidos</strong> con sonido distinto al resto.",
        "<strong>Modo de una mano</strong> para operar en mostrador.",
    ],
    "tables": [
        ["<code>catalog.productos</code>", "Productos", "Mismas reglas que el panel"],
        ["<code>catalog.niveles_stock</code>", "Stock por sucursal", "Actualización transaccional"],
        ["<code>orders.pedidos</code>", "Pedidos recibidos", "Filtrado por negocio"],
        ["<code>core.dispositivos</code>", "Push tokens del negocio", "Uno por dispositivo"],
        ["<code>business.miembros_negocio</code>", "Miembros y roles", "Permisos reflejados en la app"],
    ],
    "data_invariants": [
        "La app nunca muestra funciones fuera del plan del negocio.",
        "Un pedido aceptado desde el móvil no puede aceptarse de nuevo desde el panel.",
        "Toda foto se comprime antes de subir y conserva metadatos mínimos.",
    ],
    "endpoints": [
        ["POST", "/api/v1/auth/login", "Login del negocio", "Credenciales del panel"],
        ["GET", "/api/v1/business/products", "Catálogo propio", "Miembro autenticado"],
        ["POST", "/api/v1/business/products", "Crear producto con foto", "Permiso + plan"],
        ["GET", "/api/v1/business/orders", "Pedidos recibidos", "Miembro autenticado"],
        ["POST", "/api/v1/business/orders/{id}/accept", "Aceptar pedido", "Permiso orders.manage"],
        ["POST", "/api/v1/business/inventory/movements", "Movimiento rápido de stock", "Permiso inventory.manage"],
        ["GET", "/api/v1/business/metrics/today", "Métricas del día", "Permiso reports.view"],
        ["POST", "/api/v1/devices", "Registrar push token", "Autenticado"],
    ],
    "rules": [
        ["APPB-01", "La app respeta los mismos permisos que el panel.", "Prueba matricial de roles"],
        ["APPB-02", "El push de pedido nuevo llega en menos de 5 s.", "Prueba con pedido real"],
        ["APPB-03", "Una foto mayor a 5 MB se rechaza o se comprime.", "Prueba de carga"],
        ["APPB-04", "Un producto no se publica sin precio y categoría.", "Validación"],
    ],
    "edge": [
        "Negocio sin conexión: el producto se guarda como borrador local y se publica al reconectar.",
        "Dos miembros aceptan el mismo pedido: solo uno lo toma, el otro recibe aviso.",
        "Plan Free alcanza el límite de productos: se muestra upgrade claro, sin bloquear la app.",
    ],
    "tasks": [
        ("Configurar Expo y reutilizar componentes de la app cliente.", "Base del proyecto", "1 d", "—"),
        ("Implementar login y selección de sucursal.", "Sesión del negocio", "1 d", "T-14.01"),
        ("Implementar catálogo y publicación guiada con cámara.", "Alta de producto", "2.5 d", "T-14.02"),
        ("Implementar control de stock y movimientos.", "Stock móvil", "1.5 d", "T-14.02"),
        ("Implementar bandeja de pedidos con acciones.", "Pedidos operativos", "2 d", "T-14.02"),
        ("Implementar push de pedido nuevo y cambios.", "Notificaciones", "1.5 d", "T-14.05"),
        ("Implementar métricas del día y perfil público.", "Pantallas de resumen", "1.5 d", "T-14.05"),
        ("Pruebas de paridad, permisos y concurrencia.", "Suite + checklist", "1.5 d", "T-14.06"),
    ],
    "prompts": [{
        "id": "P-14-B",
        "name": "App Negocios con paridad de panel",
        "when": "etapa 14, después de E06/E07",
        "role": "Mobile Lead con experiencia en apps B2B de retail.",
        "context": [
            "Mismas credenciales del panel web; no crear cuentas nuevas.",
            "Directorio de construcción: C:\\SERVIDOR\\Apache24\\htdocs\\7-ThimpsonExpressAppNegocios\\.",
            "Planes Free, Pro, Premium, Gold con límites definidos en E19.",
            "Pedidos se entregan siempre con la flota de Thimpson.",
        ],
        "goal": "Entregar app de negocio con catálogo rápido, stock, pedidos y push, con paridad funcional.",
        "files": ["app/", "src/features/catalog/*", "src/features/orders/*", "tests/*"],
        "avoid": ["Ocultar funciones por plan solo en la UI", "Permitir pedidos sin límite de plan",
                  "Subir imágenes sin comprimir", "Duplicar lógica de precios"],
        "rules": [
            "Permisos y límites se validan en el servidor y se reflejan en la app.",
            "Publicación de producto en 5 pasos máximo.",
            "Push de pedido nuevo con alta prioridad.",
            "Borradores locales para productos sin conexión.",
        ],
        "steps": [
            "Configura Expo y componentes compartidos.",
            "Implementa login y selección de sucursal.",
            "Implementa catálogo con cámara y compresión.",
            "Implementa stock y movimientos rápidos.",
            "Implementa bandeja de pedidos y acciones.",
            "Implementa push y refresco automático.",
            "Implementa métricas del día y perfil público.",
            "Verifica paridad contra el panel y permisos por rol.",
        ],
        "verify": ["npx tsc --noEmit", "npm test", "Prueba de pedido nuevo con push en &lt; 5 s",
                   "Checklist de paridad contra el panel"],
        "accept": ["Paridad verificada.", "Límites de plan correctos.", "Push bajo 5 s.",
                   "Producto publicado en menos de 2 min."],
        "output": "App funcional y checklist de paridad.",
        "budget": "Máximo 35 archivos.",
    }],
    "tests": {
        "unit": ["Compresión de imagen.", "Validación de producto.", "Formato de métricas."],
        "integration": ["Push al crear pedido.", "Concurrencia de aceptación.", "Límite de plan por rol."],
        "stress": ["100 pedidos simultáneos a un negocio: bandeja consistente.",
                   "Publicación de 200 productos con fotos sin degradar."],
        "acceptance": [
            ("Paridad con el panel.", "Checklist firmado"),
            ("Publicación rápida.", "Cronometraje de 5 productos"),
            ("Push confiable.", "Prueba con 20 pedidos"),
            ("Permisos correctos.", "Prueba por rol"),
        ],
    },
    "security": [
        "Mismas políticas de sesión y permisos que el panel web.",
        "Tokens en SecureStore y revocación remota.",
        "Fotos de producto sin datos personales embebidos.",
    ],
    "observ": [
        ["Entrega de push", "&gt; 95%", "Reporte de proveedor"],
        ["Tiempo de publicación", "&lt; 2 min", "Métrica de flujo"],
        ["Crash rate", "&lt; 2%", "Sentry"],
    ],
    "business_metrics": ["Productos publicados desde móvil", "Pedidos atendidos", "Tiempo de aceptación"],
    "risks": [
        ["Adopción baja por complejidad", "Media", "Negocios siguen usando el panel", "Publicación en 5 pasos y capacitación"],
        ["Push no llega", "Alta", "Pedidos sin atender", "Canal de alta prioridad + correo de respaldo"],
    ],
    "dod": [
        "Paridad funcional verificada.",
        "Push y publicación medidos.",
        "Permisos correctos.",
        "Build publicado en canal interno.",
    ],
    "artifacts": ["App compilada", "Checklist de paridad", "Manual del negocio móvil"],
    "nav": [["E06 · Panel de negocios", "E06_Panel_Negocios_Laravel.html"], ["E09 · Marketplace", "E09_App_Web_Publica_Marketplace.html"], ["E19 · Planes", "E19_Planes_Suscripciones_Facturacion.html"]],
}
S.append(E14)

# ---------------------------------------------------------------------------
E15 = {
    "num": "15",
    "title": "Chatbot web con IA: captación y creación de solicitudes",
    "platform": "Transversal · IA conversacional",
    "pill": "tr",
    "repo": "2-ThimpsonExpressAPI + 4-ThimpsonExpressAppWeb",
    "phase": "Fase 5 · Automatización",
    "sprint": "Sprints 33–35 (semanas 65–70)",
    "criticality": "Alta · canal de captación en horario de los riders de entrega",
    "owner": "Backend Senior + Especialista IA",
    "depends": ["E02", "E09", "E11", "E17"],
    "related": ["E05", "E16", "E18"],
    "kpi_primary": ("≥ 70%", "solicitudes completadas sin humano"),
    "kpi_secondary": ("< 90 s", "tiempo medio hasta solicitud creada"),
    "rule": "El chatbot no inventa precios, coberturas ni disponibilidad: responde con datos del "
            "catálogo y de la API. Si no sabe, pregunta o escala a un humano. Una respuesta inventada "
            "cuesta dinero real y confianza.",
    "exec": "El chatbot web es el primer contacto de muchos clientes. Debe recibir, orientar, cotizar "
            "y crear la solicitud completa sin fricción dentro del horario de los riders de entrega (lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00, America/Managua). Fuera de ese horario informa el horario de los riders y no crea solicitudes de entrega en motocicleta; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson. La tentación es conectar un "
            "LLM al chat y esperar magia; el resultado es un asistente que inventa precios y confunde "
            "servicios. Esta etapa construye un flujo híbrido: máquina de estados determinista para el "
            "proceso de pedido y LLM solo para comprensión de lenguaje y redacción, con recuperación de "
            "datos reales (RAG) sobre el catálogo. Cada solicitud creada se registra con su "
            "transcripción y se envía a la bandeja de operaciones. El propósito de los bots, agentes de IA y "
            "asistentes virtuales es automatizar la toma de solicitudes y asignarlas automáticamente al "
            "conductor más adecuado, pero siempre permitiendo la intervención humana cuando sea necesaria.",
    "objective": "Construir el chatbot web con flujo determinista de solicitud, comprensión de lenguaje "
                 "natural asistida por LLM, datos reales de catálogo y escalamiento a humano.",
    "krs": [
        "Solicitud completa creada por el bot en ≥ 70% de las conversaciones válidas.",
        "Cero precios o coberturas fuera del catálogo oficial en producción (verificado por muestreo).",
        "Escalamiento a humano con contexto completo en menos de 10 s.",
        "Transcripción y datos de la solicitud persistidos y auditables.",
        "Tiempo medio hasta solicitud creada &lt; 90 s.",
        "Respuesta del bot en menos de 2 s percibidos (streaming).",
    ],
    "in_scope": [
        "Widget de chat embebido en la web pública.",
        "Máquina de estados: bienvenida, verificación, servicio, origen, destino, paradas, confirmación.",
        "Cálculo de precio con la API y presentación clara del desglose.",
        "Comprensión de lenguaje natural con LLM y extracción estructurada.",
        "RAG sobre catálogo, precios, cobertura y FAQ.",
        "Creación de solicitud y envío a la bandeja de E05.",
        "Escalamiento a humano y transferencia de contexto.",
        "Registro de conversaciones con retención y privacidad.",
        "Métricas de embudo conversacional.",
        "Aviso del horario de los riders de entrega y bloqueo de creación de solicitudes de entrega en motocicleta fuera de ese horario.",
    ],
    "out_scope": [
        "Canal WhatsApp (E16).",
        "Voz o llamadas.",
        "Entrenamiento de modelos propios.",
        "Atención de solicitudes de entrega en motocicleta fuera del horario de los riders; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E02", "Consume", "Catálogo, cotización y creación de orden"],
        ["E05", "Entrega", "Solicitudes y escalamientos"],
        ["E17", "Dispara", "Asignación al crear la orden"],
        ["E11", "Consume", "FAQ y contenido aprobado"],
    ],
    "diagram": """Visitante --> Widget
                |
        [Orquestador de flujo determinista]
                |
    +-----------+------------+
    |                        |
[LLM: intención]        [API: precios y cobertura]
    |                        |
    +-----------+------------+
                |
        Solicitud validada --> crear orden --> bandeja E05
                |                                |
        Transcripción + métricas          Asignación E17
                |
        Si no puede resolver --> transferencia humana con contexto""",
    "arch": [
        ["Widget", "Interfaz de conversación", "Web component + SSE", "Carga diferida; no bloquea la web"],
        ["Orquestador", "Máquina de estados del pedido", "Servicio backend", "Determinista y testeable"],
        ["LLM", "Comprensión y redacción", "Proveedor con function calling", "Salida estructurada validada"],
        ["RAG", "Datos reales", "Búsqueda en catálogo y FAQ", "Sin invención: si no hay dato, se pregunta"],
        ["Persistencia", "Historial y auditoría", "chat_* tables", "Retención definida"],
        ["Handoff", "Transferencia a humano", "Cola + bandeja", "Contexto completo en un solo registro"],
    ],
    "decisions": [
        "<strong>Flujo determinista primero, LLM después.</strong> El LLM entiende y redacta; el estado lo controla el código.",
        "<strong>Salida estructurada validada por JSON Schema.</strong> Si el modelo devuelve algo inválido, se reintenta o se pregunta.",
        "<strong>Precios siempre desde la API.</strong> El modelo nunca calcula dinero.",
        "<strong>Todo escalamiento lleva contexto.</strong> El humano no empieza de cero.",
    ],
    "tables": [
        ["<code>chat.sesiones_chat</code>", "Sesión de conversación", "Canal, estado, usuario asociado"],
        ["<code>chat.mensajes_chat</code>", "Mensajes y metadatos", "Rol, tokens, herramienta usada"],
        ["<code>chat.intenciones_chat</code>", "Intenciones detectadas", "Confianza y resultado"],
        ["<code>chat.transferencias_chat</code>", "Escalamientos", "Motivo, agente, tiempos"],
        ["<code>chat.metricas_conversacion</code>", "Embudo", "Inicio, servicio elegido, solicitud creada"],
    ],
    "data_invariants": [
        "Un precio mostrado por el bot proviene de una llamada registrada a la API.",
        "Toda conversación tiene un identificador y un canal.",
        "Un handoff conserva el historial completo y el estado del flujo.",
        "Ninguna solicitud de entrega en motocicleta se crea fuera del horario de los riders de entrega; los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "endpoints": [
        ["POST", "/api/v1/chat/sessions", "Iniciar conversación", "Pública + anti-bot"],
        ["POST", "/api/v1/chat/sessions/{id}/messages", "Enviar mensaje", "Sesión válida + throttle"],
        ["GET", "/api/v1/chat/sessions/{id}/stream", "Streaming de respuesta", "Sesión válida (SSE)"],
        ["POST", "/api/v1/chat/sessions/{id}/handoff", "Escalar a humano", "Sesión válida"],
        ["POST", "/api/v1/chat/sessions/{id}/order", "Crear solicitud desde el chat", "Sesión verificada"],
        ["GET", "/api/v1/admin/chat/metrics", "Métricas del embudo", "Permiso ai.audit"],
    ],
    "rules": [
        ["BOT-01", "El bot no responde precios ni cobertura sin consultar la API.", "Muestreo + registro de llamadas"],
        ["BOT-02", "Toda salida del LLM se valida contra esquema antes de usarse.", "Prueba con salida inválida"],
        ["BOT-03", "Un handoff incluye historial, servicio y datos capturados.", "Prueba de transferencia"],
        ["BOT-04", "El bot no promete tiempos de entrega no calculados.", "Revisión de plantillas"],
        ["BOT-05", "Toda sesión respeta la política de privacidad y retención.", "Auditoría de datos"],
        ["BOT-06", "Fuera del horario de los riders de entrega el bot informa ese horario y no crea solicitudes de entrega en motocicleta.", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "El cliente escribe 'quiero mandar algo a mi mamá': el bot detecta intención de mandado y pide datos faltantes uno por uno.",
        "El LLM devuelve un precio inventado: el validador lo descarta y se usa el de la API.",
        "El cliente insulta o pide algo fuera de alcance: respuesta cortés y escalamiento.",
        "El cliente abandona a mitad: la sesión queda recuperable por 24 horas.",
        "El cliente escribe fuera del horario de los riders de entrega: el bot informa ese horario y no crea la solicitud de entrega en motocicleta.",
    ],
    "tasks": [
        ("Diseñar la máquina de estados del flujo de solicitud.", "Diagrama + especificación", "1 d", "—"),
        ("Implementar widget y streaming de respuestas.", "Widget embebido", "2 d", "T-16.01"),
        ("Implementar integración con LLM y salida estructurada.", "Orquestador", "2.5 d", "T-16.01"),
        ("Implementar RAG de catálogo, precios y FAQ.", "Recuperación funcional", "2 d", "T-16.03"),
        ("Implementar creación de solicitud validada.", "Orden creada desde chat", "1.5 d", "T-16.03"),
        ("Implementar handoff con contexto a la bandeja.", "Escalamiento", "1.5 d", "T-16.04"),
        ("Implementar métricas del embudo y auditoría.", "Panel de métricas", "1 d", "T-16.05"),
        ("Pruebas de conversación, invención y carga.", "Suite + muestreo", "2 d", "T-16.05"),
    ],
    "prompts": [{
        "id": "P-15-B",
        "name": "Chatbot web con flujo determinista y RAG",
        "when": "etapa 15",
        "role": "Ingeniero de IA aplicada con experiencia en asistentes transaccionales.",
        "context": [
            "Servicios y precios: C$40 por parada para mandado, delivery y encomienda; precio manual para el resto.",
            "La API es la única fuente de precios y cobertura.",
            "Existe bandeja de operaciones (E05) y motor de asignación (E17).",
        ],
        "goal": "Implementar el chatbot web que completa solicitudes reales sin inventar datos y escala a humano con contexto.",
        "files": ["app/Modules/Chat/Domain/*", "app/Modules/Chat/Infrastructure/Ia/*", "resources/js/chat/*", "prompts/", "tests/Feature/Chat/*"],
        "avoid": ["Dejar que el LLM calcule precios", "Ejecutar acciones sin validar esquema",
                  "Guardar conversaciones sin política de retención", "Prometer tiempos no calculados"],
        "rules": [
            "El estado lo controla el código; el LLM solo interpreta y redacta.",
            "Toda salida del modelo pasa por JSON Schema.",
            "Toda cifra mostrada proviene de una llamada registrada a la API.",
            "Todo handoff incluye contexto completo.",
        ],
        "steps": [
            "Define la máquina de estados y sus transiciones.",
            "Implementa el widget con streaming.",
            "Integra el LLM con function calling y validación de esquema.",
            "Implementa RAG sobre catálogo, precios y FAQ.",
            "Implementa creación de solicitud con validación final del usuario.",
            "Implementa handoff y su registro.",
            "Instrumenta el embudo y la auditoría de respuestas.",
            "Prueba intentos de invención de precios y conversaciones ambiguas.",
        ],
        "verify": ["php artisan test --testsuite=Chat", "Muestreo de 100 respuestas con precios verificados",
                   "Prueba de salida inválida del modelo", "Prueba de handoff con contexto"],
        "accept": ["Cero precios inventados en el muestreo.", "Solicitud creada de extremo a extremo.",
                   "Handoff con contexto completo.", "Latencia percibida &lt; 2 s con streaming."],
        "output": "Chatbot operativo, métricas y evidencia de muestreo.",
        "budget": "Máximo 30 archivos. Sin canal WhatsApp.",
    }],
    "tests": {
        "unit": ["Transiciones del flujo.", "Validación de esquema de salida.", "Cálculo de precio delegado a la API."],
        "integration": ["Solicitud creada y asignada.", "Handoff conserva historial.", "Precio mostrado coincide con API.",
                        "Sesión expirada se rechaza."],
        "stress": ["200 conversaciones simultáneas sin degradar la API.",
                   "Proveedor LLM lento: respuesta degradada clara, sin bloquear."],
        "acceptance": [
            ("Flujo completo por chat.", "Prueba de extremo a extremo"),
            ("Cero invención de precios.", "Muestreo de 100 respuestas"),
            ("Handoff con contexto.", "Prueba de transferencia"),
            ("Métricas del embudo.", "Panel con datos reales"),
            ("Privacidad y retención.", "Auditoría de datos"),
        ],
    },
    "security": [
        "Rate limit por sesión y por IP; detección de abuso.",
        "Prompt injection: instrucciones del sistema aisladas y validación de herramientas.",
        "No exponer datos de otros clientes en ninguna respuesta.",
        "Retención de transcripciones definida y consentimiento informado.",
    ],
    "observ": [
        ["Solicitudes creadas por chat", "≥ 70% de conversaciones válidas", "Embudo"],
        ["Respuestas corregidas por invención", "0", "Auditoría por muestreo"],
        ["Latencia primera respuesta", "&lt; 2 s", "SSE timing"],
        ["Costo por conversación", "Dentro de presupuesto", "Tokens por sesión"],
    ],
    "business_metrics": ["Conversaciones/día", "Tasa de conversión a solicitud", "Escalamientos", "Satisfacción"],
    "risks": [
        ["El modelo inventa datos", "Alta", "Precios incorrectos y reclamos", "RAG obligatorio + validación de cifras"],
        ["Prompt injection", "Media", "Acciones no autorizadas", "Herramientas con permisos mínimos y validación"],
        ["Costo de tokens descontrolado", "Media", "Gasto impredecible", "Límite por sesión y caché de respuestas frecuentes"],
    ],
    "dod": [
        "Flujo completo y probado.",
        "Muestreo de precios sin invenciones.",
        "Handoff operativo.",
        "Métricas y retención definidas.",
        "Guiones de conversación aprobados.",
    ],
    "artifacts": ["Orquestador y prompts", "Widget", "Suite de pruebas", "Reporte de muestreo", "Panel de métricas"],
    "nav": [["E16 · WhatsApp", "E16_Chatbot_WhatsApp_Cloud_API.html"], ["E17 · Asignación", "E17_Motor_Asignacion_Logistica.html"], ["E05 · Bandeja", "E05_Panel_Administrativo_Modulos_Operativos.html"]],
}
S.append(E15)

# ---------------------------------------------------------------------------
E16 = {
    "num": "16",
    "title": "Chatbot WhatsApp Cloud API: mismo cerebro, otro canal",
    "platform": "Transversal · IA conversacional",
    "pill": "tr",
    "repo": "2-ThimpsonExpressAPI",
    "phase": "Fase 5 · Automatización",
    "sprint": "Sprints 35–36 (semanas 69–72)",
    "criticality": "Alta · canal de mayor uso en Nicaragua",
    "owner": "Backend Senior + Especialista IA",
    "depends": ["E15", "E02", "E17"],
    "related": ["E05", "E18", "E22"],
    "kpi_primary": ("≥ 98%", "webhooks procesados con éxito"),
    "kpi_secondary": ("< 5 s", "respuesta al usuario"),
    "rule": "WhatsApp es el mismo cerebro conversacional con otro transporte. La lógica no se duplica: "
            "se comparte el orquestador y solo cambia el adaptador de canal. Un webhook perdido es un "
            "cliente perdido.",
    "exec": "En Nicaragua, WhatsApp es el canal real. La integración con WhatsApp Cloud API de Meta "
            "añade restricciones distintas a la web: ventana de 24 horas, plantillas aprobadas, "
            "webhooks que se reintentan, límites de tasa y verificación de firma. Esta etapa construye "
            "el adaptador de canal sobre el mismo orquestador de E15, con garantías de entrega, "
            "idempotencia de webhooks, cola de salida y plantillas para los mensajes que deben iniciar "
            "conversación fuera de la ventana. Incluye el registro de consentimiento y la política de "
            "opt-out, que es obligatoria y no opcional. Las funcionalidades son exactamente las mismas "
            "que el chatbot web: automatizar la toma de solicitudes, asignarlas al conductor más adecuado "
            "y permitir siempre la intervención humana.",
    "objective": "Integrar WhatsApp Cloud API con el orquestador existente, garantizando entrega, "
                 "idempotencia, plantillas aprobadas y cumplimiento de las políticas de Meta.",
    "krs": [
        "Webhook con verificación de firma y procesamiento idempotente al 100%.",
        "Cola de salida con reintentos y dead letter visible.",
        "Plantillas aprobadas para mensajes fuera de la ventana de 24 h.",
        "Mismo flujo de solicitud que la web, con paridad verificada por pruebas.",
        "Opt-out y consentimiento registrados y respetados.",
        "98% de webhooks procesados sin error en producción.",
    ],
    "in_scope": [
        "Configuración de app, número y credenciales en Meta.",
        "Webhook de recepción con verificación de firma.",
        "Adaptador de canal sobre el orquestador compartido.",
        "Envío con plantillas aprobadas y mensajes de sesión.",
        "Cola de salida con reintentos, backoff y dead letter.",
        "Gestión de ventana de 24 horas.",
        "Registro de consentimiento y opt-out.",
        "Métricas de entrega, lectura y respuesta.",
        "Respuesta automática fuera del horario de los riders de entrega con ese horario, sin crear solicitudes de entrega en motocicleta.",
    ],
    "out_scope": [
        "Lógica conversacional nueva (se comparte con E15).",
        "Campañas masivas de marketing.",
        "Otros canales (Instagram, Messenger).",
        "Atención de solicitudes de entrega en motocicleta fuera del horario de los riders; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E15", "Reutiliza", "Orquestador y prompts"],
        ["E02/E17", "Consume", "Cotización, creación de orden y asignación"],
        ["E05", "Entrega", "Conversaciones y handoff"],
        ["E22", "Cumple", "Consentimiento y datos personales"],
    ],
    "diagram": """Usuario WhatsApp --> Meta Cloud API
                          |
                    webhook (firma)
                          |
                  validar + deduplicar
                          |
                  Orquestador (E15)
                          |
                  cola de salida --> Meta API --> usuario
                          |
                  solicitud --> E17 --> conductor
                          |
              ventana 24 h --> plantilla aprobada si expiró""",
    "arch": [
        ["Webhook", "Recepción de mensajes", "Controlador + cola", "Responde 200 rápido y procesa asíncrono"],
        ["Deduplicación", "Evitar doble proceso", "wa_message_id único", "Meta reintenta: hay que tolerarlo"],
        ["Adaptador", "Traducir formato", "Canal WhatsApp", "Normaliza a mensaje interno"],
        ["Plantillas", "Mensajes fuera de ventana", "Meta Templates", "Aprobación previa y variables controladas"],
        ["Cola de salida", "Entrega confiable", "Horizon", "Reintentos con backoff y dead letter"],
        ["Consentimiento", "Cumplimiento", "Registro por número", "Opt-out inmediato y permanente hasta nuevo opt-in"],
    ],
    "decisions": [
        "<strong>Webhook responde 200 en menos de 100 ms</strong> y delega a cola: Meta reintenta si tarda.",
        "<strong>Un mensaje se procesa una sola vez</strong> por <code>wa_message_id</code>.",
        "<strong>Plantillas para iniciar conversación</strong>, texto libre solo dentro de la ventana.",
        "<strong>El orquestador es el mismo</strong>: cero duplicación de lógica de negocio.",
    ],
    "tables": [
        ["<code>chat.eventos_webhook_wa</code>", "Eventos crudos de Meta", "Único por id de mensaje"],
        ["<code>chat.plantillas_wa</code>", "Plantillas aprobadas", "Estado y versión"],
        ["<code>chat.sesiones_chat</code>", "Sesión por número", "Canal whatsapp"],
        ["<code>chat.consentimientos_wa</code>", "Consentimiento y opt-out", "Fecha, origen, estado"],
        ["<code>chat.mensajes_salientes</code>", "Cola de salida", "Estado, intentos, error"],
    ],
    "data_invariants": [
        "Un evento de Meta se procesa exactamente una vez.",
        "Un usuario con opt-out no recibe mensajes hasta un nuevo opt-in explícito.",
        "Ningún mensaje fuera de ventana se envía como texto libre.",
    ],
    "endpoints": [
        ["GET", "/api/v1/webhooks/whatsapp", "Verificación de webhook", "Token de verificación de Meta"],
        ["POST", "/api/v1/webhooks/whatsapp", "Recepción de mensajes", "Firma HMAC de Meta"],
        ["POST", "/api/v1/chat/whatsapp/send", "Envío interno (pruebas)", "Servicio autenticado"],
        ["GET", "/api/v1/admin/whatsapp/templates", "Estado de plantillas", "Permiso ai.audit"],
        ["GET", "/api/v1/admin/whatsapp/deliveries", "Entregas y errores", "Permiso ai.audit"],
    ],
    "rules": [
        ["WA-01", "Todo webhook verifica firma antes de procesar.", "Prueba con firma inválida"],
        ["WA-02", "Todo evento se deduplica por id de mensaje.", "Prueba de reentrega"],
        ["WA-03", "Fuera de la ventana de 24 h solo se usan plantillas aprobadas.", "Prueba de ventana vencida"],
        ["WA-04", "Opt-out se respeta de inmediato y se registra.", "Prueba de opt-out"],
        ["WA-05", "La cola de salida reintenta con backoff y alerta en dead letter.", "Prueba de fallo del proveedor"],
        ["WA-06", "El webhook responde 200 en menos de 100 ms.", "Medición de latencia"],
        ["WA-07", "Fuera del horario de los riders de entrega se responde con ese horario y no se crea solicitud de entrega en motocicleta.", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "Meta reenvía el mismo evento tres veces: se procesa una sola vez.",
        "El usuario escribe después de 25 horas: se envía plantilla aprobada, no texto libre.",
        "El número cambia de dispositivo: la sesión continúa por número, no por dispositivo.",
        "El proveedor devuelve error 429: la cola reintenta con backoff y no pierde el mensaje.",
        "El usuario escribe fuera del horario de los riders de entrega: se responde con plantilla de horario y no se crea pedido de entrega en motocicleta.",
    ],
    "tasks": [
        ("Configurar app de Meta, número y credenciales.", "Entorno de pruebas operativo", "1 d", "—"),
        ("Implementar verificación y recepción de webhook con firma.", "Webhook seguro", "1.5 d", "T-17.01"),
        ("Implementar deduplicación y persistencia de eventos.", "Tabla + procesamiento", "1 d", "T-17.02"),
        ("Implementar adaptador de canal sobre el orquestador.", "Paridad con web", "2 d", "T-17.03"),
        ("Implementar cola de salida con reintentos y dead letter.", "Entrega confiable", "1.5 d", "T-17.03"),
        ("Implementar plantillas y control de ventana de 24 h.", "Plantillas operativas", "1.5 d", "T-17.01"),
        ("Implementar consentimiento y opt-out.", "Cumplimiento", "1 d", "T-17.02"),
        ("Pruebas de reentrega, ventana y carga de webhooks.", "Suite + reporte", "1.5 d", "T-17.05"),
    ],
    "prompts": [{
        "id": "P-16-B",
        "name": "Integración WhatsApp Cloud API",
        "when": "etapa 16, después de E15",
        "role": "Backend Senior especializado en integraciones de mensajería.",
        "context": [
            "Orquestador de E15 ya existe: no dupliques lógica conversacional.",
            "Meta reintenta webhooks; la idempotencia es obligatoria.",
            "Ventana de 24 h y plantillas aprobadas son restricciones de la plataforma.",
        ],
        "goal": "Integrar WhatsApp con el orquestador existente con entrega confiable y cumplimiento de Meta.",
        "files": ["app/Modules/Chat/Infrastructure/Canales/Whatsapp/*", "app/Modules/Chat/Presentation/Controllers/Webhooks/WhatsappController.php", "tests/Feature/Whatsapp/*"],
        "avoid": ["Procesar el webhook de forma síncrona y lenta", "Duplicar flujo de negocio",
                  "Enviar texto libre fuera de ventana", "Ignorar opt-out"],
        "rules": [
            "Responder 200 en menos de 100 ms y procesar en cola.",
            "Deduplicar por id de mensaje de Meta.",
            "Verificar firma en cada request.",
            "Registrar consentimiento y opt-out por número.",
        ],
        "steps": [
            "Configura credenciales y verificación del webhook.",
            "Implementa la recepción con firma y deduplicación.",
            "Implementa el adaptador al orquestador compartido.",
            "Implementa la cola de salida con reintentos y dead letter.",
            "Implementa plantillas y control de ventana.",
            "Implementa consentimiento y opt-out.",
            "Prueba reentrega, ventana vencida y caída del proveedor.",
        ],
        "verify": ["php artisan test --testsuite=Whatsapp", "Prueba de triple reentrega del mismo evento",
                   "Prueba de envío fuera de ventana", "Medición de latencia del webhook"],
        "accept": ["Cero eventos duplicados.", "Webhook bajo 100 ms.", "Opt-out respetado.",
                   "Paridad funcional con el chatbot web."],
        "output": "Integración operativa y evidencia de pruebas.",
        "budget": "Máximo 20 archivos.",
    }],
    "tests": {
        "unit": ["Normalización de mensajes.", "Selección de plantilla.", "Ventana de 24 h."],
        "integration": ["Reentrega no duplica.", "Firma inválida rechazada.", "Opt-out bloquea envíos.",
                        "Cola reintenta y alerta."],
        "stress": ["1 000 webhooks por minuto sin pérdida.", "Proveedor caído 10 min: cola recupera todo."],
        "acceptance": [
            ("Webhook seguro y rápido.", "Métrica de latencia"),
            ("Entrega confiable.", "Reporte de cola y dead letter"),
            ("Plantillas y ventana.", "Prueba de mensaje fuera de ventana"),
            ("Cumplimiento de opt-out.", "Prueba de bloqueo"),
        ],
    },
    "security": [
        "Verificación de firma HMAC de Meta en cada webhook.",
        "Secretos de app en variables de entorno con rotación.",
        "Opt-out y consentimiento registrados con fecha y origen.",
        "Sin datos sensibles en logs de mensajes.",
    ],
    "observ": [
        ["Webhooks procesados", "≥ 98%", "Métrica de cola"],
        ["Latencia del webhook", "&lt; 100 ms", "Timing"],
        ["Mensajes en dead letter", "0 sostenido", "Alerta"],
        ["Tasa de entrega", "&gt; 97%", "Reporte de Meta"],
    ],
    "business_metrics": ["Conversaciones por WhatsApp", "Solicitudes creadas", "Opt-out rate"],
    "risks": [
        ["Bloqueo de número por malas prácticas", "Alta", "Pérdida total del canal", "Plantillas aprobadas + opt-out + límites"],
        ["Webhooks perdidos", "Media", "Clientes sin respuesta", "Cola + reintentos + monitoreo"],
        ["Costos por conversación", "Media", "Gasto impredecible", "Medición por sesión y límites"],
    ],
    "dod": [
        "Integración operativa con número de producción.",
        "Idempotencia y firma verificadas.",
        "Plantillas aprobadas y ventana controlada.",
        "Opt-out implementado y auditado.",
        "Métricas de entrega disponibles.",
    ],
    "artifacts": ["Integración WhatsApp", "Plantillas", "Suite de pruebas", "Runbook del canal"],
    "nav": [["E15 · Chatbot web", "E15_Chatbot_Web_IA.html"], ["E22 · Cumplimiento", "E22_Seguridad_Privacidad_Cumplimiento.html"], ["R08 · Runbooks", "R08_Runbooks_SRE.html"]],
}
S.append(E16)

# ---------------------------------------------------------------------------
E17 = {
    "num": "17",
    "title": "Motor de asignación logística: geografía, capacidad y equidad",
    "platform": "Plataforma 2 · API",
    "pill": "P2",
    "repo": "2-ThimpsonExpressAPI",
    "phase": "Fase 5 · Automatización",
    "sprint": "Sprints 36–38 (semanas 71–76)",
    "criticality": "Crítica · corazón operativo del servicio",
    "owner": "Backend Senior + Data + Operaciones",
    "depends": ["E01", "E13", "E18"],
    "related": ["E05", "E12", "E23"],
    "kpi_primary": ("< 30 s", "asignación automática de una orden"),
    "kpi_secondary": ("≥ 95%", "órdenes asignadas sin intervención"),
    "rule": "El motor asigna con reglas explícitas y explicables: distancia máxima de 3.5 km, máximo "
            "3 órdenes activas, y criterios de desempate documentados. Nunca asigna a ciegas ni oculta "
            "por qué eligió a un rider.",
    "exec": "Asignar bien es el problema más difícil del negocio: hay riders en movimiento, órdenes que "
            "aparecen en ráfaga, distancias que cambian con el tráfico y clientes esperando. Un algoritmo "
            "opaco produce desconfianza y rotación de personal. Esta etapa construye un motor con "
            "candidatos calculados por PostGIS, filtros duros de capacidad y distancia, puntuación "
            "explicable (distancia, carga, tiempo sin asignación, desempeño) y oferta con expiración. "
            "Cada decisión se registra con sus componentes para poder auditarla y mejorarla con datos "
            "reales del piloto.",
    "objective": "Construir el motor de asignación con candidatos geoespaciales, reglas de capacidad, "
                 "puntuación explicable, ofertas con expiración y reasignación automática.",
    "krs": [
        "Candidatos calculados en &lt; 100 ms con índice GiST sobre 500 riders.",
        "Reglas duras garantizadas: &lt;= 3.5 km al punto de origen y &lt;= 3 órdenes activas.",
        "Puntuación explicable con componentes registrados por asignación.",
        "Oferta con expiración de 60 s y reasignación automática.",
        "≥ 95% de órdenes asignadas sin intervención humana en el piloto.",
        "Toda asignación reversible con motivo y auditoría.",
    ],
    "in_scope": [
        "Cálculo de candidatos por distancia y zona de servicio.",
        "Filtros duros de capacidad y estado del rider.",
        "Puntuación con pesos configurables y desempate determinista.",
        "Oferta, aceptación, rechazo y expiración.",
        "Reasignación automática por rechazo, expiración o abandono.",
        "Asignación manual desde el panel con las mismas reglas (excepto forzado auditado).",
        "Registro de eventos de despacho y métricas.",
        "Contingencia si el modelo ML falla: notificar a cliente, rider y operaciones; reintentar asignación; si no hay ruta, encolar y procesar cuando haya candidato; mecanismo de contingencia casi imperceptible para el usuario final.",
        "Simulador para probar escenarios sin tocar producción.",
        "Validación del horario de los riders de entrega antes de emitir ofertas (lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00, America/Managua); los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "out_scope": [
        "Optimización de rutas con múltiples paradas (fase posterior).",
        "Predicción de tráfico en tiempo real.",
        "Cálculo de tarifas (E02).",
        "Asignación y despacho de entregas en motocicleta fuera del horario de los riders; los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E01", "Consume", "PostGIS y tablas de flota y órdenes"],
        ["E13", "Ofrece", "Ofertas al rider"],
        ["E05", "Provee", "Asignación manual y monitoreo"],
        ["E18", "Publica", "Eventos de despacho en tiempo real"],
    ],
    "diagram": """Orden creada
   |
   v
[Filtros duros] conductor activo, en turno, <=3 órdenes, distancia <=3.5 km
   |
   v
[Candidatos] ST_DWithin con índice GiST (ordenados por distancia)
   |
   v
[Puntuación] 0.5 distancia + 0.2 carga + 0.2 espera + 0.1 desempeño
   |
   v
[Oferta] al mejor candidato, expira 60 s
   |                |
 acepta          rechaza / expira
   |                |
   v                v
Asignada      siguiente candidato / alerta a operaciones""",
    "arch": [
        ["Filtro geoespacial", "Reducir candidatos", "PostGIS ST_DWithin", "Índice GiST sobre geography(Point)"],
        ["Puntuación", "Ordenar candidatos", "Servicio PHP", "Pesos en configuración, no en código"],
        ["Ofertas", "Comprometer al rider", "Tabla + cola", "Expiración con job programado"],
        ["Reasignación", "Resolver fallos", "Evento de dominio", "Máximo de intentos y alerta final"],
        ["Explicabilidad", "Auditar decisiones", "dispatch_events", "Guarda componentes del puntaje"],
        ["Simulador", "Probar escenarios", "Comando artisan", "Datos sintéticos, sin tocar producción"],
    ],
    "decisions": [
        "<strong>Distancia en línea recta con PostGIS</strong> en v1; la ruta real se evalúa post-piloto.",
        "<strong>Pesos configurables</strong> por operaciones sin desplegar código.",
        "<strong>Desempate determinista por antigüedad del rider</strong>: evita favorecer siempre al mismo.",
        "<strong>Nunca asignar fuera de regla</strong>, salvo forzado manual auditado con motivo.",
    ],
    "tables": [
        ["<code>dispatch.reglas_despacho</code>", "Pesos y umbrales", "Versionado; cambios auditados"],
        ["<code>dispatch.candidatos_despacho</code>", "Candidatos evaluados", "Guarda distancia, carga y puntaje"],
        ["<code>dispatch.ofertas_despacho</code>", "Ofertas emitidas", "Estado y expiración"],
        ["<code>dispatch.eventos_despacho</code>", "Historial de decisiones", "Inmutable"],
        ["<code>fleet.ubicaciones_conductor</code>", "Posición actual", "Vista de última posición"],
    ],
    "data_invariants": [
        "Un rider nunca tiene más de 3 órdenes activas.",
        "Una orden tiene una sola asignación activa a la vez.",
        "Toda oferta expira y su resultado se registra.",
        "El puntaje guardado permite recalcular la decisión.",
    ],
    "endpoints": [
        ["POST", "/api/v1/dispatch/orders/{id}/assign", "Asignación automática", "Servicio interno / staff"],
        ["POST", "/api/v1/dispatch/orders/{id}/force", "Forzar asignación", "Staff + motivo obligatorio"],
        ["GET", "/api/v1/dispatch/orders/{id}/candidates", "Candidatos evaluados", "Staff con permiso"],
        ["POST", "/api/v1/rider/offers/{id}/accept", "Aceptar oferta", "Rider destinatario"],
        ["POST", "/api/v1/rider/offers/{id}/reject", "Rechazar oferta", "Rider destinatario"],
        ["GET", "/api/v1/admin/dispatch/metrics", "Métricas del motor", "Permiso ops.view"],
        ["POST", "/api/v1/admin/dispatch/rules", "Actualizar pesos", "Super admin + auditoría"],
    ],
    "rules": [
        ["DSP-01", "Distancia máxima 3.5 km desde el origen de la orden.", "Prueba con rider a 3.6 km"],
        ["DSP-02", "Máximo 3 órdenes activas por rider.", "Prueba con 3 y 4"],
        ["DSP-03", "La oferta expira a los 60 s y se reasigna.", "Prueba de expiración"],
        ["DSP-04", "Toda decisión registra componentes del puntaje.", "Consulta de auditoría"],
        ["DSP-05", "El forzado manual requiere motivo y queda auditado.", "Prueba de validación"],
        ["DSP-06", "Un rider suspendido nunca recibe ofertas.", "Prueba de estado"],
        ["DSP-07", "No se emiten ofertas de entrega en motocicleta fuera del horario de los riders de entrega.", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "Sin candidatos en radio: se amplía a 5 km solo con aprobación de operaciones y queda registrado.",
        "Dos órdenes simultáneas para el mismo rider: la segunda solo si queda bajo 3 activas.",
        "Rider aceptando la oferta al mismo tiempo que expira: gana la transacción, la otra recibe conflicto.",
        "Rider con ubicación desactualizada (&gt; 5 min): se excluye o se marca para verificación.",
        "Lluvia o zona sin riders: alerta temprana a operaciones con la lista de órdenes sin candidato.",
        "Orden de entrega en motocicleta creada fuera del horario de los riders (dato legado o forzado): no se emite oferta hasta el siguiente día operativo.",
    ],
    "tasks": [
        ("Modelar reglas, candidatos, ofertas y eventos.", "Migraciones + configuración", "1.5 d", "—"),
        ("Implementar cálculo de candidatos con PostGIS.", "Consulta optimizada", "1.5 d", "T-17.01"),
        ("Implementar puntuación explicable con pesos configurables.", "Servicio de scoring", "2 d", "T-17.02"),
        ("Implementar emisión de ofertas y expiración.", "Ofertas operativas", "1.5 d", "T-17.03"),
        ("Implementar aceptación, rechazo y reasignación.", "Flujo completo", "2 d", "T-17.04"),
        ("Implementar forzado manual auditado desde el panel.", "Asignación manual", "1 d", "T-17.04"),
        ("Implementar simulador de escenarios.", "Comando + reporte", "1.5 d", "T-17.03"),
        ("Instrumentar métricas y alertas de órdenes sin candidato.", "Panel + alertas", "1 d", "T-17.05"),
        ("Pruebas de concurrencia y de rendimiento con 500 riders.", "Suite + reporte", "1.5 d", "T-17.05"),
    ],
    "prompts": [{
        "id": "P-17-B",
        "name": "Motor de asignación explicable",
        "when": "etapa 17",
        "role": "Backend Senior con experiencia en logística y datos geoespaciales.",
        "context": [
            "Reglas duras: distancia máxima 3.5 km al origen y máximo 3 órdenes activas por rider.",
            "PostGIS disponible; riders reportan ubicación cada 15 s.",
            "El panel administrativo necesita asignación manual con las mismas reglas.",
            "Contingencia si el modelo ML falla: notificar a cliente, rider y operaciones; reintentar asignación; encolar y procesar cuando haya candidato; mecanismo casi imperceptible para el usuario final.",
        ],
        "goal": "Implementar el motor con candidatos, puntuación explicable, ofertas y reasignación.",
        "files": ["app/Modules/Dispatch/Domain/*", "app/Modules/Dispatch/Presentation/Commands/DispatchSimulate.php", "tests/Feature/Dispatch/*"],
        "avoid": ["Ocultar el criterio de selección", "Asignar fuera de las reglas sin auditoría",
                  "Usar distancia sin índice geoespacial", "Bloquear riders con locks de larga duración"],
        "rules": [
            "Reglas duras siempre antes de la puntuación.",
            "Pesos configurables y versionados, no hardcodeados.",
            "Toda decisión guarda componentes y resultado.",
            "Ofertas con expiración y reasignación automática.",
        ],
        "steps": [
            "Modela reglas, candidatos, ofertas y eventos.",
            "Implementa la consulta de candidatos con ST_DWithin e índice GiST.",
            "Implementa la puntuación con pesos configurables y desempate.",
            "Implementa emisión de oferta y expiración.",
            "Implementa aceptación, rechazo y reasignación.",
            "Implementa forzado manual auditado.",
            "Construye el simulador y ejecuta escenarios.",
            "Prueba concurrencia y rendimiento con 500 riders.",
        ],
        "verify": ["php artisan test --testsuite=Dispatch", "Prueba con rider a 3.6 km (debe excluirse)",
                   "Prueba con 3 órdenes activas (debe excluirse)", "Simulación de 1 000 órdenes"],
        "accept": ["Reglas duras nunca violadas.", "Candidatos bajo 100 ms.", "≥ 95% sin intervención.",
                   "Toda asignación explicable y auditable."],
        "output": "Motor operativo, simulador y reporte de métricas.",
        "budget": "Máximo 25 archivos.",
    }],
    "tests": {
        "unit": ["Puntuación por componentes.", "Filtros duros.", "Desempate determinista."],
        "integration": ["Oferta expira y se reasigna.", "Forzado requiere motivo.", "Rider suspendido excluido.",
                        "Asignación única por orden."],
        "stress": ["500 riders y 1 000 órdenes: candidatos &lt; 100 ms, asignación &lt; 30 s.",
                   "Ráfaga de 100 órdenes en 10 s sin duplicar asignaciones."],
        "acceptance": [
            ("Reglas duras garantizadas.", "Prueba de límites"),
            ("Puntuación explicable.", "Auditoría de 50 decisiones"),
            ("Reasignación automática.", "Prueba de rechazo y expiración"),
            ("Simulador disponible.", "Reporte de simulación"),
            ("Rendimiento bajo carga.", "Reporte de estrés"),
        ],
    },
    "security": [
        "Ubicaciones de riders tratadas como dato sensible.",
        "Forzado manual restringido a roles operativos y auditado.",
        "Sin exposición de datos de contacto entre clientes y riders fuera del flujo.",
    ],
    "observ": [
        ["Tiempo de asignación", "&lt; 30 s", "Métrica de dominio"],
        ["Órdenes sin candidato", "&lt; 5%", "Alerta"],
        ["Ofertas expiradas", "Visible", "Reporte"],
        ["Violaciones de regla", "0", "Auditoría"],
    ],
    "business_metrics": ["Órdenes asignadas automáticamente", "Tiempo medio de aceptación", "Entregas por rider/hora"],
    "risks": [
        ["Reglas violadas por bug", "Alta", "Sobrecarga de riders y entregas tardías", "Pruebas de límites en CI + auditoría"],
        ["Ubicaciones desactualizadas", "Media", "Asignaciones imposibles", "Umbral de frescura y exclusión"],
        ["Concentración de carga", "Media", "Rotación de personal", "Equidad en la puntuación y monitoreo"],
    ],
    "dod": [
        "Motor con reglas duras verificadas.",
        "Puntuación explicable y auditable.",
        "Reasignación y forzado operativos.",
        "Simulador y métricas disponibles.",
        "Parámetros aprobados por operaciones.",
    ],
    "artifacts": ["Motor de despacho", "Simulador", "Suite de pruebas", "Reporte de simulación", "Manual de parámetros"],
    "nav": [["E05 · Consola operativa", "E05_Panel_Administrativo_Modulos_Operativos.html"], ["E13 · App Conductor", "E13_App_Conductor_React_Native.html"], ["E18 · Tiempo real", "E18_Tiempo_Real_Colas_Notificaciones.html"]],
}
S.append(E17)
