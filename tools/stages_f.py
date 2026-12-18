"""
stages_f.py - Datos de las etapas E18 a E20.
Tiempo real, planes/suscripciones y QA/testing.
"""

S = []

# ---------------------------------------------------------------------------
E18 = {
    "num": "18",
    "title": "Tiempo real, colas y notificaciones",
    "platform": "Transversal",
    "pill": "tr",
    "repo": "2-ThimpsonExpressAPI",
    "phase": "Fase 5 · Automatización",
    "sprint": "Sprints 38–39 (semanas 75–78)",
    "criticality": "Alta · sin tiempo real no hay seguimiento",
    "owner": "Backend Senior + SRE",
    "depends": ["E02", "E03"],
    "related": ["E12", "E13", "E17", "E19"],
    "kpi_primary": ("< 2 s", "propagación de evento a cliente"),
    "kpi_secondary": ("99.9%", "disponibilidad del WebSocket"),
    "rule": "El tiempo real es una vista, no la fuente de verdad. Si el WebSocket cae, el sistema "
            "sigue operando y el cliente se resincroniza por polling. Ninguna decisión de negocio "
            "depende de que un evento llegue.",
    "exec": "El seguimiento en vivo y el despacho dependen de que los cambios de estado lleguen rápido "
            "a todos los actores. Pero hacer del WebSocket el centro del sistema es un error que produce "
            "pérdida de datos cuando la red falla. Esta etapa construye la capa de eventos: un outbox "
            "transaccional que publica a Redis, un broker de WebSocket (Laravel Reverb) con canales "
            "privados por tenant y por orden, colas de trabajo con Horizon y un sistema de notificaciones "
            "multicanal (push, correo, WhatsApp, SMS) con preferencias del usuario y reintentos.",
    "objective": "Construir la capa de eventos, mensajería en tiempo real y notificaciones multicanal "
                 "con garantía de entrega y degradación elegante.",
    "krs": [
        "Eventos publicados en menos de 2 s a todos los suscriptores.",
        "Degradación elegante: caída del WebSocket no detiene operaciones ni pierde eventos.",
        "Notificaciones con reintentos, dead letter y trazabilidad por envío.",
        "Preferencias de usuario por canal y por tipo de evento.",
        "Colas con prioridad, reintentos y monitoreo de profundidad.",
        "Disponibilidad del WebSocket ≥ 99.9% mensual.",
    ],
    "in_scope": [
        "Outbox transaccional y publicador a Redis.",
        "Laravel Reverb con canales privados por tenant, orden y rider.",
        "Autorización de canales y reconexión automática.",
        "Sistema de notificaciones con plantillas y proveedores.",
        "Push, correo, WhatsApp y SMS con preferencias.",
        "Horizon con colas por dominio y prioridad.",
        "Reintentos con backoff exponencial y dead letter.",
        "Métricas de entrega y monitoreo.",
    ],
    "out_scope": [
        "Lógica de negocio de los eventos (cada etapa la define).",
        "Campañas masivas de marketing.",
        "Videollamadas o voz.",
    ],
    "interfaces": [
        ["E02", "Consume", "Eventos de dominio"],
        ["E12/E13/E14", "Provee", "WebSocket y push"],
        ["E15/E16", "Provee", "Notificaciones de escalamiento"],
        ["E17", "Publica", "Eventos de despacho"],
    ],
    "diagram": """Transacción de negocio
        |
        +--> eventos_salida (misma transacción)
        |
        v
Publicador (worker) --> Redis --> Reverb --> clientes suscritos
        |
        +--> Horizon (colas por dominio)
        |
        +--> Notificaciones multicanal --> proveedores --> usuario
        |
        Si WebSocket cae: el cliente hace polling y se resincroniza""",
    "arch": [
        ["Outbox", "Publicación confiable", "Tabla + worker", "Un evento se publica una sola vez tras commit"],
        ["Reverb", "WebSocket autoalojado", "Laravel Reverb", "Canales privados y presencia"],
        ["Horizon", "Colas y workers", "Redis + Horizon", "Supervisión, pausa y métricas"],
        ["Notificaciones", "Envío multicanal", "Laravel Notifications", "Canal por preferencia del usuario"],
        ["Plantillas", "Mensajes consistentes", "Blade/Markdown", "Aprobadas y versionadas"],
        ["Preferencias", "Control del usuario", "Tabla de preferencias", "Opt-in por canal"],
    ],
    "decisions": [
        "<strong>Outbox transaccional obligatorio</strong> para eventos que afectan negocio.",
        "<strong>Reverb autoalojado</strong> para control total y costo predecible.",
        "<strong>Notificaciones asíncronas</strong>: nunca bloquean el request que las dispara.",
        "<strong>Preferencias por usuario y por tipo de evento</strong>, con defaults sensatos.",
    ],
    "tables": [
        ["<code>core.eventos_salida</code>", "Eventos pendientes", "Particionada; índice parcial"],
        ["<code>notifications.notificaciones</code>", "Notificaciones generadas", "Estado, canal, intentos"],
        ["<code>notifications.preferencias_notificacion</code>", "Preferencias", "Por usuario y tipo"],
        ["<code>notifications.tokens_push</code>", "Tokens de dispositivo", "Plataforma y limpieza"],
        ["<code>notifications.entregas_notificacion</code>", "Intentos de envío", "Proveedor, código, latencia"],
        ["<code>core.suscripciones_canal</code>", "Suscripciones a canales", "Autorización"],
    ],
    "data_invariants": [
        "Un evento de negocio se publica al menos una vez y el consumidor es idempotente.",
        "Una notificación no se pierde por fallo de un proveedor: se reintenta o va a dead letter.",
        "Un usuario no recibe un canal que no autorizó.",
    ],
    "endpoints": [
        ["GET", "/api/v1/broadcasting/auth", "Autorización de canal", "Autenticado"],
        ["GET", "/api/v1/me/notification-preferences", "Preferencias", "Autenticado"],
        ["PUT", "/api/v1/me/notification-preferences", "Actualizar preferencias", "Autenticado"],
        ["POST", "/api/v1/devices", "Registrar push token", "Autenticado"],
        ["GET", "/api/v1/admin/notifications/metrics", "Métricas de entrega", "Permiso ops.view"],
        ["POST", "/api/v1/admin/notifications/replay", "Reenviar notificación", "Permiso ops.manage"],
    ],
    "rules": [
        ["RT-01", "Toda publicación de evento ocurre tras el commit.", "Prueba de rollback"],
        ["RT-02", "Un consumidor idempotente procesa el mismo evento varias veces sin efecto.", "Prueba de duplicado"],
        ["RT-03", "La caída del WebSocket no detiene la operación ni pierde eventos.", "Prueba de caída"],
        ["RT-04", "Las notificaciones respetan preferencias del usuario.", "Prueba por canal"],
        ["RT-05", "Dead letter revisado al menos una vez al día.", "Procedimiento operativo"],
        ["RT-06", "Las colas tienen profundidad monitoreada y alerta.", "Dashboard de Horizon"],
    ],
    "edge": [
        "Cliente en túnel sin señal: al volver, el polling resincroniza sin intervención.",
        "Proveedor de push caído: se reintenta y se usa correo como canal alterno.",
        "Tormenta de eventos: las colas absorben la ráfaga sin perder mensajes.",
        "Usuario cambia preferencias a mitad de una entrega: se aplican al siguiente envío.",
    ],
    "tasks": [
        ("Implementar outbox transaccional y publicador.", "Outbox operativo", "1.5 d", "—"),
        ("Configurar Reverb y canales privados por tenant/orden/rider.", "WebSocket funcional", "2 d", "T-18.01"),
        ("Implementar autorización de canales y reconexión.", "Auth de canales", "1 d", "T-18.02"),
        ("Implementar sistema de notificaciones con plantillas.", "Notificaciones", "2 d", "T-18.02"),
        ("Integrar push, correo, WhatsApp y SMS.", "Canales operativos", "2 d", "T-18.04"),
        ("Implementar preferencias y opt-out.", "Preferencias", "1 d", "T-18.04"),
        ("Configurar Horizon, colas por dominio y prioridades.", "Colas operativas", "1.5 d", "T-18.01"),
        ("Implementar dead letter y reenvío manual.", "DLQ operativa", "1 d", "T-18.06"),
        ("Pruebas de caída, carga y entrega multicanal.", "Suite + reporte", "2 d", "T-18.06"),
    ],
    "prompts": [{
        "id": "P-18-B",
        "name": "Tiempo real y notificaciones resilientes",
        "when": "etapa 18",
        "role": "Backend Senior SRE con experiencia en sistemas event-driven.",
        "context": [
            "El WebSocket es una vista, no la fuente de verdad.",
            "Proveedores: FCM para push, SMTP para correo, WhatsApp Cloud API, SMS como respaldo.",
            "Las colas deben sobrevivir ráfagas y caídas parciales.",
        ],
        "goal": "Implementar outbox, Reverb, Horizon y notificaciones multicanal con degradación elegante.",
        "files": ["app/Modules/Notifications/Domain/Eventos/*", "app/Modules/Notifications/Infrastructure/Broadcasting/*", "config/broadcasting.php", "tests/Feature/Realtime/*"],
        "avoid": ["Publicar eventos dentro de la transacción", "Depender del WebSocket para decisiones",
                  "Bloquear el request con envío de notificación", "Ignorar preferencias del usuario"],
        "rules": [
            "Outbox transaccional: publicar solo tras commit.",
            "Consumidores idempotentes.",
            "Notificaciones en cola con reintentos y dead letter.",
            "Preferencias respetadas por canal y tipo.",
        ],
        "steps": [
            "Implementa el outbox y el publicador.",
            "Configura Reverb y canales privados con autorización.",
            "Implementa notificaciones con plantillas y proveedores.",
            "Integra push, correo, WhatsApp y SMS con preferencias.",
            "Configura Horizon con prioridades y monitoreo.",
            "Implementa dead letter y reenvío manual.",
            "Prueba caída del WebSocket y ráfaga de eventos.",
        ],
        "verify": ["php artisan test --testsuite=Realtime", "Prueba de caída de Reverb con resincronización",
                   "Prueba de 10 000 eventos en 60 s", "Verificación de preferencias por canal"],
        "accept": ["Eventos bajo 2 s.", "Cero eventos perdidos en la prueba de caída.",
                   "Dead letter vacío al final de la prueba.", "Preferencias respetadas."],
        "output": "Capa de eventos y notificaciones con evidencia.",
        "budget": "Máximo 30 archivos.",
    }],
    "tests": {
        "unit": ["Autorización de canales.", "Preferencias por defecto.", "Selección de canal."],
        "integration": ["Evento publicado tras commit, no antes.", "Reconexión resincroniza.",
                        "Notificación respeta preferencias.", "Dead letter captura fallos."],
        "stress": ["10 000 eventos en 60 s sin pérdida.", "Caída de Reverb de 5 min con recuperación completa."],
        "acceptance": [
            ("Propagación bajo 2 s.", "Medición con suscriptor real"),
            ("Degradación elegante.", "Prueba de caída"),
            ("Entrega multicanal.", "Prueba por canal"),
            ("Colas monitoreadas.", "Dashboard de Horizon"),
        ],
    },
    "security": [
        "Canales privados con autorización por tenant y por recurso.",
        "Webhooks de proveedores verificados por firma.",
        "Sin datos personales en payloads de WebSocket más allá de lo necesario.",
        "Rate limit en canales de presencia.",
    ],
    "observ": [
        ["Latencia de propagación", "&lt; 2 s", "Métrica de evento"],
        ["Disponibilidad de Reverb", "≥ 99.9%", "Uptime"],
        ["Profundidad de cola", "Alerta &gt; 1 000", "Horizon"],
        ["Entrega por canal", "&gt; 97%", "Reporte por proveedor"],
    ],
    "business_metrics": ["Notificaciones enviadas", "Tasa de apertura", "Tiempo de respuesta del cliente"],
    "risks": [
        ["WebSocket como fuente de verdad", "Alta", "Pérdida de datos en caídas", "Outbox + polling de respaldo"],
        ["Tormenta de eventos", "Media", "Colas saturadas", "Prioridades + rate limit + backpressure"],
        ["Costo de proveedores", "Media", "Gasto impredecible", "Medición por canal y límites"],
    ],
    "dod": [
        "Eventos y notificaciones operativos.",
        "Degradación elegante verificada.",
        "Preferencias y opt-out funcionando.",
        "Colas y dead letter monitoreados.",
        "Runbook de caída de Reverb publicado.",
    ],
    "artifacts": ["Capa de eventos", "Configuración de colas", "Runbook", "Suite de pruebas", "Reporte de carga"],
    "nav": [["E17 · Asignación", "E17_Motor_Asignacion_Logistica.html"], ["E19 · Planes", "E19_Planes_Suscripciones_Facturacion.html"], ["R08 · Runbooks", "R08_Runbooks_SRE.html"]],
}
S.append(E18)

# ---------------------------------------------------------------------------
E19 = {
    "num": "19",
    "title": "Planes, suscripciones y facturación",
    "platform": "Transversal · Monetización",
    "pill": "tr",
    "repo": "2-ThimpsonExpressAPI + 8-ThimpsonExpressPanelNegocios",
    "phase": "Fase 6 · Monetización",
    "sprint": "Sprints 40–42 (semanas 79–84)",
    "criticality": "Crítica · aquí se cobra",
    "owner": "Backend Senior + Finanzas",
    "depends": ["E06", "E09", "E18"],
    "related": ["E04", "E22"],
    "kpi_primary": ("100%", "conciliación de facturación mensual"),
    "kpi_secondary": ("0", "cobros duplicados"),
    "rule": "El dinero se contabiliza en centavos, se cobra una sola vez y se concilia cada mes. "
            "Un cobro duplicado o una factura incorrecta destruye más confianza que una función faltante.",
    "exec": "La monetización del ecosistema tiene dos fuentes: comisiones del marketplace y "
            "suscripciones de negocios a planes con funciones avanzadas. Esta etapa construye el ciclo "
            "completo: planes con límites, suscripciones con upgrade/downgrade y prorrateo, generación "
            "de facturas, cobro con pasarela y conciliación. Como no existe pasarela única dominante en "
            "Nicaragua, se diseña con un adaptador de pagos para soportar varios proveedores y se "
            "documenta la selección. Se incluye el manejo de impuestos según la normativa local y la "
            "emisión de comprobantes que el contador del negocio pueda usar.",
    "objective": "Construir planes, suscripciones, facturación, cobro y conciliación con dinero en "
                 "centavos, idempotencia y soporte a múltiples proveedores de pago.",
    "krs": [
        "100% de cobros conciliados con la base al cierre del mes.",
        "Cero cobros duplicados verificado por pruebas de idempotencia.",
        "Upgrade/downgrade con prorrateo correcto.",
        "Facturas con serie, correlativo y totales en centavos.",
        "Límites de plan aplicados automáticamente y comunicados al negocio.",
        "Adaptador de pago que permite cambiar de proveedor sin tocar negocio.",
    ],
    "in_scope": [
        "Catálogo de planes Free, Pro, Premium y Gold con features y límites.",
        "Suscripciones con ciclo de facturación, upgrade, downgrade y cancelación.",
        "Prorrateo por cambio de plan a mitad de ciclo.",
        "Generación de facturas con líneas y totales.",
        "Cobro con pasarela, webhooks idempotentes y reintentos.",
        "Adaptador de proveedor de pago (selección documentada).",
        "Comisiones del marketplace vinculadas a cada pedido.",
        "Impuestos y comprobantes según normativa local.",
        "Panel de facturación para negocios y para el administrador.",
        "Conciliación mensual automatizada.",
    ],
    "out_scope": [
        "Contabilidad formal y declaraciones fiscales (fase posterior).",
        "Factura electrónica ante la DGI (se evalúa en E22).",
        "Pasarelas internacionales no disponibles en Nicaragua.",
    ],
    "interfaces": [
        ["E06/E07/E14", "Consume", "Límites por plan"],
        ["E09", "Consume", "Comisiones por pedido"],
        ["E18", "Consume", "Notificaciones de cobro y vencimiento"],
        ["E04", "Provee", "Panel de facturación administrativa"],
    ],
    "diagram": """Plan elegido --> suscripción --> ciclo de facturación
        |
        +--> upgrade/downgrade --> prorrateo
        |
        v
Factura con líneas (suscripción + comisiones + impuestos)
        |
        v
Cobro (adaptador de pago) --> webhook idempotente
        |
        +--> pago aprobado --> activar/renovar
        +--> pago fallido --> reintentos --> suspensión gradual
        |
        v
Conciliación mensual --> reporte""",
    "arch": [
        ["Planes", "Catálogo de features", "Tabla + configuración", "Límites en datos, no en código"],
        ["Suscripciones", "Ciclo de vida", "State machine", "Prorrateo y downgrade programado"],
        ["Facturación", "Documentos fiscales", "Servicio de facturación", "Serie y correlativo por tenant"],
        ["Pagos", "Adaptador", "Interface + proveedor", "Cambio de proveedor sin tocar negocio"],
        ["Comisiones", "Vinculadas a pedido", "Registro al confirmar", "Se ajustan con devoluciones"],
        ["Conciliación", "Verificación mensual", "Job + reporte", "Diferencia cero o incidente"],
    ],
    "decisions": [
        "<strong>Dinero en centavos (bigint)</strong> en toda la cadena.",
        "<strong>Idempotencia por referencia externa</strong> en cobros y webhooks.",
        "<strong>Downgrade programado al fin del ciclo</strong>, no inmediato, para no perder valor pagado.",
        "<strong>Adaptador de pago</strong> para soportar proveedores locales (BAC, Banpro, Payway) y evaluar Stripe si se habilita.",
        "<strong>Comisión se registra al confirmar el pedido</strong>, se ajusta con devoluciones.",
    ],
    "tables": [
        ["<code>billing.planes</code>", "Planes", "Free, Pro, Premium, Gold"],
        ["<code>billing.caracteristicas_plan</code>", "Features y límites", "Límite numérico o booleano"],
        ["<code>billing.suscripciones</code>", "Suscripciones", "Estado, ciclo, fechas"],
        ["<code>billing.facturas</code>", "Facturas", "Serie + correlativo, totales"],
        ["<code>billing.lineas_factura</code>", "Líneas", "Cantidad, precio, impuesto"],
        ["<code>billing.pagos</code>", "Cobros", "Proveedor, referencia, estado"],
        ["<code>billing.metodos_pago</code>", "Métodos guardados", "Token del proveedor, no datos crudos"],
        ["<code>billing.comisiones</code>", "Comisiones", "Por pedido y por plan"],
        ["<code>billing.liquidaciones_negocio</code>", "Liquidación del negocio", "Comisiones por período"],
        ["<code>fleet.liquidaciones_conductor</code>", "Liquidación del conductor", "Cierre de caja, umbral 3.000 C$"],
        ["<code>fleet.tasas_depreciacion_medio</code>", "Tasas de depreciación", "Por tipo de medio; revisión trimestral"],
        ["<code>billing.tasas_cambio</code>", "Tasa de cambio USD/NIO", "Modo dinámico diario o fijo por superadmin"],
        ["<code>billing.tasas_impuesto</code>", "Impuestos", "Por tipo y jurisdicción"],
    ],
    "data_invariants": [
        "La suma de líneas más impuestos equivale al total de la factura.",
        "Un cobro se aplica una sola vez por referencia externa.",
        "Una suscripción cancelada no se cobra en el siguiente ciclo.",
        "Los límites del plan se aplican en el servidor, no en la interfaz.",
    ],
    "endpoints": [
        ["GET", "/api/v1/billing/plans", "Planes disponibles", "Pública"],
        ["GET", "/api/v1/business/subscription", "Suscripción actual", "Negocio autenticado"],
        ["POST", "/api/v1/business/subscription/upgrade", "Upgrade de plan", "Propietario"],
        ["POST", "/api/v1/business/subscription/cancel", "Cancelación", "Propietario"],
        ["GET", "/api/v1/business/invoices", "Facturas del negocio", "Negocio autenticado"],
        ["POST", "/api/v1/webhooks/payments/{provider}", "Webhook de pago", "Firma verificada"],
        ["GET", "/api/v1/admin/billing/overview", "Ingresos y cobros", "Permiso billing.view"],
        ["GET", "/api/v1/admin/billing/reconciliation", "Conciliación", "Permiso billing.audit"],
    ],
    "rules": [
        ["BILL-01", "Todo monto se maneja en centavos.", "Revisión de código y esquema"],
        ["BILL-02", "Todo cobro es idempotente por referencia externa.", "Prueba de webhook duplicado"],
        ["BILL-03", "Upgrade aplica prorrateo; downgrade se programa al fin del ciclo.", "Prueba de cálculo"],
        ["BILL-04", "Un plan Free no se cobra ni genera factura.", "Prueba de flujo"],
        ["BILL-05", "Comisión se registra al confirmar y se ajusta con devolución.", "Conciliación"],
        ["BILL-06", "Límites de plan aplicados en servidor con mensaje claro.", "Prueba por plan"],
    ],
    "edge": [
        "Pago fallido al renovar: reintentos programados y suspensión gradual, no inmediata.",
        "Cambio de plan dos veces en el mismo día: se usa el último, sin cobros duplicados.",
        "Devolución parcial de un pedido con comisión: se recalcula la comisión.",
        "Negocio cancela y vuelve a suscribirse: historial conservado, nuevo ciclo.",
    ],
    "tasks": [
        ("Modelar planes, features y límites.", "Catálogo de planes", "1 d", "—"),
        ("Implementar suscripciones con estados y ciclo.", "Suscripciones", "2 d", "T-19.01"),
        ("Implementar upgrade con prorrateo y downgrade programado.", "Cambios de plan", "2 d", "T-19.02"),
        ("Implementar generación de facturas con líneas e impuestos.", "Facturación", "2 d", "T-19.03"),
        ("Implementar adaptador de pago y webhook idempotente.", "Pagos", "2.5 d", "T-19.04"),
        ("Implementar reintentos, suspensión gradual y reactivación.", "Dunning", "1.5 d", "T-19.05"),
        ("Implementar registro y ajuste de comisiones.", "Comisiones", "1.5 d", "T-19.05"),
        ("Implementar panel de facturación para negocio y admin.", "Vistas", "2 d", "T-19.03"),
        ("Implementar conciliación mensual automatizada.", "Job + reporte", "1.5 d", "T-19.07"),
        ("Pruebas de dinero, idempotencia y prorrateo.", "Suite + reporte", "2 d", "T-19.08"),
    ],
    "prompts": [{
        "id": "P-19-B",
        "name": "Planes, suscripciones y facturación",
        "when": "etapa 19",
        "role": "Backend Senior con experiencia en billing y pagos.",
        "context": [
            "Planes: Free, Pro, Premium, Gold con funciones crecientes.",
            "Nicaragua: pasarelas locales (BAC Credomatic, Banpro, Payway); Stripe no disponible.",
            "Moneda: NIO; dinero en centavos.",
            "Tasa de cambio USD/NIO: modo dinámico (consulta diaria a las 00:00) o fijo por superadmin; se guarda en billing.tasas_cambio y en cada liquidación.",
        ],
        "goal": "Implementar planes, suscripciones, facturación, cobro y conciliación con idempotencia.",
        "files": ["app/Modules/Billing/Domain/*", "app/Modules/Billing/Infrastructure/Pagos/*", "tests/Feature/Billing/*"],
        "avoid": ["Manejar dinero en punto flotante", "Cobrar sin factura", "Duplicar cobros",
                  "Acoplar el negocio a un proveedor de pago"],
        "rules": [
            "Dinero en centavos (bigint) en toda la cadena.",
            "Cobros idempotentes por referencia externa.",
            "Upgrade con prorrateo; downgrade programado.",
            "Comisión al confirmar, ajuste con devolución.",
        ],
        "steps": [
            "Modela planes y features con límites.",
            "Implementa suscripciones y cambios de plan.",
            "Implementa facturación con líneas e impuestos.",
            "Implementa adaptador de pago y webhook.",
            "Implementa dunning y reactivación.",
            "Implementa comisiones y conciliación.",
            "Implementa paneles de facturación.",
            "Prueba dinero, idempotencia y prorrateo.",
        ],
        "verify": ["php artisan test --testsuite=Billing", "Prueba de webhook duplicado",
                   "Prueba de prorrateo con cambio a mitad de ciclo", "Conciliación con diferencia cero"],
        "accept": ["Cero cobros duplicados.", "Conciliación con diferencia cero.",
                   "Límites por plan aplicados.", "Adaptador permite cambio de proveedor."],
        "output": "Módulo de monetización y evidencia de conciliación.",
        "budget": "Máximo 35 archivos.",
    }],
    "tests": {
        "unit": ["Prorrateo.", "Cálculo de impuestos.", "Límites por plan."],
        "integration": ["Webhook duplicado no duplica cobro.", "Upgrade aplica prorrateo.",
                        "Downgrade se programa.", "Comisión se ajusta con devolución."],
        "stress": ["1 000 webhooks de pago en 60 s sin duplicados.",
                   "Cierre de mes con 5 000 negocios en menos de 10 min."],
        "acceptance": [
            ("Conciliación mensual con diferencia cero.", "Reporte de conciliación"),
            ("Cero cobros duplicados.", "Prueba de idempotencia"),
            ("Upgrade/downgrade correctos.", "Prueba de prorrateo"),
            ("Facturas completas.", "Verificación de formato"),
            ("Límites por plan.", "Prueba por plan"),
        ],
    },
    "security": [
        "No se almacenan datos de tarjeta; solo tokens del proveedor.",
        "Webhooks verificados por firma y ventana de tiempo.",
        "Acceso a facturación restringido por rol y por negocio.",
        "Auditoría de cambios de plan y de cobros manuales.",
    ],
    "observ": [
        ["Cobros duplicados", "0", "Consulta de integridad"],
        ["Diferencia de conciliación", "0", "Reporte mensual"],
        ["Tasa de pago exitoso", "≥ 95%", "Métrica por proveedor"],
        ["Facturas emitidas", "Tendencia", "Reporte"],
    ],
    "business_metrics": ["MRR", "Churn", "Comisiones generadas", "Upgrade rate"],
    "risks": [
        ["Cobro duplicado", "Alta", "Pérdida de confianza y disputas", "Idempotencia + reconciliación"],
        ["Factura incorrecta", "Alta", "Problemas contables del cliente", "Pruebas de dinero + conciliación"],
        ["Proveedor caído", "Media", "No se puede cobrar", "Reintentos + método alterno"],
        ["Prorrateo erróneo", "Media", "Ingresos o cobros incorrectos", "Pruebas de cálculo + auditoría"],
    ],
    "dod": [
        "Planes y límites operativos.",
        "Suscripciones y facturación probadas.",
        "Cobros idempotentes verificados.",
        "Conciliación con diferencia cero.",
        "Panel de facturación para negocio y admin.",
    ],
    "artifacts": ["Módulo de billing", "Adaptador de pagos", "Suite de pruebas", "Reporte de conciliación", "Manual de facturación"],
    "nav": [["E20 · QA", "E20_QA_Testing_Estrés.html"], ["E22 · Cumplimiento", "E22_Seguridad_Privacidad_Cumplimiento.html"], ["E04 · Panel admin", "E04_Panel_Administrativo_Laravel.html"]],
}
S.append(E19)

# ---------------------------------------------------------------------------
E20 = {
    "num": "20",
    "title": "QA, testing y pruebas de estrés",
    "platform": "Transversal",
    "pill": "tr",
    "repo": "Todos los repos",
    "phase": "Fase 6 · Calidad",
    "sprint": "Sprints 42–44 (semanas 83–88)",
    "criticality": "Crítica · puerta de salida a producción",
    "owner": "QA Lead + Tech Lead",
    "depends": ["E02", "E04", "E09", "E10", "E17"],
    "related": ["E21", "E23"],
    "kpi_primary": ("≥ 85%", "cobertura global"),
    "kpi_secondary": ("≥ 90%", "cobertura en lógica financiera y datos"),
    "rule": "La calidad no se agrega al final: se construye en paralelo con el código. Pero sin una "
            "puerta de salida explícita, el código que se acumula no se puede desplegar con confianza. "
            "Esta etapa define la puerta y la deja automatizada.",
    "exec": "El proyecto exige pruebas en paralelo desde el primer commit, pero cada equipo puede "
            "interpretar 'probado' de forma distinta. Esta etapa unifica: define la pirámide, las "
            "herramientas por stack, las métricas de calidad, el gate de cobertura, las pruebas de "
            "concurrencia obligatorias y las pruebas de estrés con umbrales medidos. El resultado es "
            "un pipeline que bloquea el merge si no se cumple y un reporte de calidad que se publica "
            "en cada release.",
    "objective": "Definir y automatizar la puerta de calidad del ecosistema: pirámide de pruebas, "
                 "cobertura, concurrencia, estrés, análisis estático y reportes por release.",
    "krs": [
        "Cobertura global ≥ 85% y ≥ 90% en lógica financiera y acceso a datos.",
        "Cero fallos en pruebas de concurrencia de pujas, asignación, pagos y stock.",
        "Análisis estático sin errores en los 8 repos (PHPStan nivel 8, ESLint estricto).",
        "Suite completa ejecutada en CI en menos de 15 minutos.",
        "Pruebas de estrés con umbrales medidos y reportados, no estimados.",
        "Reporte de calidad publicado en cada release.",
    ],
    "in_scope": [
        "Pirámide de pruebas y política por tipo de código.",
        "PHPUnit para backend, Jest para RN y web, Playwright para E2E.",
        "PHPStan nivel 8, ESLint estricto, TypeScript strict.",
        "Gate de cobertura en CI.",
        "Pruebas de concurrencia para pujas, asignación, pagos y stock.",
        "Pruebas de estrés con k6 o Artillery y umbrales.",
        "Auditoría de dependencias (npm audit, composer audit, Snyk).",
        "Reporte de calidad por release.",
    ],
    "out_scope": [
        "Pruebas de seguridad ofensiva avanzada (E22).",
        "Chaos engineering en producción (fase posterior).",
        "Pruebas de rendimiento de UI detalladas (se miden en cada etapa).",
    ],
    "interfaces": [
        ["E02–E19", "Verifica", "Toda la funcionalidad implementada"],
        ["E21", "Ejecuta", "Pipeline de CI/CD"],
        ["E23", "Provee", "Reporte para el piloto"],
    ],
    "diagram": """Código (PR) --> análisis estático --> pruebas unitarias --> integración --> cobertura
        |
        +--> pruebas de concurrencia --> pruebas de estrés (noche)
        |
        +--> auditoría de dependencias
        |
        +--> gate: merge solo si todo pasa y cobertura >= umbral
        |
        +--> reporte de calidad por release""",
    "arch": [
        ["PHPUnit", "Pruebas de backend", "PHPUnit 11", "Suites separadas por dominio"],
        ["Jest", "Pruebas de JS/TS", "Jest + Testing Library", "Componentes y hooks"],
        ["Playwright", "E2E", "Playwright", "Flujos críticos de dinero y estado"],
        ["PHPStan", "Análisis estático", "Nivel 8", "Sin errores ni warnings"],
        ["ESLint", "Análisis estático JS", "Config estricta", "Sin any implícito"],
        ["k6", "Estrés", "k6", "Umbrales por endpoint"],
        ["Snyk", "Dependencias", "Snyk + npm/composer audit", "Sin vulnerabilidades críticas"],
    ],
    "decisions": [
        "<strong>Pruebas contra PostgreSQL real</strong> en integración; sin mocks de base de datos.",
        "<strong>Cobertura como piso, no como meta</strong>: 85% global, 90% en dinero y datos.",
        "<strong>Pruebas de concurrencia obligatorias</strong> en pujas, asignación, pagos y stock.",
        "<strong>Estrés nocturno</strong> para no bloquear el desarrollo diario.",
    ],
    "tables": [
        ["<code>qa.ejecuciones_prueba</code>", "Ejecuciones de prueba", "Commit, resultado, duración"],
        ["<code>qa.instantaneas_cobertura</code>", "Cobertura por módulo", "Por release"],
        ["<code>qa.reportes_estres</code>", "Resultados de estrés", "Umbral y medición"],
        ["<code>qa.registro_defectos</code>", "Defectos y regresiones", "ID, severidad, estado"],
    ],
    "data_invariants": [
        "Toda regresión deja una prueba que falla sin la corrección.",
        "Toda prueba de estrés declara usuarios, duración y umbral.",
        "Ningún merge se fusiona con pruebas rojas.",
    ],
    "endpoints": [
        ["—", "—", "Esta etapa no expone endpoints de negocio.", "—"],
        ["CI", "Pipeline", "GitHub Actions por repositorio", "Gate de cobertura y análisis estático"],
    ],
    "rules": [
        ["QA-01", "Ningún merge con pruebas rojas o cobertura bajo umbral.", "Regla de rama protegida"],
        ["QA-02", "Toda corrección de bug deja una prueba de regresión.", "Revisión de PR"],
        ["QA-03", "Toda prueba de estrés declara usuarios, duración y umbral.", "Revisión de prueba"],
        ["QA-04", "Análisis estático sin errores en los 8 repos.", "Gate de CI"],
        ["QA-05", "Auditoría de dependencias sin vulnerabilidades críticas.", "Gate de CI"],
        ["QA-06", "Reporte de calidad publicado en cada release.", "Pipeline de release"],
    ],
    "edge": [
        "Una prueba inestable (flaky) se trata como fallo: se arregla o se elimina con justificación.",
        "Un umbral de estrés no alcanzado bloquea el release hasta investigación.",
        "Una dependencia con vulnerabilidad crítica se actualiza o se justifica por escrito.",
    ],
    "tasks": [
        ("Definir la pirámide y la política por tipo de código.", "Documento de QA", "1 d", "—"),
        ("Configurar PHPUnit, Jest y Playwright en los repos.", "Herramientas operativas", "2 d", "T-20.01"),
        ("Configurar PHPStan nivel 8 y ESLint estricto.", "Análisis estático", "1 d", "T-20.01"),
        ("Implementar gate de cobertura en CI.", "Pipeline con umbral", "1.5 d", "T-20.03"),
        ("Escribir pruebas de concurrencia para pujas, asignación, pagos y stock.", "Suites de concurrencia", "3 d", "T-20.01"),
        ("Diseñar y ejecutar pruebas de estrés con k6.", "Reportes de estrés", "2.5 d", "T-20.05"),
        ("Configurar auditoría de dependencias en CI.", "Escaneo automático", "1 d", "T-20.03"),
        ("Publicar reporte de calidad por release.", "Plantilla de reporte", "1 d", "T-20.06"),
        ("Capacitar al equipo en la política de QA.", "Sesión + guía", "0.5 d", "T-20.07"),
    ],
    "prompts": [{
        "id": "P-20-B",
        "name": "Puerta de calidad y estrés",
        "when": "etapa 20, en paralelo con el desarrollo",
        "role": "QA Lead senior con experiencia en plataformas de alta concurrencia.",
        "context": [
            "Stacks: Laravel 13.45 (PHPUnit, PHPStan), React Native (Jest), web (Playwright).",
            "Umbral: 85% global, 90% en dinero y datos.",
            "Pruebas contra PostgreSQL real, sin mocks.",
        ],
        "goal": "Definir y automatizar la puerta de calidad con análisis estático, cobertura, concurrencia y estrés.",
        "files": ["phpunit.xml", "jest.config.js", "playwright.config.ts", ".github/workflows/*", "tests/*"],
        "avoid": ["Mockear la base de datos en integración", "Debilitar aserciones para pasar",
                  "Omitir pruebas de concurrencia", "Estimar resultados de estrés"],
        "rules": [
            "Pruebas contra base real.",
            "Cobertura como piso medido en CI.",
            "Concurrencia obligatoria en pujas, asignación, pagos y stock.",
            "Estrés con usuarios, duración y umbral explícitos.",
        ],
        "steps": [
            "Define la pirámide y la política por tipo de código.",
            "Configura herramientas y análisis estático.",
            "Implementa el gate de cobertura en CI.",
            "Escribe pruebas de concurrencia críticas.",
            "Diseña y ejecuta pruebas de estrés con k6.",
            "Configura auditoría de dependencias.",
            "Publica el reporte de calidad por release.",
        ],
        "verify": ["Ejecución completa de la suite en CI", "Reporte de cobertura por módulo",
                   "Reporte de estrés con umbrales", "Auditoría de dependencias sin críticas"],
        "accept": ["Cobertura ≥ 85% global y ≥ 90% en dinero/datos.",
                   "Cero fallos de concurrencia.", "Análisis estático limpio.",
                   "Reporte de calidad publicado."],
        "output": "Pipeline de calidad y reportes.",
        "budget": "Máximo 25 archivos de configuración y pruebas.",
    }],
    "tests": {
        "unit": ["No aplica: esta etapa es la política de pruebas."],
        "integration": ["Ejecución de la suite completa en CI.", "Reproducción de un defecto con su prueba."],
        "stress": ["Ejecución nocturna de la suite de estrés.", "Comparación contra el baseline."],
        "acceptance": [
            ("Gate de cobertura operativo.", "PR de prueba bloqueado por cobertura baja"),
            ("Pruebas de concurrencia verdes.", "Reporte de ejecución"),
            ("Análisis estático limpio.", "Salida de PHPStan y ESLint"),
            ("Auditoría de dependencias sin críticas.", "Reporte de Snyk"),
            ("Reporte de calidad publicado.", "Artefacto del release"),
        ],
    },
    "security": [
        "Pruebas de seguridad en el pipeline (SAST).",
        "Auditoría de dependencias con bloqueo de críticas.",
        "Datos de prueba sintéticos; nunca datos reales.",
    ],
    "observ": [
        ["Duración de la suite", "&lt; 15 min", "CI metrics"],
        ["Cobertura global", "≥ 85%", "Reporte por release"],
        ["Defectos escapados a producción", "0", "Post-mortem"],
    ],
    "business_metrics": ["Defectos por release", "Tiempo de corrección", "Costo de no calidad"],
    "risks": [
        ["Pruebas inestables", "Media", "Desconfianza en la puerta", "Política de flaky + cuarentena"],
        ["Cobertura como vanidad", "Media", "Pruebas sin valor", "Revisión de calidad de pruebas en PR"],
        ["Estrés no representativo", "Media", "Falsa sensación de seguridad", "Escenarios basados en datos reales"],
    ],
    "dod": [
        "Pirámide y política publicadas.",
        "Herramientas configuradas en los 8 repos.",
        "Gate de cobertura operativo.",
        "Concurrencia y estrés probados.",
        "Reporte de calidad por release.",
    ],
    "artifacts": ["Configuración de pruebas", "Suites de concurrencia", "Reportes de estrés", "Pipeline de CI", "Reporte de calidad"],
    "nav": [["E21 · CI/CD", "E21_CI_CD_DevOps_Observabilidad.html"], ["E22 · Seguridad", "E22_Seguridad_Privacidad_Cumplimiento.html"], ["E23 · Lanzamiento", "E23_Operacion_Lanzamiento_Ocotal.html"]],
}
S.append(E20)
