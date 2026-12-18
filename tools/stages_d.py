"""
stages_d.py - Datos de las etapas E10 a E13.
Subastas, CMS programable, App Cliente y App Conductor.
"""

S = []

# ---------------------------------------------------------------------------
E10 = {
    "num": "10",
    "title": "App Web Pública: subastas, pujas y republicación",
    "platform": "Plataforma 4 · App Web Pública",
    "pill": "P4",
    "repo": "4-ThimpsonExpressAppWeb",
    "phase": "Fase 3 · Cara al público",
    "sprint": "Sprints 21–23 (semanas 41–46)",
    "criticality": "Crítica · concurrencia y dinero en juego",
    "owner": "Backend Senior + Legal + Producto",
    "dependencies_note": "",
    "depends": ["E01", "E02", "E08"],
    "related": ["E09", "E18", "E22"],
    "kpi_primary": ("0", "pujas perdidas o duplicadas"),
    "kpi_secondary": ("< 200 ms", "registro de puja bajo carga"),
    "rule": "Una subasta es un contrato: el precio, el plazo y las reglas de republicación se publican "
            "antes de recibir la primera puja y no se cambian durante la subasta. La concurrencia se "
            "resuelve en la base de datos, no en la aplicación.",
    "exec": "El módulo de subastas permite a cualquier persona publicar un bien legal con precio base y "
            "recibir pujas durante 20 días. Si no se vende, puede republicar con descuentos escalonados: "
            "segunda publicación -20% del precio de la primera, tercera -20% del precio de la segunda, "
            "cuarta -50% del precio de la tercera; no se permite una quinta publicación. Es un módulo "
            "financiero y legal: dos personas pujando en el mismo segundo, un cierre que no ocurre, un "
            "precio que se modifica después de publicado o un artículo prohibido publicado sin control. "
            "Esta etapa define el ciclo de vida completo, el motor de pujas con bloqueo, el cierre "
            "automático, las notificaciones y las reglas de publicación y moderación.",
    "objective": "Implementar el módulo de subastas con publicación moderada, pujas concurrentes "
                 "seguras, cierre automático a 20 días, republicación con descuentos escalonados, y notificaciones "
                 "confiables a todos los actores.",
    "krs": [
        "Ciclo de vida completo: borrador → en revisión → publicada → cerrada → adjudicada o desierta.",
        "Motor de pujas con bloqueo que garantiza un único ganador por subasta.",
        "Cierre automático exacto incluso si el proceso se reinicia (idempotente y recuperable).",
        "Republicación con precio calculado por regla: 2da -20%, 3ra -20%, 4ta -50%, sin 5ta.",
        "Moderación previa: ningún artículo se publica sin aprobación.",
        "Notificaciones de puja superada, cierre y adjudicación con confirmación de entrega.",
    ],
    "in_scope": [
        "Publicación de artículo con fotos, descripción, categoría y precio base.",
        "Moderación y catálogo de artículos prohibidos.",
        "Motor de pujas con monto mínimo, incremento y bloqueo transaccional.",
        "Cronómetro de 20 días y cierre automático programado.",
        "Republicación con descuentos escalonados (-20%, -20%, -50%) y control de intentos (máximo 4).",
        "Adjudicación, contacto entre partes y coordinación de entrega con la flota.",
        "Notificaciones de puja superada, cierre inminente, resultado y pago.",
        "Panel del subastador para seguir sus publicaciones.",
        "Historial inmutable de pujas para disputas.",
        "Validación del horario de los riders de entrega para publicar y pujar (lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00, America/Managua); los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "out_scope": [
        "Pasarela de pago de la subasta (se reutiliza E19).",
        "Envío y logística (E17).",
        "Reglas legales nicaragüenses detalladas (E22 las formaliza).",
        "Operación de subastas fuera del horario de los riders de entrega: no se publican artículos ni se aceptan pujas (los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson).",
    ],
    "interfaces": [
        ["E01", "Consume", "Tablas de subastas y pujas inmutables"],
        ["E18", "Consume", "Notificaciones y eventos en vivo"],
        ["E17", "Invoca", "Entrega del bien adjudicado"],
        ["E22", "Cumple", "Moderación, términos y tratamiento de datos"],
    ],
    "diagram": """Publicar (borrador) --> Moderación --> Publicada (20 días)
                                          |
                        Puja válida <------+------> Puja rechazada (monto bajo)
                             |
                             v
                    Historial inmutable + notificación al anterior
                             |
                        Cierre (job a T+20d)
                             |
              +--------------+--------------+
              |                             |
         Con pujas                      Sin pujas
              |                             |
         Adjudicada                    Desierta
              |                             |
      coordinación de entrega      Republicación 2: -20% de la 1
                                          |
                                   Republicación 3: -20% de la 2
                                          |
                                   Republicación 4: -50% de la 3
                                          |
                                   No se permite 5ta publicación""",
    "arch": [
        ["Moderación", "Revisión previa a publicación", "Cola + panel E05", "Nada se publica sin aprobación"],
        ["Motor de pujas", "Validar y registrar puja", "Transacción + advisory lock", "Serializa por subasta"],
        ["Cierre", "Adjudicar al terminar", "Scheduler + job idempotente", "Recuperable tras caída"],
        ["Republicación", "Nueva publicación con descuento", "Servicio de reglas", "Máximo 2 republicaciones"],
        ["Notificaciones", "Informar a los actores", "Colas + canales", "Reintentos y plantillas aprobadas"],
        ["Disputas", "Evidencia de pujas", "Historial inmutable", "Sin UPDATE ni DELETE"],
    ],
    "decisions": [
        "<strong>Bloqueo por subasta con <code>pg_advisory_xact_lock</code>.</strong> Simple y correcto; el volumen no justifica otra cosa.",
        "<strong>Sin extensión automática (anti-sniping) en la primera versión:</strong> se evalúa tras el piloto con datos.",
        "<strong>El precio base no se edita una vez publicada.</strong> Se cancela y se republica.",
        "<strong>La adjudicación no cobra automáticamente:</strong> se notifica y se coordina el pago en 48 horas.",
    ],
    "tables": [
        ["<code>auction.subastas</code>", "Subasta y su estado", "Índice (status, ends_at); precio base en centavos"],
        ["<code>auction.lotes_subasta</code>", "Artículo y evidencia", "Fotos, categoría, condición"],
        ["<code>auction.pujas_subasta</code>", "Pujas inmutables", "Índice (subasta_id, monto_centavos DESC); sin UPDATE"],
        ["<code>auction.cierres_subasta</code>", "Resultado del cierre", "Único por subasta; idempotente"],
        ["<code>auction.republicaciones_subasta</code>", "Republicaciones", "Máximo 2; guarda precio base original"],
        ["<code>auction.acciones_moderacion</code>", "Aprobaciones y rechazos", "Motivo obligatorio"],
    ],
    "data_invariants": [
        "Una puja es mayor que la puja actual y que el precio base.",
        "El precio base original nunca se modifica: es la referencia de las republicaciones.",
        "Una subasta cerrada no acepta pujas, aunque el request llegue por una conexión lenta.",
        "El cierre ocurre exactamente una vez por subasta.",
    ],
    "endpoints": [
        ["GET", "/subastas", "Listado con filtros y orden", "Pública"],
        ["GET", "/subastas/{slug}", "Detalle con historial", "Pública"],
        ["POST", "/subastas", "Publicar artículo", "Usuario verificado + verificación de identidad"],
        ["POST", "/subastas/{id}/bids", "Registrar puja", "Usuario verificado + Idempotency-Key"],
        ["GET", "/subastas/{id}/bids", "Historial de pujas", "Pública (datos mínimos del postor)"],
        ["POST", "/subastas/{id}/relist", "Republicar con descuento", "Dueño + regla de intentos"],
        ["POST", "/admin/subastas/{id}/moderate", "Aprobar o rechazar", "Permiso auctions.moderate"],
        ["GET", "/mis-subastas", "Panel del subastador", "Dueño"],
    ],
    "rules": [
        ["AUC-01", "Puja mínima = puja actual + incremento configurado.", "Validación en servidor"],
        ["AUC-02", "Una subasta cerrada rechaza pujas con 409, no con error genérico.", "Prueba de borde"],
        ["AUC-03", "Cierre automático exactamente una vez, incluso con reinicio.", "Prueba de job idempotente"],
        ["AUC-04", "Republicación 2 = -20% de la 1; 3 = -20% de la 2; 4 = -50% de la 3; sin 5.", "Prueba de cálculo"],
        ["AUC-05", "Ningún artículo se publica sin moderación aprobada.", "Prueba de estado"],
        ["AUC-06", "El historial de pujas es inmutable y consultable para disputas.", "Trigger que bloquea UPDATE/DELETE"],
        ["AUC-07", "Fuera del horario de los riders de entrega la subasta no se publica ni recibe pujas.", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "Dos pujas idénticas en el mismo segundo: gana la primera registrada; la segunda recibe 409 con el monto actual.",
        "Puja enviada 1 segundo antes del cierre pero recibida después: se rechaza y se informa la hora del servidor.",
        "El job de cierre cae a mitad: al reiniciar, el cierre se completa sin duplicar la adjudicación.",
        "El ganador no paga en 48 horas: se libera y se ofrece al segundo postor según política.",
        "Artículo prohibido detectado después de publicar: se retira con auditoría y notificación.",
    ],
    "tasks": [
        ("Modelar el ciclo de vida y las transiciones de la subasta.", "Máquina de estados", "1 d", "—"),
        ("Implementar publicación con fotos y validaciones.", "Formulario completo", "1.5 d", "T-10.01"),
        ("Implementar moderación con catálogo de prohibidos.", "Bandeja de moderación", "1.5 d", "T-10.01"),
        ("Implementar motor de pujas con bloqueo transaccional.", "Endpoint de pujas", "2 d", "T-10.02"),
        ("Implementar historial inmutable y consulta.", "Vista de pujas", "1 d", "T-10.04"),
        ("Implementar cierre automático idempotente.", "Job + recuperación", "1.5 d", "T-10.04"),
        ("Implementar adjudicación y coordinación de entrega.", "Flujo de adjudicación", "1.5 d", "T-10.06"),
        ("Implementar republicación con descuentos escalonados.", "Servicio + validaciones", "1 d", "T-10.06"),
        ("Implementar notificaciones de puja y cierre.", "Plantillas + colas", "1.5 d", "T-10.06"),
        ("Pruebas de concurrencia, cierre y reinicio.", "Suite + reporte", "2 d", "T-10.06"),
    ],
    "prompts": [{
        "id": "P-10-B",
        "name": "Subastas con concurrencia segura",
        "when": "etapa 10",
        "role": "Backend Senior especializado en sistemas transaccionales y subastas.",
        "context": [
            "Plazo: 20 días. Republicación 2: -20% de la 1; 3: -20% de la 2; 4: -50% de la 3; sin 5.",
            "Toda publicación requiere moderación previa.",
            "El cierre debe ser idempotente y recuperable.",
        ],
        "goal": "Implementar subastas, pujas concurrentes, cierre automático, adjudicación y republicación.",
        "files": ["app/Modules/Auction/Domain/*", "app/Modules/Auction/Infrastructure/Jobs/CloseAuction.php", "routes/web.php", "tests/Feature/Auction/*"],
        "avoid": ["Validar pujas solo en el cliente", "Usar locks en caché sin transacción",
                  "Extender plazos automáticamente", "Permitir editar el precio base publicado"],
        "rules": [
            "Serializar pujas por subasta con advisory lock dentro de la transacción.",
            "Registrar la puja con su monto y timestamp del servidor.",
            "El cierre se ejecuta una sola vez y es idempotente.",
            "El precio base original es inmutable y base de las republicaciones.",
        ],
        "steps": [
            "Modela estados y transiciones con validación estricta.",
            "Implementa publicación y moderación.",
            "Implementa el motor de pujas con bloqueo y validación de incremento.",
            "Implementa el historial inmutable y su consulta.",
            "Implementa el job de cierre con idempotencia y recuperación.",
            "Implementa adjudicación y coordinación de entrega.",
            "Implementa republicación con las dos reglas de precio.",
            "Prueba 200 pujas concurrentes, reinicio del job y cierre exacto.",
        ],
        "verify": ["php artisan test --testsuite=Auction", "Prueba con 200 pujas simultáneas",
                   "Reinicio del job a mitad del cierre", "Verificación de precios de republicación"],
        "accept": ["Un único ganador por subasta.", "Cero pujas perdidas.", "Cierre exacto y único.",
                   "Precios de republicación correctos."],
        "output": "Módulo completo y evidencia de concurrencia.",
        "budget": "Máximo 30 archivos.",
    }],
    "tests": {
        "unit": ["Cálculo de puja mínima.", "Precios de republicación.", "Transiciones de estado."],
        "integration": ["Subasta cerrada rechaza pujas.", "Cierre idempotente.", "Republicación limitada a 2.",
                        "Historial inmutable verificado."],
        "stress": ["200 pujas concurrentes: orden y ganador correctos.",
                   "10 000 subastas cerrando a la vez: sin duplicados ni omisiones."],
        "acceptance": [
            ("Ciclo de vida completo.", "Prueba de extremo a extremo"),
            ("Concurrencia sin pérdida.", "Reporte de prueba"),
            ("Cierre automático exacto.", "Evidencia de job y reinicio"),
            ("Republicación correcta.", "Prueba de cálculo escalonado"),
            ("Moderación previa obligatoria.", "Prueba de publicación bloqueada"),
        ],
    },
    "security": [
        "Verificación de identidad para publicar y pujar.",
        "Moderación de contenido y catálogo de artículos prohibidos.",
        "Datos del postor minimizados en vistas públicas.",
        "Registro inmutable para disputas y auditoría.",
    ],
    "observ": [
        ["Pujas por minuto", "Capacidad verificada", "Métrica de dominio"],
        ["Cierres fallidos", "0", "Alerta de job"],
        ["Latencia de puja", "p95 &lt; 200 ms", "Timing"],
        ["Subastas desiertas", "Tendencia", "Reporte"],
    ],
    "business_metrics": ["Subastas publicadas", "Tasa de adjudicación", "Precio medio de cierre", "Republicaciones"],
    "risks": [
        ["Condiciones de carrera en pujas", "Alta", "Pérdida de confianza y disputas legales", "Advisory lock + pruebas de concurrencia"],
        ["Cierre no ejecutado", "Alta", "Subastas eternas y reclamos", "Job idempotente + alerta de cierre vencido"],
        ["Artículo ilegal publicado", "Media", "Responsabilidad legal", "Moderación previa obligatoria"],
        ["Shill bidding (pujas falsas del dueño)", "Media", "Fraude y daño reputacional", "Verificación de identidad + detección de patrones"],
    ],
    "dod": [
        "Ciclo completo operativo.",
        "Concurrencia y cierre probados con evidencia.",
        "Moderación y catálogo de prohibidos activos.",
        "Notificaciones funcionando en todos los eventos.",
        "Términos de subasta publicados y aceptados.",
    ],
    "artifacts": ["Módulo de subastas", "Job de cierre", "Suite de concurrencia", "Términos de subasta", "Reporte de cierre"],
    "nav": [["E09 · Marketplace", "E09_App_Web_Publica_Marketplace.html"], ["E18 · Tiempo real", "E18_Tiempo_Real_Colas_Notificaciones.html"], ["E22 · Cumplimiento", "E22_Seguridad_Privacidad_Cumplimiento.html"]],
}
S.append(E10)

# ---------------------------------------------------------------------------
E11 = {
    "num": "11",
    "title": "App Web Pública: CMS programable y formularios inteligentes",
    "platform": "Plataforma 4 · App Web Pública",
    "pill": "P4",
    "repo": "4-ThimpsonExpressAppWeb",
    "phase": "Fase 3 · Cara al público",
    "sprint": "Sprints 23–25 (semanas 45–50)",
    "criticality": "Alta · autonomía del negocio sin tocar código",
    "owner": "Backend Senior + Contenido",
    "depends": ["E08", "E02"],
    "related": ["E04", "E05", "E15"],
    "kpi_primary": ("< 5 min", "publicar un cambio de contenido"),
    "kpi_secondary": ("0", "contenidos vencidos visibles"),
    "rule": "El contenido es dato, no código. El super administrador debe poder publicar, programar y "
            "retirar contenido sin un despliegue. Si cambiar un banner requiere un programador, el CMS "
            "falló.",
    "exec": "La web pública necesita cambiar constantemente: promociones de temporada, avisos de "
            "cobertura, banners de fechas festivas, formularios nuevos para servicios que aparecen. "
            "Hacerlo por despliegue es lento y riesgoso. Esta etapa construye un CMS de bloques con "
            "programación por rango de fechas y formularios dinámicos que el administrador configura "
            "sin programar. Se cuida lo que suele romperse en estos sistemas: caché que muestra "
            "contenido vencido, vista previa que se filtra al público, formularios que pierden envíos y "
            "bloques que se solapan en el tiempo.",
    "objective": "Construir un CMS de bloques programables y un motor de formularios dinámicos que "
                 "permita al super administrador operar la web pública sin despliegues, con caché "
                 "consistente y vista previa segura.",
    "krs": [
        "Publicación y despublicación de contenido en menos de 5 minutos sin deploy.",
        "Programación por fecha con expiración automática y cero contenidos vencidos visibles.",
        "Formularios configurables con validación, campos condicionales y envío a la bandeja de E05.",
        "Vista previa privada con token y sin indexación.",
        "Invalidación de caché dirigida: un cambio no purga todo el sitio.",
        "Historial de versiones por bloque con restauración.",
    ],
    "in_scope": [
        "Bloques de contenido: texto, imagen, banner, tarjetas, FAQ, aviso.",
        "Programación por rango de fechas con zona horaria de Nicaragua.",
        "Vista previa con token temporal y no indexable.",
        "Versionado y restauración de bloques.",
        "Formularios dinámicos: campos, validaciones, condicionales y plantillas.",
        "Recepción de envíos, notificación al equipo y registro en la bandeja.",
        "Caché por bloque y por página con invalidación dirigida.",
        "Catálogo de formularios por servicio y por campaña.",
    ],
    "out_scope": [
        "Editor visual tipo página completa (se evalúa post-lanzamiento).",
        "IA de generación de contenido (fase posterior).",
        "Publicación multi-idioma.",
    ],
    "interfaces": [
        ["E04/E05", "Provee", "Pantallas de administración y bandeja de envíos"],
        ["E08", "Extiende", "Páginas y componentes públicos"],
        ["E15", "Consume", "Formularios como entrada del chatbot"],
        ["E18", "Consume", "Notificación de nuevos envíos"],
    ],
    "diagram": """Administrador --> Bloque --> Programación (desde/hasta) --> Publicación
                                        |
                                   Caché por bloque
                                        |
Público --> Página --> Bloques vigentes (según now() en America/Managua)
                                        |
Formulario dinámico --> validación --> envío --> bandeja E05 + notificación
                                        |
                                   vista previa (token, noindex)""",
    "arch": [
        ["Bloques", "Unidad de contenido reutilizable", "Tabla + componentes Blade", "Un bloque no conoce la página que lo usa"],
        ["Programación", "Vigencia temporal", "Rango con exclusión de solapamiento", "Evaluación en servidor"],
        ["Caché", "Rendimiento de lectura", "Redis con tags por bloque", "Purga dirigida al guardar"],
        ["Formularios", "Captura estructurada", "Esquema JSON validado", "Versionado del esquema"],
        ["Envíos", "Recepción confiable", "Transacción + cola", "Nunca se pierde un envío por fallo de correo"],
        ["Vista previa", "Revisión sin publicar", "Token firmado temporal", "No indexable, no cacheada"],
    ],
    "decisions": [
        "<strong>Bloques atómicos, no páginas completas.</strong> Más reutilización y menos duplicación.",
        "<strong>El contenido vive en la base, no en archivos Blade.</strong> Cambiarlo no requiere deploy.",
        "<strong>La programación se evalúa con hora del servidor</strong> en America/Managua.",
        "<strong>El envío se guarda primero, se notifica después.</strong> La notificación nunca bloquea la captura.",
    ],
    "tables": [
        ["<code>cms.bloques_cms</code>", "Contenido versionado", "Slug, tipo, payload JSON, estado"],
        ["<code>cms.programaciones_cms</code>", "Vigencia por bloque", "EXCLUDE de solapamiento por bloque"],
        ["<code>cms.versiones_bloque_cms</code>", "Historial", "Restauración por versión"],
        ["<code>cms.plantillas_formulario</code>", "Plantilla de formulario", "Versión de esquema"],
        ["<code>cms.campos_formulario</code>", "Campos y validaciones", "Orden, condicionales, obligatoriedad"],
        ["<code>cms.envios_formulario</code>", "Envíos", "Estado, origen, asignación"],
        ["<code>cms.valores_envio_formulario</code>", "Respuestas", "Una fila por campo, tipada"],
    ],
    "data_invariants": [
        "Un bloque no puede tener dos programaciones activas solapadas.",
        "Toda versión publicada conserva el autor y la fecha.",
        "Un envío guardado no se pierde aunque falle la notificación.",
        "La vista previa nunca aparece en sitemap ni en caché pública.",
    ],
    "endpoints": [
        ["GET", "/api/v1/cms/blocks", "Bloques vigentes", "Pública (cacheada)"],
        ["POST", "/api/v1/admin/cms/blocks", "Crear bloque", "Permiso cms.manage"],
        ["PUT", "/api/v1/admin/cms/blocks/{id}", "Editar bloque", "Permiso cms.manage"],
        ["POST", "/api/v1/admin/cms/blocks/{id}/schedule", "Programar vigencia", "Permiso cms.manage"],
        ["POST", "/api/v1/admin/cms/blocks/{id}/preview", "Generar vista previa", "Permiso cms.manage"],
        ["GET", "/api/v1/cms/forms/{slug}", "Esquema del formulario", "Pública"],
        ["POST", "/api/v1/forms/{slug}/submissions", "Enviar formulario", "Pública + throttle + anti-spam"],
        ["GET", "/api/v1/admin/forms/submissions", "Bandeja de envíos", "Permiso requests.view"],
    ],
    "rules": [
        ["CMS-01", "Ningún contenido vencido se muestra al público.", "Prueba con reloj simulado"],
        ["CMS-02", "La programación usa America/Managua, no UTC del navegador.", "Prueba de cambio de día"],
        ["CMS-03", "La vista previa requiere token válido y no se indexa.", "Revisión de cabeceras y robots"],
        ["CMS-04", "Al guardar un bloque se invalida solo su caché.", "Prueba de purga dirigida"],
        ["CMS-05", "Todo envío queda persistido antes de notificar.", "Prueba con cola caída"],
        ["CMS-06", "Un formulario con esquema inválido no se publica.", "Validación de esquema"],
    ],
    "edge": [
        "Bloque programado para las 00:00 del 25 de diciembre: aparece exactamente a esa hora local.",
        "Dos bloques del mismo slot programados por error: la restricción de exclusión lo impide.",
        "Cambio de contenido en hora pico: la purga dirigida no tumba el sitio.",
        "Envío duplicado por doble clic: se detecta por token de formulario.",
    ],
    "tasks": [
        ("Modelar bloques, versiones y programación.", "Migraciones + modelos", "1.5 d", "—"),
        ("Implementar CRUD de bloques con editor simple.", "Pantalla de administración", "2 d", "T-11.01"),
        ("Implementar vista previa con token y noindex.", "Preview segura", "1 d", "T-11.02"),
        ("Implementar caché por bloque con purga dirigida.", "Caché + pruebas", "1.5 d", "T-11.02"),
        ("Implementar motor de formularios dinámicos.", "Esquema + render", "2.5 d", "T-11.01"),
        ("Implementar validación condicional y anti-spam.", "Reglas + pruebas", "1.5 d", "T-11.05"),
        ("Integrar envíos con la bandeja de E05 y notificaciones.", "Flujo completo", "1.5 d", "T-11.05"),
        ("Implementar historial y restauración de versiones.", "Versionado", "1 d", "T-11.01"),
        ("Pruebas de expiración, caché y concurrencia de envíos.", "Suite + reporte", "1.5 d", "T-11.04"),
    ],
    "prompts": [{
        "id": "P-11-B",
        "name": "CMS programable y formularios dinámicos",
        "when": "etapa 11",
        "role": "Backend Senior Laravel con experiencia en CMS y contenido programable.",
        "context": [
            "Zona horaria de operación: America/Managua. Moneda: NIO.",
            "El contenido se administra desde el panel (E04/E05).",
            "Los envíos alimentan la bandeja única de E05.",
        ],
        "goal": "Entregar CMS de bloques con programación por fechas, versionado, caché dirigida y formularios configurables.",
        "files": ["app/Modules/CMS/Domain/*", "app/Modules/CMS/Domain/Formularios/*", "resources/views/public/blocks/*", "tests/Feature/Cms/*"],
        "avoid": ["Guardar contenido en archivos del repositorio", "Purgar toda la caché en cada guardado",
                  "Permitir HTML arbitrario sin sanitizar", "Indexar la vista previa"],
        "rules": [
            "Bloques atómicos y reutilizables; el contenido en base de datos.",
            "Programación con exclusión de solapamiento y hora local.",
            "Sanitización estricta del HTML permitido.",
            "Envío persistido antes de cualquier notificación.",
        ],
        "steps": [
            "Modela bloques, versiones y programaciones con restricción de solapamiento.",
            "Implementa CRUD y editor con sanitización.",
            "Implementa vista previa con token temporal y noindex.",
            "Implementa caché por bloque y purga dirigida.",
            "Implementa el motor de formularios con esquema validado.",
            "Implementa condicionales, validación y anti-spam.",
            "Integra envíos con la bandeja y notificaciones.",
            "Prueba expiración exacta, purga y envíos concurrentes.",
        ],
        "verify": ["php artisan test --testsuite=Cms", "Prueba con reloj simulado en el cambio de fecha",
                   "Verificación de purga dirigida", "Prueba de envío con cola detenida"],
        "accept": ["Cero contenidos vencidos visibles.", "Publicación sin deploy.", "Vista previa no indexable.",
                   "Envíos nunca perdidos."],
        "output": "Módulos CMS y formularios con evidencia.",
        "budget": "Máximo 35 archivos.",
    }],
    "tests": {
        "unit": ["Evaluación de vigencia.", "Sanitización de HTML.", "Validación condicional de campos."],
        "integration": ["Bloque vencido no aparece.", "Purga dirigida afecta solo al bloque.", "Envío persiste con cola caída.",
                        "Versionado restaura contenido previo."],
        "stress": ["1 000 lecturas/min de bloques cacheados sin golpear la base.", "500 envíos simultáneos sin pérdida."],
        "acceptance": [
            ("Publicación sin deploy.", "Prueba de cambio en caliente"),
            ("Programación exacta.", "Prueba con reloj simulado"),
            ("Formularios configurables.", "Formulario creado desde el panel"),
            ("Vista previa aislada.", "Verificación de robots y caché"),
            ("Envíos íntegros.", "Conteo antes y después de fallo simulado"),
        ],
    },
    "security": [
        "Sanitización de HTML y lista blanca de etiquetas.",
        "Token de vista previa de un solo uso y expiración corta.",
        "Anti-spam en formularios públicos.",
        "Auditoría de cambios de contenido.",
    ],
    "observ": [
        ["Contenidos vencidos visibles", "0", "Consulta programada"],
        ["Tiempo de publicación", "&lt; 5 min", "Medición de flujo"],
        ["Envíos perdidos", "0", "Conciliación diaria"],
        ["Aciertos de caché", "&gt; 90% en páginas públicas", "Redis stats"],
    ],
    "business_metrics": ["Campañas publicadas", "Envíos por formulario", "Conversión por bloque"],
    "risks": [
        ["Caché muestra contenido vencido", "Alta", "Promociones falsas y reclamos", "Purga por evento + verificación de vigencia en render"],
        ["HTML malicioso en contenido", "Alta", "XSS en la web pública", "Sanitización con lista blanca"],
        ["Formularios que pierden envíos", "Media", "Pérdida de solicitudes y clientes", "Persistir antes de notificar"],
    ],
    "dod": [
        "CMS operativo con programación y versionado.",
        "Formularios configurables y conectados a la bandeja.",
        "Caché dirigida verificada.",
        "Vista previa segura.",
        "Manual del administrador publicado.",
    ],
    "artifacts": ["Módulos CMS y forms", "Manual del administrador", "Suite de pruebas", "Reporte de caché"],
    "nav": [["E15 · Chatbot web", "E15_Chatbot_Web_IA.html"], ["E05 · Bandeja operativa", "E05_Panel_Administrativo_Modulos_Operativos.html"], ["E22 · XSS y cumplimiento", "E22_Seguridad_Privacidad_Cumplimiento.html"]],
}
S.append(E11)

# ---------------------------------------------------------------------------
E12 = {
    "num": "12",
    "title": "App Cliente React Native: paridad móvil y experiencia de pedido",
    "platform": "Plataforma 5 · App Cliente",
    "pill": "P5",
    "repo": "5-ThimpsonExpressAppCliente",
    "phase": "Fase 4 · Móvil",
    "sprint": "Sprints 26–28 (semanas 51–56)",
    "criticality": "Alta · canal principal del cliente final",
    "owner": "Mobile Lead + Diseño",
    "depends": ["E02", "E03", "E08"],
    "related": ["E09", "E17", "E18"],
    "kpi_primary": ("< 2%", "tasa de crash por sesión"),
    "kpi_secondary": ("< 3 s", "arranque en frío en gama media"),
    "rule": "La app del cliente no inventa funcionalidad: replica la oferta de la web con una "
            "experiencia móvil superior. Cualquier regla nueva vive en la API; la app solo la presenta "
            "y la respeta.",
    "exec": "El cliente nicaragüense vive en el teléfono. La app debe abrir rápido, funcionar con red "
            "inestable, recordar la dirección y permitir pedir en menos de un minuto. Esta etapa "
            "construye la aplicación con React Native y Expo, con arquitectura por features, estado "
            "de servidor cacheado, navegación clara y notificaciones push. Se prioriza lo que reduce "
            "fricción: geolocalización de la dirección, selección de paradas, seguimiento en vivo y "
            "reintento automático cuando la red falla. Sin duplicar reglas de precios ni de despacho.",
    "objective": "Construir la App Cliente con paridad funcional respecto a la web pública, "
                 "rendimiento en gama media, tolerancia a red inestable y seguimiento en vivo del pedido.",
    "krs": [
        "Paridad funcional verificada: servicios, pedido, marketplace, subastas, cuenta y seguimiento.",
        "Arranque en frío &lt; 3 s y crash rate &lt; 2% en dispositivos de referencia.",
        "Pedido completo en menos de 60 s con dirección guardada.",
        "Funcionamiento degradado con red 2G/3G: reintentos y estados de carga claros.",
        "Notificaciones push de cambio de estado con tasa de entrega &gt; 95%.",
        "Cero reglas de negocio duplicadas respecto a la API.",
    ],
    "in_scope": [
        "Arquitectura por features con TypeScript estricto.",
        "Autenticación, registro y verificación de teléfono.",
        "Selección de servicio, origen, destino y paradas adicionales.",
        "Cálculo de precio mostrado desde la API y confirmación.",
        "Marketplace móvil: catálogo, carrito y checkout.",
        "Subastas móviles: listado y pujas.",
        "Seguimiento del pedido en vivo con mapa.",
        "Historial, direcciones favoritas y perfil.",
        "Notificaciones push y deep links.",
        "Aviso del horario de los riders de entrega y bloqueo de creación de pedidos de entrega en motocicleta fuera de horario.",
    ],
    "out_scope": [
        "Funciones exclusivas del panel administrativo.",
        "Gestión de negocio (E14).",
        "Modo conductor (E13).",
        "Operación fuera del horario de atención.",
    ],
    "interfaces": [
        ["E02", "Consume", "Todos los endpoints del cliente"],
        ["E18", "Consume", "Tiempo real y push"],
        ["E09/E10", "Consume", "Marketplace y subastas"],
        ["E17", "Observa", "Estado de asignación y rider"],
    ],
    "diagram": """App Cliente (React Native + Expo)
   |
   +-- Auth (token + refresh)
   +-- Servicios --> Origen/Destino/Paradas --> Confirmar
   +-- Marketplace --> Carrito --> Checkout
   +-- Subastas --> Puja
   +-- Seguimiento (WebSocket + fallback polling)
   +-- Cuenta --> Direcciones --> Historial
   |
   v
API E02 (fuente única de reglas)""",
    "arch": [
        ["Expo", "Build y actualizaciones OTA", "EAS", "Canal staging y production separados"],
        ["Navegación", "Flujo entre pantallas", "Expo Router", "Rutas tipadas y deep links"],
        ["Estado de servidor", "Caché y reintentos", "TanStack Query", "Cache-first con invalidación por evento"],
        ["Estado local", "Sesión y preferencias", "Zustand + SecureStore", "Tokens nunca en AsyncStorage plano"],
        ["Mapas", "Direcciones y seguimiento", "react-native-maps", "Clustering y modo de bajo consumo"],
        ["Push", "Notificaciones", "Expo Notifications + FCM", "Tokens por dispositivo y limpieza de inválidos"],
    ],
    "decisions": [
        "<strong>Expo con EAS</strong> para iterar sin fricción de builds nativos.",
        "<strong>TanStack Query como única fuente de estado remoto.</strong> Evita estados duplicados.",
        "<strong>Tokens en SecureStore</strong> y refresh automático en 401.",
        "<strong>Sin cálculo de precios en el cliente:</strong> solo presentación del total del servidor.",
    ],
    "tables": [
        ["<code>core.dispositivos</code>", "Dispositivos y push tokens", "Único por token; limpieza en error"],
        ["<code>core.usuarios</code>", "Cuenta del cliente", "Verificación de teléfono"],
        ["<code>orders.pedidos</code>", "Pedidos del cliente", "Filtrado por usuario"],
        ["<code>orders.direcciones</code>", "Direcciones favoritas", "Máximo configurable por usuario"],
    ],
    "data_invariants": [
        "La app nunca muestra un total calculado localmente.",
        "Un pedido duplicado por reintento no se crea dos veces (Idempotency-Key persistida).",
        "El token se elimina del dispositivo al cerrar sesión o al recibir 401 definitivo.",
    ],
    "endpoints": [
        ["GET", "/api/v1/services", "Catálogo de servicios", "Autenticado"],
        ["POST", "/api/v1/quotes", "Cotización de un pedido", "Autenticado"],
        ["POST", "/api/v1/orders", "Crear pedido", "Autenticado + Idempotency-Key"],
        ["GET", "/api/v1/orders/{id}", "Detalle y seguimiento", "Dueño"],
        ["GET", "/api/v1/marketplace", "Catálogo del marketplace", "Autenticado o público"],
        ["POST", "/api/v1/auctions/{id}/bids", "Puja móvil", "Autenticado + Idempotency-Key"],
        ["GET", "/api/v1/me/addresses", "Direcciones guardadas", "Autenticado"],
        ["POST", "/api/v1/devices", "Registrar push token", "Autenticado"],
    ],
    "rules": [
        ["APP-01", "Toda cotización y total provienen de la API.", "Revisión de código"],
        ["APP-02", "Toda creación de pedido usa clave de idempotencia persistida.", "Prueba de reintento"],
        ["APP-03", "La app funciona sin conexión en modo lectura con datos cacheados.", "Prueba en modo avión"],
        ["APP-04", "Ningún token se guarda en almacenamiento no seguro.", "Auditoría de almacenamiento"],
        ["APP-05", "Todo error de red muestra reintento explícito y no pierde el formulario.", "Prueba de red inestable"],
        ["APP-06", "La app no permite confirmar pedidos de entrega en motocicleta fuera del horario de los riders de entrega.", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "El usuario pierde señal al confirmar: al volver, la clave de idempotencia evita el duplicado.",
        "Permiso de ubicación denegado: se permite ingresar la dirección manualmente.",
        "App en segundo plano durante el seguimiento: al volver, se resincroniza el estado.",
        "Actualización OTA a mitad de sesión: se aplica al reiniciar, sin romper el flujo actual.",
    ],
    "tasks": [
        ("Configurar Expo, TypeScript estricto, lint y estructura por features.", "Proyecto base", "1 d", "—"),
        ("Implementar navegación, tema y componentes base.", "Design system móvil", "1.5 d", "T-12.01"),
        ("Implementar auth con SecureStore y refresh automático.", "Flujo de sesión", "1.5 d", "T-12.01"),
        ("Implementar selección de servicio, direcciones y paradas.", "Flujo de pedido", "2.5 d", "T-12.03"),
        ("Implementar cotización y confirmación idempotente.", "Pedido creado", "2 d", "T-12.04"),
        ("Implementar marketplace móvil y carrito.", "Catálogo + checkout", "2.5 d", "T-12.03"),
        ("Implementar subastas y pujas.", "Listado + puja", "1.5 d", "T-12.06"),
        ("Implementar seguimiento en vivo con mapa.", "Seguimiento", "2 d", "T-12.05"),
        ("Implementar push, deep links e historial.", "Notificaciones", "1.5 d", "T-12.03"),
        ("Pruebas en dispositivos de gama media y redes lentas.", "Matriz de dispositivos", "2 d", "T-12.07"),
    ],
    "prompts": [{
        "id": "P-12-B",
        "name": "App Cliente React Native",
        "when": "etapa 12",
        "role": "Mobile Lead senior en React Native con foco en rendimiento y redes inestables.",
        "context": [
            "API v1 ya existe; no dupliques reglas de negocio.",
            "Directorio de construcción: C:\\SERVIDOR\\Apache24\\htdocs\\5-ThimpsonExpressAppCliente\\.",
            "Dispositivos objetivo: Android gama media, 3G/4G inestable.",
            "Precios: C$40 por parada en mandado, delivery y encomienda.",
        ],
        "goal": "Entregar la app del cliente con paridad funcional, tolerancia a red y seguimiento en vivo.",
        "files": ["app/ (Expo Router)", "src/features/*", "src/lib/api.ts", "tests/*"],
        "avoid": ["Calcular precios localmente", "Guardar tokens en AsyncStorage",
                  "Reimplementar reglas de despacho", "Bloquear la UI sin estado de carga"],
        "rules": [
            "TypeScript estricto sin any implícito.",
            "TanStack Query para todo estado remoto; Zustand solo para estado local.",
            "Idempotency-Key persistida por intento de pedido.",
            "Toda pantalla maneja carga, error, vacío y reintento.",
        ],
        "steps": [
            "Configura Expo, rutas tipadas y componentes base.",
            "Implementa auth con SecureStore y refresh en 401.",
            "Implementa selección de servicio con direcciones y paradas.",
            "Implementa cotización y creación de pedido idempotente.",
            "Implementa marketplace, carrito y checkout.",
            "Implementa subastas y pujas.",
            "Implementa seguimiento con WebSocket y respaldo por polling.",
            "Implementa push, deep links e historial.",
            "Prueba en dispositivo de gama media con red limitada.",
        ],
        "verify": ["npx tsc --noEmit", "npm test", "Prueba de reintento sin duplicar pedido",
                   "Prueba en modo avión y reconexión"],
        "accept": ["Paridad funcional verificada.", "Cero cálculo de precios local.",
                   "Reintento sin duplicados.", "Arranque en frío &lt; 3 s."],
        "output": "App funcional y evidencia de pruebas en dispositivo.",
        "budget": "Máximo 40 archivos. Sin funciones de negocio ni conductor.",
    }],
    "tests": {
        "unit": ["Formateo de moneda y fechas.", "Máquina de estados de la UI.", "Validación de direcciones."],
        "integration": ["Refresh de token en 401.", "Reintento idempotente de pedido.", "Seguimiento recibe eventos.",
                        "Push token registrado y limpiado."],
        "stress": ["100 pedidos concurrentes desde la app: sin duplicados.",
                   "Reconexión tras 30 s sin red sin perder estado."],
        "acceptance": [
            ("Paridad funcional.", "Checklist contra la web"),
            ("Rendimiento en gama media.", "Medición en dispositivo real"),
            ("Reintento sin duplicados.", "Prueba de red intermitente"),
            ("Seguimiento en vivo.", "Prueba con pedido real"),
            ("Crash rate bajo.", "Reporte de Sentry"),
        ],
    },
    "security": [
        "Tokens en SecureStore y sin logs.",
        "Certificate pinning opcional en producción.",
        "Validación de deep links para evitar apertura de rutas no autorizadas.",
        "Ofuscación y bloqueo de depuración en release.",
    ],
    "observ": [
        ["Crash rate", "&lt; 2%", "Sentry"],
        ["Arranque en frío", "&lt; 3 s", "Métrica de dispositivo"],
        ["Éxito de pedido", "&gt; 98%", "Embudo"],
        ["Entrega de push", "&gt; 95%", "Reporte de proveedor"],
    ],
    "business_metrics": ["Pedidos por app", "Usuarios activos", "Conversión de instalación a primer pedido"],
    "risks": [
        ["Fragmentación de Android", "Media", "Fallos en dispositivos populares", "Matriz de dispositivos y pruebas beta"],
        ["Red inestable", "Alta", "Pedidos perdidos", "Idempotencia + caché + reintentos"],
        ["Deriva respecto a la web", "Media", "Experiencias inconsistentes", "Checklist de paridad por release"],
    ],
    "dod": [
        "Paridad funcional verificada.",
        "Rendimiento medido en dispositivo real.",
        "Pruebas de red y reintento en verde.",
        "Build de producción firmado y publicado en canal interno.",
    ],
    "artifacts": ["App compilada", "Checklist de paridad", "Reporte de rendimiento", "Build EAS"],
    "nav": [["E13 · App Conductor", "E13_App_Conductor_React_Native.html"], ["E14 · App Negocios", "E14_App_Negocios_React_Native.html"], ["E17 · Asignación", "E17_Motor_Asignacion_Logistica.html"]],
}
S.append(E12)

# ---------------------------------------------------------------------------
E13 = {
    "num": "13",
    "title": "App Conductor React Native: carga de trabajo y ganancias",
    "platform": "Plataforma 6 · App Conductor",
    "pill": "P6",
    "repo": "6-ThimpsonExpressAppConductor",
    "phase": "Fase 4 · Móvil",
    "sprint": "Sprints 28–30 (semanas 55–60)",
    "criticality": "Crítica · sin riders operando no hay servicio",
    "owner": "Mobile Lead + Operaciones",
    "depends": ["E02", "E03", "E17", "E18"],
    "related": ["E05", "E23"],
    "kpi_primary": ("< 60 s", "de aceptar a iniciar ruta"),
    "kpi_secondary": ("0", "órdenes perdidas por app"),
    "rule": "La app del conductor es su herramienta de trabajo y su comprobante de ingresos. Debe "
            "funcionar con una mano, con guantes, con sol en la pantalla y con mala señal. Si el rider "
            "no puede operarla mientras conduce, está mal diseñada.",
    "exec": "El rider es el punto donde el software toca la realidad: direcciones imprecisas, clientes "
            "que no contestan, lluvia, batería baja. La app debe dar claridad total sobre qué hacer "
            "ahora, permitir actualizar estados con un toque y dejar evidencia de la entrega. Esta etapa "
            "construye el ciclo completo del conductor: turno, ofertas de asignación, aceptación, "
            "navegación, estados, prueba de entrega, ganancias y reportes personales. Todo con "
            "operación offline tolerante: los estados se encolan y se sincronizan cuando vuelve la "
            "señal, sin perder ni duplicar eventos.",
    "objective": "Construir la App Conductor con gestión de carga de trabajo, estados de orden, "
                 "evidencia de entrega, ganancias y funcionamiento tolerante a desconexión.",
    "krs": [
        "Un toque para aceptar, iniciar, llegar y entregar; sin menús profundos.",
        "Registro de estados offline con sincronización sin pérdida ni duplicados.",
        "Ganancias por día, semana, mes y período, conciliadas con la base de datos.",
        "Evidencia de entrega: foto, firma o código, según el servicio.",
        "Navegación integrada al mapa del dispositivo con dirección y referencia.",
        "Batería: menos del 8% por hora de turno activo.",
    ],
    "in_scope": [
        "Login de rider, verificación y estado de disponibilidad.",
        "Inicio y fin de turno con ubicación.",
        "Ofertas de asignación con tiempo de respuesta y consecuencias.",
        "Lista de órdenes asignadas con prioridad y detalle.",
        "Estados: aceptada, en camino, en punto, entregada, fallida, cancelada.",
        "Prueba de entrega con foto, firma o código.",
        "Ganancias por período y desglose por servicio.",
        "Reportes de desempeño y penalizaciones.",
        "Soporte y botón de emergencia.",
        "Modo offline con cola de eventos.",
        "Turnos de riders de entrega en motocicleta solo dentro del horario de operación (lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00, America/Managua); los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "out_scope": [
        "Asignación automática (E17) — la app recibe la oferta.",
        "Administración de la flota (E05).",
        "Pagos y liquidaciones (E19).",
        "Turnos de riders de entrega fuera del horario de operación; los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E17", "Recibe", "Ofertas de asignación"],
        ["E18", "Consume", "Eventos en vivo y push"],
        ["E05", "Reporta", "Estados, incidencias y ubicación"],
        ["E19", "Provee", "Base de ganancias para liquidación"],
    ],
    "diagram": """Turno inicia --> disponible + ubicación
        |
   Oferta de asignación (3.5 km, <=3 órdenes)
        |
   Aceptar --> En camino --> En punto --> Entregada
        |                        |
        +--> Fallida (motivo)     +--> evidencia (foto/firma/código)
        |
   Cola offline (si no hay red) --> sincronización al reconectar
        |
   Ganancias del día/semana/mes""",
    "arch": [
        ["Expo + TypeScript", "Base de la app", "EAS", "Canal interno para riders"],
        ["Cola offline", "Eventos pendientes", "SQLite + sync", "Orden garantizado y deduplicación por UUID"],
        ["Ubicación", "Seguimiento del turno", "Background location", "Frecuencia adaptativa según batería"],
        ["Cámara", "Evidencia de entrega", "expo-camera", "Compresión antes de subir"],
        ["Mapa", "Navegación", "Deep link a mapa nativo", "Menos consumo que mapa embebido"],
        ["Ganancias", "Transparencia del ingreso", "API + caché", "Conciliación diaria"],
    ],
    "decisions": [
        "<strong>Estados con UUID generado en el dispositivo</strong> para deduplicar la sincronización.",
        "<strong>Deep link al mapa nativo</strong> en lugar de navegación propia: mejor precisión y menos batería.",
        "<strong>Evidencia obligatoria según servicio</strong>, configurable por el administrador.",
        "<strong>Sincronización offline:</strong> SQLite local (WatermelonDB) + cola de eventos con UUID v7 e idempotency keys; resolución last-write-wins por UUID y timestamp del servidor; backend Laravel con outbox e idempotencia.",
        "<strong>La app nunca decide la asignación:</strong> solo la acepta o la rechaza.",
    ],
    "tables": [
        ["<code>fleet.turnos_conductor</code>", "Turnos", "Inicio, fin, ubicación y duración"],
        ["<code>fleet.ubicaciones_conductor</code>", "Traza de ubicación", "Particionada; retención 90 días"],
        ["<code>orders.asignaciones_pedido</code>", "Asignaciones", "Oferta, aceptación, rechazo y motivo"],
        ["<code>orders.pruebas_pedido</code>", "Evidencia de entrega", "Tipo, archivo, hash"],
        ["<code>fleet.ganancias_conductor</code>", "Ganancias por orden", "Monto en centavos; estado de liquidación"],
        ["<code>fleet.penalizaciones_conductor</code>", "Penalizaciones", "Motivo, monto, apelación"],
        ["<code>fleet.liquidaciones_conductor</code>", "Cierre de caja", "Umbral 3.000 C$; conciliación"],
        ["<code>fleet.tasas_depreciacion_medio</code>", "Tasas de depreciación", "Por tipo de medio; revisión trimestral"],
    ],
    "data_invariants": [
        "Un evento offline se aplica exactamente una vez.",
        "Una orden no puede tener dos entregas registradas.",
        "Toda ganancia corresponde a una orden entregada y se reconcilia diariamente.",
    ],
    "endpoints": [
        ["POST", "/api/v1/rider/shift/start", "Iniciar turno", "Rider verificado"],
        ["POST", "/api/v1/rider/shift/end", "Cerrar turno", "Rider con turno activo"],
        ["POST", "/api/v1/rider/location", "Reportar ubicación", "Rider en turno"],
        ["GET", "/api/v1/rider/offers", "Ofertas pendientes", "Rider disponible"],
        ["POST", "/api/v1/rider/offers/{id}/accept", "Aceptar oferta", "Rider con capacidad"],
        ["POST", "/api/v1/rider/orders/{id}/status", "Actualizar estado", "Rider asignado + evento idempotente"],
        ["POST", "/api/v1/rider/orders/{id}/proof", "Subir evidencia", "Rider asignado"],
        ["GET", "/api/v1/rider/earnings", "Ganancias por período", "Rider autenticado"],
        ["POST", "/api/v1/rider/incidents", "Reportar incidencia", "Rider asignado"],
    ],
    "rules": [
        ["RID-01", "Un rider no puede aceptar más de 3 órdenes activas.", "Validación en servidor"],
        ["RID-02", "La oferta expira en 60 segundos y se reasigna.", "Prueba de expiración"],
        ["RID-03", "Sin evidencia válida no se marca entregada.", "Prueba por tipo de servicio"],
        ["RID-04", "Todo evento offline se aplica una sola vez.", "Prueba de sincronización duplicada"],
        ["RID-05", "Un estado no puede retroceder sin autorización administrativa.", "Prueba de transición"],
        ["RID-06", "Las ganancias mostradas deben coincidir con la base al cierre del día.", "Conciliación automática"],
        ["RID-07", "No se inicia ni continúa turno de rider de entrega fuera del horario de operación; la app lo bloquea (los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson).", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "Sin señal durante 20 minutos: los estados se encolan y se aplican en orden al reconectar.",
        "El rider acepta y luego pierde el teléfono: el administrador reasigna con motivo.",
        "Dirección inexistente: se reporta incidencia y se contacta al cliente desde la app.",
        "Cliente no recibe: entrega fallida con evidencia y motivo, sin penalización automática.",
        "Batería baja: modo ahorro reduce frecuencia de ubicación sin perder el turno.",
    ],
    "tasks": [
        ("Configurar Expo, estructura offline-first y almacenamiento local.", "Base + SQLite", "1.5 d", "—"),
        ("Implementar login, verificación y turno.", "Flujo de turno", "1.5 d", "T-13.01"),
        ("Implementar ofertas con temporizador y aceptación.", "Ofertas funcionales", "2 d", "T-13.02"),
        ("Implementar lista de órdenes y detalle con navegación.", "Carga de trabajo", "2 d", "T-13.03"),
        ("Implementar estados con cola offline y deduplicación.", "Sincronización", "2.5 d", "T-13.01"),
        ("Implementar evidencia de entrega (foto, firma, código).", "Pruebas de entrega", "2 d", "T-13.04"),
        ("Implementar ganancias y reportes por período.", "Pantalla de ingresos", "1.5 d", "T-13.04"),
        ("Implementar incidencias y botón de emergencia.", "Soporte en app", "1 d", "T-13.04"),
        ("Optimizar batería y consumo de datos.", "Medición de consumo", "1.5 d", "T-13.07"),
        ("Pruebas de campo con riders reales en Ocotal.", "Informe de campo", "2 d", "T-13.08"),
    ],
    "prompts": [{
        "id": "P-13-B",
        "name": "App Conductor offline-first",
        "when": "etapa 13",
        "role": "Mobile Lead con experiencia en apps de campo y sincronización offline.",
        "context": [
            "Riders en moto, una mano disponible, sol directo, red intermitente.",
            "Directorio de construcción: C:\\SERVIDOR\\Apache24\\htdocs\\6-ThimpsonExpressAppConductor\\.",
            "Reglas: máximo 3 órdenes activas, radio 3.5 km, oferta expira en 60 s.",
            "La app no asigna: recibe ofertas de E17.",
            "Sincronización offline: SQLite local (WatermelonDB), cola de eventos con UUID v7 e idempotency keys, resolución last-write-wins por UUID y timestamp del servidor.",
        ],
        "goal": "Entregar la app del conductor con turno, ofertas, estados offline, evidencia y ganancias.",
        "files": ["app/", "src/features/*", "src/sync/*", "tests/*"],
        "avoid": ["Navegación propia con mapas pesados", "Guardar eventos sin deduplicación",
                  "Permitir estados fuera de orden", "Depender de conexión permanente"],
        "rules": [
            "Cada evento lleva UUID generado en el dispositivo.",
            "La cola se sincroniza en orden y con reintentos exponenciales.",
            "Botones grandes, contraste alto, uso con una mano.",
            "Toda transición se valida también en el servidor.",
        ],
        "steps": [
            "Configura Expo, TypeScript y almacenamiento SQLite.",
            "Implementa login, verificación y turno con ubicación.",
            "Implementa ofertas con temporizador y aceptación/rechazo.",
            "Implementa lista y detalle de órdenes con navegación nativa.",
            "Implementa estados con cola offline y deduplicación.",
            "Implementa evidencia de entrega según servicio.",
            "Implementa ganancias, reportes e incidencias.",
            "Mide batería y datos en un turno simulado de 6 horas.",
        ],
        "verify": ["npx tsc --noEmit", "npm test", "Prueba de 20 eventos offline aplicados una sola vez",
                   "Medición de batería en turno de 6 h"],
        "accept": ["Cero eventos duplicados.", "Estados siempre válidos en servidor.",
                   "Consumo de batería bajo el umbral.", "Prueba de campo documentada."],
        "output": "App funcional, informe de campo y métricas de consumo.",
        "budget": "Máximo 35 archivos.",
    }],
    "tests": {
        "unit": ["Deduplicación por UUID.", "Máquina de estados del rider.", "Cálculo de ganancias por período."],
        "integration": ["Reconexión aplica la cola en orden.", "Aceptación expirada se rechaza.",
                        "Evidencia obligatoria por servicio.", "Ganancias coinciden con la base."],
        "stress": ["8 horas de turno con 40 órdenes y red intermitente.",
                   "50 riders enviando ubicación cada 15 s sin degradar la API."],
        "acceptance": [
            ("Ciclo completo del rider.", "Prueba de campo con rider real"),
            ("Offline sin pérdida ni duplicados.", "Prueba de 20 eventos"),
            ("Evidencia obligatoria.", "Prueba por tipo de servicio"),
            ("Ganancias conciliadas.", "Reporte del día"),
            ("Batería bajo el umbral.", "Medición de 6 h"),
        ],
    },
    "security": [
        "Verificación de identidad y documentos del rider.",
        "Ubicación solo durante el turno activo.",
        "Botón de emergencia con contacto directo a operaciones.",
        "Bloqueo de la app si el rider es suspendido.",
    ],
    "observ": [
        ["Eventos offline pendientes", "&lt; 5 por rider", "Métrica de sincronización"],
        ["Aceptación de ofertas", "&gt; 80%", "Embudo"],
        ["Latencia de estado", "&lt; 2 s con red", "Métrica"],
        ["Consumo de batería", "&lt; 8%/hora", "Medición de dispositivo"],
    ],
    "business_metrics": ["Entregas por rider/día", "Tiempo medio por entrega", "Tasa de fallos", "Ganancia media"],
    "risks": [
        ["Pérdida de eventos por mala señal", "Alta", "Estados inconsistentes y pagos erróneos", "Cola persistente + deduplicación"],
        ["App inusable en campo", "Alta", "Riders vuelven a operar por WhatsApp", "Pruebas de campo antes de lanzar"],
        ["Fraude en pruebas de entrega", "Media", "Pérdidas y reclamos", "Foto con marca de tiempo y ubicación"],
    ],
    "dod": [
        "Ciclo del rider completo y probado en campo.",
        "Offline verificado sin duplicados.",
        "Ganancias conciliadas.",
        "Consumo de batería medido.",
        "Capacitación de riders documentada.",
    ],
    "artifacts": ["App compilada", "Informe de campo", "Suite de pruebas", "Manual del rider"],
    "nav": [["E17 · Asignación", "E17_Motor_Asignacion_Logistica.html"], ["E18 · Tiempo real", "E18_Tiempo_Real_Colas_Notificaciones.html"], ["E23 · Lanzamiento", "E23_Operacion_Lanzamiento_Ocotal.html"]],
}
S.append(E13)
