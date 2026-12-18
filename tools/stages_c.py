"""
stages_c.py - Datos de las etapas E06 a E09.
Panel de negocios (núcleo y avanzado) y App Web Pública (base y marketplace).
"""

S = []

# ---------------------------------------------------------------------------
E06 = {
    "num": "06",
    "title": "Panel de negocios Laravel: núcleo multi-tenant",
    "platform": "Plataforma 8 · Panel de Negocios",
    "pill": "P8",
    "repo": "8-ThimpsonExpressPanelNegocios",
    "phase": "Fase 2 · Operación interna",
    "sprint": "Sprints 12–14 (semanas 23–28)",
    "criticality": "Alta · puerta de los negocios afiliados",
    "owner": "Fullstack Laravel + Product Owner",
    "depends": ["E02", "E03"],
    "related": ["E07", "E09", "E19"],
    "kpi_primary": ("< 10 min", "de registro a primer producto publicado"),
    "kpi_secondary": ("100%", "acciones aisladas por negocio"),
    "rule": "Un negocio solo puede ver y operar SU información. El aislamiento por negocio no es una "
            "comodidad de la interfaz: es una frontera de seguridad que se verifica en cada consulta, "
            "incluso si el identificador es válido.",
    "exec": "El negocio afiliado es un cliente del ecosistema con obligaciones y derechos: publica su "
            "catálogo, recibe pedidos que se entregan obligatoriamente con la flota de Thimpson, "
            "gestiona su stock y su equipo, y paga un plan si quiere funciones avanzadas. El panel es "
            "su centro de trabajo. Se construye desde cero con Laravel + PostgreSQL y la plantilla "
            "AdminLTE de <code>Plantillas_Referencia\\AdminLTE\\</code>, en "
            "<code>8-ThimpsonExpressPanelNegocios\\</code> (el repo 8; el documento maestro lo menciona "
            "como 7-ThimpsonExpressAppNegocios, que es la app móvil de negocios). Esta etapa construye "
            "el esqueleto completo: alta y onboarding del negocio, gestión de usuarios y roles internos, "
            "catálogo base, pedidos recibidos y perfil público. La afiliación sigue un flujo con "
            "aprobación administrativa, documentos y aceptación de términos, y cada paso queda "
            "registrado para auditoría.",
    "objective": "Construir el panel de negocios multi-tenant con onboarding aprobado, usuarios "
                 "internos, catálogo, pedidos y perfil público, garantizando aislamiento total entre "
                 "negocios y continuidad visual con AdminLTE.",
    "krs": [
        "Flujo de afiliación completo: solicitud → documentos → revisión → aprobación → credenciales.",
        "Aislamiento verificado: 0 accesos a datos de otro negocio en pruebas de enumeración.",
        "Catálogo base con productos, variantes, precios, imágenes y stock.",
        "Pedidos recibidos con estados y trazabilidad de entrega.",
        "Perfil público editable con vista previa antes de publicar.",
        "Onboarding de menos de 10 minutos con datos de ejemplo precargados.",
    ],
    "in_scope": [
        "Solicitud de afiliación desde la web pública y seguimiento del estado.",
        "Carga y validación de documentos del negocio (RUC, identidad, permisos).",
        "Aprobación o rechazo con motivo y notificación.",
        "Credenciales, roles internos (propietario, encargado, cajero) y permisos.",
        "Catálogo base: categorías, productos, variantes, precios, imágenes, stock.",
        "Pedidos recibidos: aceptar, preparar, entregar a rider, rechazar con motivo.",
        "Perfil público: descripción, horarios, ubicación, contactos, misión y visión.",
        "Configuración de la cuenta y del plan vigente (solo lectura en esta etapa).",
    ],
    "out_scope": [
        "Inventario avanzado, promociones, reportes y múltiples sucursales (E07).",
        "Cobros y facturación del plan (E19).",
        "Marketplace público y checkout (E09).",
    ],
    "interfaces": [
        ["E02", "Consume", "Endpoints de negocio, catálogo y pedidos"],
        ["E09", "Provee", "Catálogo publicado y disponibilidad de stock"],
        ["E19", "Requiere", "Plan vigente y límites por plan"],
        ["E22", "Cumple", "Tratamiento de datos del negocio y de sus clientes"],
    ],
    "diagram": """Web pública --> solicitud de afiliación
                        |
                   [documentos + términos]
                        |
                   revisión administrativa (E04)
                        |
              aprobado --> credenciales + enlace al panel
                        |
        +---------------+----------------+
        | Catálogo | Pedidos | Perfil | Equipo |
        +---------------+----------------+
                        |
                  [API E02] --> PostgreSQL (inquilino del negocio)""",
    "arch": [
        ["AdminLTE 3.2", "Interfaz del negocio", "Laravel Blade", "Misma plantilla base ya disponible en el proyecto"],
        ["Tenant scope", "Aislamiento por negocio", "Global scope + políticas", "Verificación doble: scope y policy"],
        ["Onboarding", "Flujo de afiliación", "State machine", "Estados: draft, submitted, in_review, approved, rejected"],
        ["Catálogo", "Productos y stock", "Livewire", "Validación de imágenes y límites por plan"],
        ["Pedidos", "Ciclo de preparación", "Servicio de pedidos", "Transiciones validadas contra la API"],
        ["Notificaciones", "Avisos al negocio", "Cola + correo/WhatsApp", "Plantillas aprobadas"],
    ],
    "decisions": [
        "<strong>Un negocio = un tenant lógico</strong> dentro del tenant raíz del ecosistema.",
        "<strong>El registro no otorga acceso inmediato:</strong> requiere aprobación administrativa.",
        "<strong>Los límites por plan se aplican en el servidor</strong>, no ocultando botones.",
        "<strong>El panel no crea pedidos:</strong> los recibe del marketplace y de los canales.",
    ],
    "tables": [
        ["<code>business.negocios</code>", "Datos del negocio y estado", "Unicidad de RUC; índice por estado"],
        ["<code>business.miembros_negocio</code>", "Usuarios del negocio y rol", "Único (business_id, user_id)"],
        ["<code>business.documentos_negocio</code>", "Documentos de afiliación", "Estado de verificación; archivo cifrado"],
        ["<code>business.horarios_negocio</code>", "Horarios de atención", "Exclusión de solapamientos por día"],
        ["<code>catalog.productos</code>", "Productos del negocio", "FK negocio; stock con CHECK"],
        ["<code>catalog.variantes_producto</code>", "Variantes y precios", "SKU único por negocio"],
        ["<code>orders.pedidos</code>", "Pedidos recibidos", "Filtrado por business_id"],
    ],
    "data_invariants": [
        "Todo producto pertenece a un negocio y no puede moverse a otro.",
        "El stock se descuenta en la misma transacción que confirma el pedido.",
        "Un negocio rechazado no puede publicar productos ni recibir pedidos.",
    ],
    "endpoints": [
        ["POST", "/api/v1/business/apply", "Solicitud de afiliación", "Pública + throttle + verificación de correo"],
        ["GET", "/api/v1/business/application", "Estado de la solicitud", "Dueño de la solicitud"],
        ["POST", "/api/v1/business/documents", "Cargar documentos", "Solicitud en borrador o enviada"],
        ["GET", "/api/v1/business/me", "Perfil del negocio", "Miembro autenticado"],
        ["PATCH", "/api/v1/business/me", "Editar perfil público", "Rol propietario"],
        ["GET", "/api/v1/business/products", "Catálogo propio", "Miembro autenticado"],
        ["POST", "/api/v1/business/products", "Crear producto", "Permiso catalog.write + límite de plan"],
        ["PATCH", "/api/v1/business/products/{id}", "Editar producto", "Dueño del producto"],
        ["GET", "/api/v1/business/orders", "Pedidos recibidos", "Miembro autenticado"],
        ["POST", "/api/v1/business/orders/{id}/accept", "Aceptar pedido", "Permiso orders.manage"],
        ["POST", "/api/v1/business/orders/{id}/reject", "Rechazar con motivo", "Permiso orders.manage"],
        ["POST", "/api/v1/business/members", "Invitar miembro", "Rol propietario"],
    ],
    "rules": [
        ["BUS-01", "Un negocio no aprobado no aparece en el marketplace ni recibe pedidos.", "Prueba de estado"],
        ["BUS-02", "Cada miembro solo ve datos de su negocio.", "Prueba de enumeración de IDs"],
        ["BUS-03", "El stock nunca queda negativo al confirmar un pedido.", "Prueba de concurrencia"],
        ["BUS-04", "Los límites del plan se validan en servidor.", "Prueba con plan Free al límite"],
        ["BUS-05", "Toda acción sensible (rechazo, baja de producto) exige motivo.", "Validación de request"],
        ["BUS-06", "Los documentos se almacenan cifrados y con acceso auditado.", "Revisión de almacenamiento"],
    ],
    "edge": [
        "Solicitud con RUC duplicado: se detecta y se vincula a la solicitud existente en lugar de duplicar.",
        "Negocio cambia de propietario: se transfiere con confirmación de ambas partes.",
        "Producto sin stock: permanece visible como agotado, no se borra.",
        "Pedido llega cuando el negocio está cerrado: se acepta y se indica que se prepara al abrir.",
        "Documento ilegible: se rechaza con motivo específico y se permite reemplazo.",
    ],
    "tasks": [
        ("Modelar el flujo de afiliación como máquina de estados.", "Máquina + políticas", "1 d", "—"),
        ("Implementar formulario público de solicitud y carga de documentos.", "Flujo de alta", "1.5 d", "T-06.01"),
        ("Implementar revisión y aprobación en el panel administrativo.", "Bandeja de solicitudes", "1 d", "T-06.02"),
        ("Implementar autenticación de negocio y roles internos.", "Auth + RBAC", "1.5 d", "T-06.01"),
        ("Implementar layout AdminLTE y navegación por plan.", "Layout + menú", "1.5 d", "T-06.04"),
        ("Implementar catálogo con imágenes y variantes.", "CRUD completo", "2.5 d", "T-06.05"),
        ("Implementar stock con descuento transaccional.", "Actualización de stock", "1.5 d", "T-06.06"),
        ("Implementar pedidos recibidos y ciclo de preparación.", "Bandeja de pedidos", "2 d", "T-06.06"),
        ("Implementar perfil público con vista previa.", "Editor + preview", "1 d", "T-06.05"),
        ("Pruebas de aislamiento, límites de plan y concurrencia de stock.", "Suite + reporte", "2 d", "T-06.07"),
    ],
    "prompts": [{
        "id": "P-06-B",
        "name": "Panel de negocios multi-tenant",
        "when": "etapa 06, después de E02/E03",
        "role": "Fullstack Laravel Senior con experiencia en SaaS multi-tenant.",
        "context": [
            "Plantilla base disponible: AdminLTE 3.2 en el proyecto.",
            "Planes: Free, Pro, Premium, Gold (límites definidos en E19; aquí solo se validan).",
            "Todo pedido del negocio se entrega con la flota de Thimpson: no hay entrega propia.",
        ],
        "goal": "Entregar onboarding aprobado, RBAC interno, catálogo, pedidos y perfil público con aislamiento total.",
        "files": ["app/Modules/Business/Presentation/Controllers/*", "app/Modules/Business/Domain/*", "resources/views/business/*", "tests/Feature/Business/*"],
        "avoid": ["Permitir registro sin aprobación", "Validar límites de plan solo en la interfaz",
                  "Compartir consultas sin filtro de negocio", "Implementar cobros (E19)"],
        "rules": [
            "Toda consulta filtra por negocio y toda política lo verifica.",
            "El stock se descuenta dentro de la transacción de confirmación del pedido.",
            "Los documentos se almacenan cifrados y con acceso auditado.",
            "Los límites del plan se validan en el servidor con mensaje claro al usuario.",
        ],
        "steps": [
            "Implementa la máquina de estados de la afiliación con sus transiciones.",
            "Implementa el formulario público y la carga de documentos.",
            "Implementa la bandeja de revisión en el panel administrativo.",
            "Implementa auth y roles internos del negocio.",
            "Implementa el layout AdminLTE con navegación condicionada por plan.",
            "Implementa catálogo, variantes, imágenes y stock.",
            "Implementa pedidos recibidos y su ciclo de preparación.",
            "Implementa el perfil público con vista previa y publicación.",
            "Prueba aislamiento, límites y concurrencia de stock.",
        ],
        "verify": ["php artisan test --testsuite=Business", "Prueba de enumeración de IDs entre dos negocios",
                   "Prueba de dos pedidos simultáneos sobre la última unidad", "Verificación de límites por plan"],
        "accept": ["Cero accesos cruzados.", "Afiliación con aprobación obligatoria.",
                   "Stock nunca negativo.", "Onboarding completo en menos de 10 minutos."],
        "output": "Módulos del panel y evidencia de pruebas.",
        "budget": "Sin E07 ni E19. Máximo 45 archivos.",
    }],
    "tests": {
        "unit": ["Transiciones de la afiliación.", "Cálculo de límites por plan.", "Validación de horarios."],
        "integration": ["Negocio no aprobado no publica ni recibe pedidos.", "Miembro sin permiso no edita catálogo.",
                        "Stock se descuenta una sola vez por pedido.", "Documento cifrado y acceso auditado."],
        "stress": ["200 negocios y 20 000 productos: listados &lt; 800 ms.",
                   "50 pedidos simultáneos sobre el último ítem: uno solo confirmado."],
        "acceptance": [
            ("Flujo de afiliación completo.", "Prueba de extremo a extremo"),
            ("Aislamiento entre negocios.", "Prueba de enumeración"),
            ("Catálogo con variantes y stock.", "Verificación funcional"),
            ("Pedidos con ciclo completo.", "Prueba de estados"),
            ("Perfil público con preview.", "Captura y aprobación"),
            ("Límites de plan respetados.", "Prueba con plan Free al límite"),
        ],
    },
    "security": [
        "Verificación de pertenencia en cada política, además del scope.",
        "Documentos en almacenamiento privado con URLs firmadas temporales.",
        "Invitaciones con token de un solo uso y expiración.",
        "Registro de auditoría de altas, bajas y cambios de permisos.",
    ],
    "observ": [
        ["Tiempo de onboarding", "&lt; 10 min", "Medición de flujo"],
        ["Errores de stock", "0", "Conciliación diaria"],
        ["Accesos denegados", "Visible y explicable", "Access log"],
        ["Productos publicados por negocio", "Tendencia semanal", "Reporte"],
    ],
    "business_metrics": ["Negocios activos", "Productos publicados", "Pedidos por negocio"],
    "risks": [
        ["Aislamiento incompleto", "Alta", "Fuga de información comercial entre competidores", "Pruebas de enumeración obligatorias en CI"],
        ["Onboarding burocrático", "Media", "Abandono de negocios nuevos", "Flujo en 3 pasos + datos de ejemplo"],
        ["Stock inconsistente", "Alta", "Sobrevender y perder clientes", "Descuento transaccional con bloqueo"],
    ],
    "dod": [
        "Onboarding completo con aprobación.",
        "Catálogo y pedidos operativos.",
        "Aislamiento probado y auditado.",
        "Límites de plan aplicados en servidor.",
        "Manual del negocio publicado.",
    ],
    "artifacts": ["Código del panel", "Flujo de afiliación", "Suite de pruebas", "Manual del negocio"],
    "nav": [["E07 · Módulos avanzados", "E07_Panel_Negocios_Modulos_Avanzados.html"], ["E09 · Marketplace", "E09_App_Web_Publica_Marketplace.html"], ["E19 · Planes", "E19_Planes_Suscripciones_Facturacion.html"]],
}
S.append(E06)

# ---------------------------------------------------------------------------
E07 = {
    "num": "07",
    "title": "Panel de negocios: inventario avanzado, promociones y reportes",
    "platform": "Plataforma 8 · Panel de Negocios",
    "pill": "P8",
    "repo": "8-ThimpsonExpressPanelNegocios",
    "phase": "Fase 2 · Operación interna",
    "sprint": "Sprints 14–16 (semanas 27–32)",
    "criticality": "Media-alta · diferenciador del plan premium",
    "owner": "Fullstack Laravel + Data",
    "depends": ["E06"],
    "related": ["E09", "E19"],
    "kpi_primary": ("0", "diferencias en conciliación de inventario"),
    "kpi_secondary": ("< 3 s", "reporte de ventas del mes"),
    "rule": "Las funciones avanzadas son la razón por la que un negocio paga un plan superior. Deben "
            "ser medibles, confiables y reversibles: un reporte equivocado destruye más confianza que "
            "una función ausente.",
    "exec": "Con el catálogo básico operando, el negocio necesita control real: saber qué se vendió, "
            "qué falta, qué se está por agotar, qué promoción funcionó y cuánto ganó. Esta etapa "
            "construye el inventario con kardex y alertas, promociones con reglas claras, múltiples "
            "sucursales, reportes exportables y conciliación. Todo se apoya en el kardex creado en E01: "
            "ningún reporte se calcula adivinando, todos se derivan de movimientos registrados. Los "
            "límites por plan se aplican con claridad para que la upgrade sea una decisión informada.",
    "objective": "Añadir al panel de negocios inventario con kardex y alertas, promociones, sucursales, "
                 "reportes confiables y conciliación, respetando los límites de cada plan.",
    "krs": [
        "Kardex completo: toda variación de stock tiene movimiento, motivo y actor.",
        "Alertas de stock mínimo configurables por producto y por sucursal.",
        "Promociones con vigencia, condiciones y tope de uso, aplicadas solo en servidor.",
        "Reportes de ventas, margen y rotación exportables y conciliables con caja.",
        "Soporte de hasta 5 sucursales por negocio en plan Gold.",
        "Conciliación mensual con diferencia cero en las pruebas de extremo a extremo.",
    ],
    "in_scope": [
        "Kardex de inventario con entradas, salidas, ajustes y devoluciones.",
        "Alertas de stock mínimo y sugerencia de reposición.",
        "Promociones: porcentaje, monto fijo, 2x1, combos y cupones internos.",
        "Múltiples sucursales con stock independiente y traspasos.",
        "Reportes: ventas por período, producto, categoría, margen y rotación.",
        "Exportación CSV/PDF y envío programado por correo.",
        "Conciliación de caja y de inventario.",
        "Gestión de proveedores básica para reposición.",
    ],
    "out_scope": [
        "Facturación fiscal del negocio (E19).",
        "Compras automatizadas a proveedores.",
        "Analítica predictiva (fase posterior al lanzamiento).",
    ],
    "interfaces": [
        ["E01", "Consume", "Kardex y movimientos"],
        ["E09", "Provee", "Precios promocionales y disponibilidad"],
        ["E19", "Requiere", "Límite de sucursales por plan"],
        ["E05", "Provee", "Reportes para la consola administrativa"],
    ],
    "diagram": """Compra / ajuste / devolución
        |
        v
   catalog.movimientos_inventario (solo INSERT)
        |
        +--> stock por variante y sucursal
        +--> alertas de mínimo
        +--> reportes de rotación y margen
        |
   Promoción vigente --> precio efectivo --> marketplace (E09)""",
    "arch": [
        ["Kardex", "Registro inmutable de movimientos", "PostgreSQL", "Trigger de stock derivado, nunca edición manual"],
        ["Promociones", "Reglas de precio", "Servicio de precios", "Evaluación en servidor; el cliente solo muestra"],
        ["Sucursales", "Stock separado por ubicación", "Tablas con branch_id", "Traspasos como par de movimientos"],
        ["Reportes", "Agregados confiables", "Vistas materializadas + caché", "Refresco programado y fecha de corte visible"],
        ["Exportación", "CSV/PDF", "Jobs en cola", "Notificación al terminar; nunca bloquear el request"],
    ],
    "decisions": [
        "<strong>El stock es derivado del kardex</strong>, no un número editable a mano.",
        "<strong>Las promociones se evalúan en el servidor</strong> y se registran en el pedido para auditoría.",
        "<strong>Los reportes muestran su fecha de corte</strong> para evitar discusiones por datos 'en vivo'.",
        "<strong>Exportaciones asíncronas</strong> para no tumbar el panel con 100 000 filas.",
    ],
    "tables": [
        ["<code>catalog.movimientos_inventario</code>", "Kardex", "Índice (variant_id, created_at); solo INSERT"],
        ["<code>catalog.niveles_stock</code>", "Stock por variante y sucursal", "CHECK &gt;= 0; actualización transaccional"],
        ["<code>catalog.promociones</code>", "Promociones", "Vigencia y tope de uso"],
        ["<code>catalog.canjes_promocion</code>", "Usos de promoción", "Único por pedido y promoción"],
        ["<code>business.sucursales</code>", "Sucursales", "Límite por plan en servicio"],
        ["<code>analytics.ventas_diarias</code>", "Agregado diario de ventas", "Vista materializada"],
    ],
    "data_invariants": [
        "Ningún ajuste de inventario sin motivo y actor.",
        "Una promoción no puede aplicarse dos veces al mismo pedido.",
        "El stock por sucursal suma exactamente el stock total del negocio.",
    ],
    "endpoints": [
        ["GET", "/api/v1/business/inventory", "Stock por variante y sucursal", "Permiso inventory.view"],
        ["POST", "/api/v1/business/inventory/movements", "Registrar movimiento", "Permiso inventory.manage"],
        ["GET", "/api/v1/business/inventory/alerts", "Alertas de mínimo", "Permiso inventory.view"],
        ["GET", "/api/v1/business/promotions", "Promociones vigentes", "Permiso promotions.view"],
        ["POST", "/api/v1/business/promotions", "Crear promoción", "Permiso promotions.manage + plan"],
        ["GET", "/api/v1/business/branches", "Sucursales", "Permiso branches.view"],
        ["POST", "/api/v1/business/branches/{id}/transfer", "Traspaso entre sucursales", "Permiso inventory.manage"],
        ["GET", "/api/v1/business/reports/sales", "Reporte de ventas", "Permiso reports.view"],
        ["POST", "/api/v1/business/reports/export", "Exportación asíncrona", "Permiso reports.export"],
    ],
    "rules": [
        ["INV-01", "Todo movimiento de inventario tiene tipo, motivo, actor y timestamp.", "Trigger + prueba"],
        ["INV-02", "El stock se deriva; no se edita directamente.", "Revisión de código"],
        ["INV-03", "Una promoción expirada no se aplica aunque el cliente la envíe.", "Prueba con fecha pasada"],
        ["INV-04", "El tope de uso se respeta bajo concurrencia.", "Prueba de 100 canjes simultáneos"],
        ["INV-05", "El reporte declara fecha de corte y fuente.", "Revisión de UI"],
        ["INV-06", "Los límites de sucursales se validan en servidor según plan.", "Prueba con plan Pro"],
    ],
    "edge": [
        "Devolución parcial de un pedido: genera movimiento de entrada vinculado al pedido.",
        "Traspaso interrumpido: se registra como dos movimientos atómicos o ninguno.",
        "Promoción con tope alcanzado justo en el checkout: se rechaza y se muestra precio normal.",
        "Producto agotado en una sucursal pero disponible en otra: se sugiere traspaso.",
    ],
    "tasks": [
        ("Implementar kardex y stock derivado por sucursal.", "Migración + servicio", "2 d", "—"),
        ("Implementar ajustes y devoluciones con motivo.", "Flujo de movimientos", "1.5 d", "T-07.01"),
        ("Implementar alertas de stock mínimo y sugerencias.", "Alertas + panel", "1 d", "T-07.01"),
        ("Implementar promociones y su evaluación en servidor.", "Motor de promociones", "2 d", "T-07.01"),
        ("Implementar sucursales y traspasos.", "CRUD + traspasos", "1.5 d", "T-07.01"),
        ("Implementar reportes de ventas, margen y rotación.", "Vistas + filtros", "2 d", "T-07.04"),
        ("Implementar exportación asíncrona CSV/PDF.", "Job + notificación", "1 d", "T-07.06"),
        ("Implementar conciliación de inventario y caja.", "Reporte de conciliación", "1.5 d", "T-07.06"),
        ("Pruebas de concurrencia de promociones y traspasos.", "Suite + reporte", "1.5 d", "T-07.04"),
    ],
    "prompts": [{
        "id": "P-07-B",
        "name": "Inventario avanzado, promociones y reportes",
        "when": "etapa 07, después de E06",
        "role": "Backend Senior con experiencia en retail e inventarios.",
        "context": [
            "Kardex ya definido en E01; no lo reemplaces por un campo de stock editable.",
            "Planes: Free, Pro, Premium, Gold. Sucursales múltiples solo en Gold.",
        ],
        "goal": "Entregar kardex, alertas, promociones, sucursales, reportes y conciliación con consistencia demostrada.",
        "files": ["app/Modules/Catalog/Domain/Inventario/*", "app/Modules/Catalog/Domain/Promociones/*", "app/Modules/Ops/Domain/Reportes/*", "tests/Feature/Inventory/*"],
        "avoid": ["Permitir edición directa de stock", "Calcular promociones en el cliente",
                  "Generar reportes bloqueando el request", "Ignorar la sucursal en los movimientos"],
        "rules": [
            "Stock derivado de movimientos con bloqueo de fila en la transacción.",
            "Promociones evaluadas y registradas en el pedido.",
            "Reportes con fecha de corte y fuente visibles.",
            "Exportaciones en cola con notificación al finalizar.",
        ],
        "steps": [
            "Implementa movimientos y stock por sucursal con CHECK y transacción.",
            "Implementa ajustes, devoluciones y traspasos atómicos.",
            "Implementa alertas de mínimo y sugerencia de reposición.",
            "Implementa el motor de promociones con vigencia, condiciones y tope.",
            "Implementa reportes con vistas materializadas y filtros.",
            "Implementa exportación asíncrona y conciliación.",
            "Prueba concurrencia de canjes y consistencia de traspasos.",
        ],
        "verify": ["php artisan test --testsuite=Inventory", "Prueba de 100 canjes simultáneos",
                   "Conciliación de stock contra kardex", "Reporte de ventas conciliado con caja"],
        "accept": ["Cero diferencias de conciliación.", "Tope de promoción respetado.",
                   "Stock nunca negativo.", "Reportes bajo 3 s."],
        "output": "Módulos y evidencia de conciliación.",
        "budget": "Máximo 30 archivos.",
    }],
    "tests": {
        "unit": ["Cálculo de precio promocional.", "Rotación y margen.", "Reglas de traspaso."],
        "integration": ["Kardex cuadra con stock en todo momento.", "Devolución genera entrada vinculada.",
                        "Promoción expirada rechazada.", "Límite de sucursales por plan."],
        "stress": ["100 canjes simultáneos de una promoción con tope 10.", "100 000 movimientos: reporte &lt; 3 s."],
        "acceptance": [
            ("Kardex íntegro y auditable.", "Conciliación con diferencia cero"),
            ("Alertas funcionando.", "Prueba con stock mínimo"),
            ("Promociones con tope respetado.", "Prueba de concurrencia"),
            ("Reportes exportables.", "CSV y PDF generados"),
            ("Sucursales y traspasos.", "Prueba de traspaso atómico"),
        ],
    },
    "security": [
        "Reportes filtrados por negocio y sucursal autorizada.",
        "Exportaciones con enlace firmado y expiración.",
        "Auditoría de ajustes de inventario y canjes manuales.",
    ],
    "observ": [
        ["Diferencias de conciliación", "0 por mes", "Reporte mensual"],
        ["Duración de exportación", "&lt; 60 s para 100 000 filas", "Job metrics"],
        ["Canjes rechazados por tope", "Visible", "Métrica de promociones"],
    ],
    "business_metrics": ["Rotación de inventario", "Margen por categoría", "Uso de promociones"],
    "risks": [
        ["Reportes inconsistentes con caja", "Alta", "Pérdida de confianza del negocio", "Conciliación automatizada y fecha de corte"],
        ["Promociones mal aplicadas", "Media", "Pérdida de margen", "Evaluación en servidor + registro en pedido"],
        ["Kardex editado a mano", "Alta", "Inventario sin valor probatorio", "Tabla inmutable y permisos restringidos"],
    ],
    "dod": [
        "Kardex, alertas y sucursales operativos.",
        "Promociones con tope y vigencia probadas.",
        "Reportes conciliados y exportables.",
        "Pruebas de concurrencia en verde.",
    ],
    "artifacts": ["Módulos de inventario", "Motor de promociones", "Reportes", "Acta de conciliación"],
    "nav": [["E06 · Núcleo del panel", "E06_Panel_Negocios_Laravel.html"], ["E09 · Marketplace", "E09_App_Web_Publica_Marketplace.html"], ["E19 · Planes", "E19_Planes_Suscripciones_Facturacion.html"]],
}
S.append(E07)

# ---------------------------------------------------------------------------
E08 = {
    "num": "08",
    "title": "App Web Pública: base, SEO, accesibilidad y suscripción",
    "platform": "Plataforma 4 · App Web Pública",
    "pill": "P4",
    "repo": "4-ThimpsonExpressAppWeb",
    "phase": "Fase 3 · Cara al público",
    "sprint": "Sprints 17–19 (semanas 33–38)",
    "criticality": "Alta · primera impresión y captación",
    "owner": "Frontend Senior + SEO + Diseño",
    "depends": ["E02", "E03"],
    "related": ["E09", "E10", "E11"],
    "kpi_primary": ("< 2.5 s", "LCP en 4G móvil"),
    "kpi_secondary": ("≥ 95", "Lighthouse en rendimiento y accesibilidad"),
    "rule": "La web pública es la cara comercial del ecosistema y debe funcionar en el peor dispositivo "
            "y la peor red del cliente real: un teléfono de gama media en Ocotal con datos móviles "
            "inestables. Si no carga rápido ahí, no existe.",
    "exec": "La web pública se construye desde cero en <code>4-ThimpsonExpressAppWeb\\</code>, con la "
            "plantilla de referencia en "
            "<code>Plantillas_Referencia\\AppWeb_Publica_Servicio_Express_Thimpson_Plantilla_Base_Referencia\\</code>. "
            "Recibe al cliente, explica los servicios, muestra precios base y lo lleva a pedir. También "
            "es la puerta de entrada de negocios que quieren afiliarse y de personas que quieren subastar. "
            "La tecnología se elige de forma quirúrgica para que la web hable con el panel administrativo, "
            "el panel de negocios y la app cliente, sincronice la misma información y mantenga el flujo de "
            "datos eficiente. La base es Laravel con Blade y render en servidor para SEO real, diseño "
            "mobile-first, accesibilidad WCAG 2.2 AA, formularios con validación en ambos lados, y un "
            "sistema de suscripción que permite al visitante crear su cuenta. Se incluye el andamiaje de "
            "contenidos que E11 convertirá en CMS programable. Números de contacto públicos: Claro "
            "+505 8415 9112 y Tigo +505 8593 2295.",
    "objective": "Construir la base de la App Web Pública con rendimiento, SEO, accesibilidad, "
                 "formularios de captación y flujo de suscripción, lista para recibir marketplace, "
                 "subastas y CMS.",
    "krs": [
        "LCP &lt; 2.5 s en 4G móvil simulado; Lighthouse ≥ 95 en rendimiento, accesibilidad y SEO.",
        "WCAG 2.2 AA: navegación por teclado, contraste, foco visible y textos alternativos.",
        "Todas las páginas indexables con metadatos, Open Graph y datos estructurados de negocio local.",
        "Flujo de suscripción completo: registro, verificación de correo, login y recuperación.",
        "Formularios de contacto y de afiliación con validación doble y anti-spam.",
        "Cero errores de consola y cero layout shift perceptible (CLS &lt; 0.1).",
    ],
    "in_scope": [
        "Arquitectura Blade + Livewire con componentes reutilizables.",
        "Home, servicios, precios base, cómo funciona, cobertura, contacto (Claro +505 8415 9112, Tigo +505 8593 2295), FAQ.",
        "Diseño mobile-first y sistema de espaciado tipográfico.",
        "SEO técnico: sitemap, robots, canonical, metadatos por ruta, JSON-LD.",
        "Accesibilidad: estructura semántica, contraste, foco, formularios etiquetados.",
        "Suscripción: registro, verificación, login, recuperación, perfil básico.",
        "Formularios de captación y de afiliación con anti-spam.",
        "Analítica de producto con consentimiento.",
        "Horario de operación de los riders de entrega en motocicleta visible en home, contacto, cobertura y pie de página: lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00 (America/Managua); los negocios afiliados muestran su propio horario.",
        "Fuera de horario: se muestra un mensaje con los horarios de atención y no se permite enviar la solicitud; se sugiere reintentar el siguiente día hábil.",
        "A partir de las 20:45 se evalúa la carga de los riders activos y el tiempo restante para no comprometer entregas ni sobrecargar; si no hay capacidad, se notifica al usuario que su solicitud no se procesará y se explica la razón.",
    ],
    "out_scope": [
        "Marketplace y checkout (E09).",
        "Subastas (E10).",
        "CMS programable (E11).",
        "Chatbot web (E15).",
        "Atención de solicitudes de entrega en motocicleta fuera del horario de los riders; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E02", "Consume", "Servicios, precios, registro"],
        ["E09/E10/E11", "Habilita", "Rutas y componentes base"],
        ["E15", "Integra", "Contenedor del chatbot"],
        ["E22", "Cumple", "Consentimiento y política de datos"],
    ],
    "diagram": """Visitante
   |
   +--> Home (servicios, precios, CTA)
   +--> Servicios / Cobertura / FAQ
   +--> Suscripción --> cuenta --> área de cliente
   +--> Afiliación de negocio --> E06
   +--> [contenedor chatbot E15]
   |
   v
Blade renderizado en servidor (SEO) + Livewire (interacción)
   |
   v
API E02 --> PostgreSQL""",
    "arch": [
        ["Blade", "Render en servidor", "Laravel", "Contenido indexable sin depender de JS"],
        ["Livewire + Alpine", "Interactividad puntual", "Livewire 4", "Sin SPA; menos peso y menos estados"],
        ["Tailwind", "Sistema de diseño utilitario", "Tailwind 4", "Purga en producción; tokens de color centralizados"],
        ["Imágenes", "Peso controlado", "WebP/AVIF + srcset", "Carga diferida bajo el pliegue"],
        ["SEO", "Indexación correcta", "Sitemap + JSON-LD", "Metadatos por ruta y canonical"],
        ["Analítica", "Medición con consentimiento", "Proveedor con consent mode", "Sin cookies antes del consentimiento"],
    ],
    "decisions": [
        "<strong>Render en servidor, no SPA.</strong> El SEO y el rendimiento en gama media mandan.",
        "<strong>Mobile-first real:</strong> se diseña a 360 px y se escala, no al revés.",
        "<strong>Sin fuentes externas bloqueantes.</strong> Tipografía del sistema o autoalojada.",
        "<strong>El contenido es dato, no código:</strong> desde el inicio se modela para E11.",
    ],
    "tables": [
        ["<code>cms.paginas_cms</code>", "Páginas y sus metadatos", "Slug único; estado; SEO"],
        ["<code>core.usuarios</code>", "Cuentas de cliente", "Verificación de correo obligatoria"],
        ["<code>cms.plantillas_formulario</code>", "Formularios base", "Slug y versión"],
        ["<code>cms.envios_formulario</code>", "Envíos", "Estado, origen, anti-spam"],
        ["<code>core.consentimientos</code>", "Consentimientos", "Versión de política y fecha"],
    ],
    "data_invariants": [
        "Ninguna cuenta opera sin correo verificado.",
        "Ningún formulario se procesa sin token anti-spam válido.",
        "Toda página pública tiene título, descripción y canonical únicos.",
    ],
    "endpoints": [
        ["GET", "/", "Home con servicios y precios", "Pública"],
        ["GET", "/servicios/{slug}", "Detalle de servicio", "Pública"],
        ["GET", "/cobertura", "Zonas de operación", "Pública"],
        ["POST", "/registro", "Crear cuenta", "Pública + throttle"],
        ["GET", "/verificar/{token}", "Verificar correo", "Pública"],
        ["POST", "/contacto", "Formulario de contacto", "Pública + anti-spam"],
        ["GET", "/afiliacion", "Formulario de negocio", "Pública"],
        ["GET", "/sitemap.xml", "Mapa del sitio", "Pública"],
    ],
    "rules": [
        ["WEB-01", "Toda página pública es indexable salvo las marcadas como privadas.", "Revisión de metadatos"],
        ["WEB-02", "Ningún formulario se envía sin validación en servidor.", "Prueba con payload inválido"],
        ["WEB-03", "El foco de teclado siempre es visible.", "Revisión manual + axe"],
        ["WEB-04", "Ninguna imagen supera 200 KB sin justificación.", "Auditoría de recursos"],
        ["WEB-05", "No se cargan cookies de analítica antes del consentimiento.", "Prueba de red en incógnito"],
        ["WEB-06", "Todo canal público muestra el horario de operación de los riders de entrega vigente en America/Managua (y el horario propio de cada negocio afiliado).", "Revisión de páginas y prueba de cambio de hora"],
    ],
    "edge": [
        "Red 3G intermitente: la página debe ser usable antes de que cargue todo el JS.",
        "Usuario con lector de pantalla: el flujo de registro es completable sin ratón.",
        "Correo ya registrado: mensaje claro sin revelar si la cuenta existe (seguridad).",
        "Enlace de verificación expirado: opción de reenviar sin perder los datos.",
    ],
    "tasks": [
        ("Configurar Laravel, Tailwind y sistema de componentes base.", "Layout y tokens", "1.5 d", "—"),
        ("Construir Home con propuesta de valor, servicios y precios base.", "Home completa", "2 d", "T-08.01"),
        ("Construir páginas de servicios, cobertura y FAQ.", "Páginas internas", "2 d", "T-08.02"),
        ("Implementar SEO técnico y JSON-LD.", "Sitemap, metadatos, LocalBusiness", "1.5 d", "T-08.02"),
        ("Implementar accesibilidad AA y auditoría axe.", "Informe de accesibilidad", "1.5 d", "T-08.02"),
        ("Implementar registro, verificación, login y recuperación.", "Flujo de cuenta", "2 d", "T-08.01"),
        ("Implementar formularios de contacto y afiliación con anti-spam.", "Formularios operativos", "1.5 d", "T-08.06"),
        ("Implementar consentimiento y analítica.", "Banner + eventos", "1 d", "T-08.02"),
        ("Optimizar imágenes, fuentes y Core Web Vitals.", "Reporte Lighthouse", "1.5 d", "T-08.02"),
        ("Pruebas en dispositivos y redes lentas.", "Matriz de dispositivos", "1.5 d", "T-08.09"),
    ],
    "prompts": [{
        "id": "P-08-B",
        "name": "Base de la web pública con SEO y accesibilidad",
        "when": "etapa 08",
        "role": "Frontend Senior con especialidad en SEO técnico y accesibilidad.",
        "context": [
            "Público real: Ocotal y zona norte de Nicaragua, mayoría en Android de gama media con datos móviles.",
            "Precios base: C$40 mandado, delivery y encomienda por parada; resto de servicios con precio manual del CEO.",
            "Contactos oficiales: Claro +505 8415 9112 y Tigo +505 8593 2295.",
            "Horario de riders: lunes a sábado 09:00-22:00 y domingo 09:00-17:00 (America/Managua). Fuera de horario se muestra mensaje con horarios y no se permite enviar la solicitud; a partir de las 20:45 se valida la carga de riders.",
        ],
        "goal": "Entregar la base de la web pública: páginas, SEO, accesibilidad y flujo de cuenta, con rendimiento medido en móvil.",
        "files": ["resources/views/public/*", "resources/css/*", "routes/web.php", "app/Modules/CMS/Presentation/Controllers/Publico/*", "tests/Feature/Public/*"],
        "avoid": ["SPA o framework pesado", "Fuentes externas bloqueantes", "Texto de relleno sin aprobar",
                  "Ocultar precios base en imágenes"],
        "rules": [
            "Render en servidor; JS solo para interacción.",
            "Todas las imágenes en WebP/AVIF con width/height explícitos.",
            "Formularios con etiquetas, mensajes de error asociados y validación en servidor.",
            "Contraste mínimo 4.5:1 en texto normal.",
        ],
        "steps": [
            "Configura Laravel, Tailwind y los componentes base de layout.",
            "Construye Home, servicios, cobertura, FAQ y contacto.",
            "Implementa metadatos, canonical, sitemap, robots y JSON-LD LocalBusiness.",
            "Implementa registro, verificación de correo, login y recuperación.",
            "Implementa formularios con anti-spam y validación doble.",
            "Implementa consentimiento y analítica condicionada.",
            "Optimiza recursos y mide Core Web Vitals en móvil.",
            "Audita accesibilidad y entrega el informe.",
        ],
        "verify": ["Lighthouse móvil ≥ 95 en rendimiento, accesibilidad y SEO", "axe-core sin errores críticos",
                   "Prueba de registro completo con correo verificado", "Prueba de formulario con payload inválido"],
        "accept": ["LCP &lt; 2.5 s en 4G simulada.", "Ninguna página sin metadatos únicos.",
                   "Flujo de cuenta completo.", "Cero cookies antes del consentimiento."],
        "output": "Páginas, reporte Lighthouse y auditoría de accesibilidad.",
        "budget": "Máximo 40 archivos. Sin marketplace ni subastas.",
    }],
    "tests": {
        "unit": ["Validación de formularios.", "Generación de metadatos por ruta.", "Normalización de teléfonos."],
        "integration": ["Registro con verificación obligatoria.", "Formulario inválido rechazado en servidor.",
                        "Sitemap incluye solo páginas públicas.", "Consentimiento bloquea analítica."],
        "stress": ["1 000 visitas concurrentes: TTFB &lt; 400 ms con caché.",
                   "Formulario bajo ataque de spam: tasa de bloqueo &gt; 99% sin falsos positivos altos."],
        "acceptance": [
            ("Core Web Vitals en verde.", "Reporte Lighthouse con fecha"),
            ("Accesibilidad AA verificada.", "Informe axe + revisión manual"),
            ("SEO técnico completo.", "Sitemap, metadatos y JSON-LD"),
            ("Flujo de suscripción funcional.", "Prueba de extremo a extremo"),
            ("Formularios protegidos.", "Prueba de spam y validación"),
        ],
    },
    "security": [
        "CSRF en todos los formularios; tokens de un solo uso en verificación.",
        "Honeypot + rate limit + validación semántica contra spam.",
        "Sin revelar existencia de cuentas en recuperación de contraseña.",
        "Cumplimiento de consentimiento antes de cualquier cookie no esencial.",
    ],
    "observ": [
        ["LCP", "&lt; 2.5 s en 4G", "CrUX / Lighthouse"],
        ["CLS", "&lt; 0.1", "Web Vitals"],
        ["Tasa de conversión de registro", "Tendencia", "Analítica con consentimiento"],
        ["Errores JS en producción", "&lt; 0.1% de sesiones", "Sentry"],
    ],
    "business_metrics": ["Visitas orgánicas", "Solicitudes de servicio", "Registros completados", "Afiliaciones iniciadas"],
    "risks": [
        ["Sitio lento en redes reales", "Alta", "Pérdida de clientes antes de conocer el servicio", "Presupuesto de rendimiento y medición móvil obligatoria"],
        ["Contenido desactualizado", "Media", "Precios o servicios incorrectos", "Contenido como dato y CMS en E11"],
        ["Formularios usados para spam", "Media", "Saturación del equipo y costos", "Anti-spam multicapa y límites"],
    ],
    "dod": [
        "Páginas base y flujo de cuenta completos.",
        "Lighthouse y axe con resultados adjuntos.",
        "SEO técnico verificado.",
        "Formularios con anti-spam operativo.",
        "Contenido aprobado por el CEO.",
    ],
    "artifacts": ["Vistas y componentes", "Reporte Lighthouse", "Informe de accesibilidad", "Sitemap", "Guía de contenido"],
    "nav": [["E09 · Marketplace", "E09_App_Web_Publica_Marketplace.html"], ["E11 · CMS", "E11_App_Web_Publica_CMS_Formularios.html"], ["E15 · Chatbot web", "E15_Chatbot_Web_IA.html"]],
}
S.append(E08)

# ---------------------------------------------------------------------------
E09 = {
    "num": "09",
    "title": "App Web Pública: marketplace y checkout con delivery obligatorio",
    "platform": "Plataforma 4 · App Web Pública",
    "pill": "P4",
    "repo": "4-ThimpsonExpressAppWeb",
    "phase": "Fase 3 · Cara al público",
    "sprint": "Sprints 19–21 (semanas 37–42)",
    "criticality": "Crítica · aquí se genera ingreso del marketplace",
    "owner": "Fullstack + Producto + Pagos",
    "depends": ["E06", "E07", "E08"],
    "related": ["E12", "E17", "E19"],
    "kpi_primary": ("< 8%", "abandono en checkout"),
    "kpi_secondary": ("100%", "pedidos con entrega Thimpson"),
    "rule": "El marketplace no es una tienda independiente: es el escaparate del ecosistema. Todo "
            "pedido confirmado genera automáticamente una orden de entrega de Thimpson; no existe la "
            "opción de entrega propia ni de retiro sin registro.",
    "exec": "El marketplace convierte la web pública en un canal comercial real: el visitante descubre "
            "negocios, explora catálogos, arma un carrito, paga y recibe en su casa con la flota de "
            "Thimpson. Es el flujo con más dinero en juego y el que más se rompe si se improvisa: "
            "precios que cambian entre el carrito y el pago, stock que se sobrevende, pedidos pagados "
            "sin orden de entrega. Esta etapa construye el embudo completo con precios congelados al "
            "confirmar, reserva de stock transaccional, creación automática de la orden de entrega y "
            "seguimiento en vivo. Se integra con E17 para asignación y con E19 para comisiones.",
    "objective": "Construir el marketplace público con búsqueda, catálogo, carrito, checkout, pago y "
                 "generación automática de la orden de entrega, con precios y stock consistentes.",
    "krs": [
        "Búsqueda con resultados relevantes en &lt; 300 ms sobre 20 000 productos.",
        "Checkout en 3 pasos con abandono &lt; 8% medido en piloto.",
        "Precio congelado al confirmar: ningún cambio posterior altera el total pagado.",
        "100% de pedidos con orden de entrega creada en la misma transacción.",
        "Reserva de stock que impide sobreventa bajo concurrencia.",
        "Seguimiento del pedido en vivo con estados claros para el cliente.",
    ],
    "in_scope": [
        "Búsqueda y filtros por categoría, negocio, precio y disponibilidad.",
        "Página de negocio y de producto con información completa.",
        "Carrito persistente para invitado y para usuario autenticado.",
        "Checkout: dirección, método de pago, resumen y confirmación.",
        "Cálculo de envío según reglas de servicio (C$40 por parada).",
        "Creación automática de la orden de entrega y vínculo con el pedido.",
        "Seguimiento del pedido y notificaciones de estado.",
        "Reseñas verificadas posteriores a la entrega.",
        "Comisiones del marketplace registradas para E19.",
    ],
    "out_scope": [
        "Pujas y subastas (E10).",
        "Facturación fiscal completa (E19).",
        "Logística de asignación (E17) — se consume su contrato.",
        "Aceptar pedidos de entrega en motocicleta fuera del horario de los riders: el checkout se bloquea y muestra el horario; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
    ],
    "interfaces": [
        ["E06/E07", "Consume", "Catálogo, stock y promociones"],
        ["E17", "Invoca", "Creación y asignación de la orden de entrega"],
        ["E19", "Provee", "Líneas de comisión por pedido"],
        ["E18", "Consume", "Notificaciones y seguimiento en vivo"],
    ],
    "diagram": """Descubrir --> Producto --> Carrito --> Checkout --> Pago
                                              |             |
                                              |             +--> comprobante
                                              v
                                    Transacción única:
                                    1. congelar precios
                                    2. descontar stock
                                    3. crear pedido marketplace
                                    4. crear orden de entrega
                                    5. registrar comisión
                                              |
                                              v
                                    [Despacho E17] --> conductor --> entrega --> reseña""",
    "arch": [
        ["Búsqueda", "Descubrimiento de productos", "PostgreSQL full-text + pg_trgm", "Índice GIN; sin motor externo en esta fase"],
        ["Carrito", "Persistencia del interés", "Sesión + tabla", "Se fusiona al iniciar sesión"],
        ["Checkout", "Confirmación transaccional", "Servicio de checkout", "Una transacción para todo el pedido"],
        ["Pagos", "Cobro y conciliación", "Pasarela + webhook", "Nunca se confirma pedido sin pago válido o contra entrega aprobado"],
        ["Entrega", "Orden logística", "Servicio de órdenes", "Se crea siempre, sin excepción"],
        ["Seguimiento", "Visibilidad para el cliente", "Reverb + polling de respaldo", "Estados claros en español"],
    ],
    "decisions": [
        "<strong>Precio congelado en la confirmación:</strong> se guarda una copia del precio en la línea del pedido.",
        "<strong>Reserva de stock con bloqueo de fila</strong> y liberación por expiración si el pago no se completa.",
        "<strong>Pago contra entrega permitido</strong> con límite por cliente para reducir fricción en efectivo.",
        "<strong>Pago en efectivo con evidencia:</strong> el conductor registra el cobro en <code>orders.pagos</code> (método efectivo) con foto del comprobante y GPS de entrega; la conciliación esperado vs entregado se valida en la liquidación (ADR-027).",
        "<strong>La comisión se registra al confirmar</strong>, no al entregar, y se ajusta si hay devolución.",
    ],
    "tables": [
        ["<code>orders.carritos</code> / <code>orders.items_carrito</code>", "Carrito", "Expiración 7 días"],
        ["<code>orders.pedidos</code>", "Pedido del marketplace", "Tipo marketplace; FK a negocio"],
        ["<code>orders.items_pedido</code>", "Líneas con precio congelado", "Guarda precio unitario y total"],
        ["<code>orders.pagos</code>", "Pagos y estados", "Idempotente por referencia externa"],
        ["<code>orders.pedidos_entrega</code>", "Vínculo con la orden logística", "Único por pedido"],
        ["<code>orders.resenas</code>", "Reseñas verificadas", "Solo tras entrega; una por pedido"],
        ["<code>billing.comisiones</code>", "Comisión por pedido", "Porcentaje según plan"],
        ["<code>billing.liquidaciones_negocio</code>", "Liquidación del negocio", "Comisiones acumuladas por período"],
    ],
    "data_invariants": [
        "La suma de líneas más envío equivale al total pagado, siempre.",
        "Un pedido no existe sin su orden de entrega asociada.",
        "Una reseña solo puede crearse con un pedido entregado del mismo cliente.",
        "El stock reservado se libera si el pago falla o expira.",
    ],
    "endpoints": [
        ["GET", "/marketplace", "Listado con filtros", "Pública"],
        ["GET", "/marketplace/buscar", "Búsqueda con relevancia", "Pública"],
        ["GET", "/negocio/{slug}", "Página del negocio", "Pública"],
        ["GET", "/producto/{slug}", "Detalle de producto", "Pública"],
        ["POST", "/carrito/items", "Agregar al carrito", "Pública con sesión"],
        ["PATCH", "/carrito/items/{id}", "Actualizar cantidad", "Dueño del carrito"],
        ["POST", "/checkout/confirm", "Confirmar pedido", "Autenticado + Idempotency-Key"],
        ["POST", "/checkout/payment/webhook", "Webhook de pasarela", "Firma verificada"],
        ["GET", "/pedido/{code}", "Seguimiento", "Dueño o código + verificación"],
        ["POST", "/pedido/{code}/review", "Crear reseña", "Cliente del pedido entregado"],
    ],
    "rules": [
        ["MKT-01", "Todo pedido confirmado crea orden de entrega en la misma transacción.", "Prueba de atomicidad"],
        ["MKT-02", "El precio pagado no cambia aunque el negocio lo modifique después.", "Prueba de congelamiento"],
        ["MKT-03", "No se puede vender más stock del disponible.", "Prueba de concurrencia"],
        ["MKT-04", "El envío se calcula por parada según reglas del servicio.", "Prueba de cálculo"],
        ["MKT-05", "Un pedido pagado no se cancela sin reembolso o autorización administrativa.", "Prueba de flujo"],
        ["MKT-06", "La comisión se registra al confirmar y se revierte con la devolución.", "Conciliación"],
        ["MKT-07", "El checkout rechaza pedidos de entrega en motocicleta fuera del horario de los riders con mensaje de horario.", "Prueba con reloj fuera de horario"],
    ],
    "edge": [
        "El negocio cambia el precio mientras el cliente está en el carrito: se avisa y se actualiza antes de pagar.",
        "Pago aprobado pero webhook llega tarde: el pedido queda 'en verificación' y se reconcilia.",
        "Cliente pide a dos negocios: se generan dos órdenes de entrega o una con dos paradas según regla.",
        "Producto agotado al confirmar: se rechaza con alternativa, nunca se sobrevende.",
        "Entrega fallida: se reprograma y se informa; el reembolso aplica según política.",
    ],
    "tasks": [
        ("Implementar búsqueda y filtros con índices GIN.", "Búsqueda funcional", "2 d", "—"),
        ("Implementar páginas de negocio y producto.", "Vistas completas", "1.5 d", "T-09.01"),
        ("Implementar carrito para invitado y usuario.", "Carrito persistente", "1.5 d", "T-09.02"),
        ("Implementar checkout con congelamiento de precios.", "Checkout en 3 pasos", "2.5 d", "T-09.03"),
        ("Integrar pasarela de pago y webhook idempotente.", "Pago operativo", "2.5 d", "T-09.04"),
        ("Implementar creación automática de orden de entrega.", "Vínculo transaccional", "1.5 d", "T-09.04"),
        ("Implementar seguimiento en vivo del pedido.", "Vista de seguimiento", "1.5 d", "T-09.05"),
        ("Implementar reseñas verificadas.", "Reseñas con moderación", "1 d", "T-09.06"),
        ("Implementar comisiones para facturación.", "Registro de comisión", "1 d", "T-09.06"),
        ("Pruebas de concurrencia, atomicidad y carga del checkout.", "Suite + reporte", "2 d", "T-09.05"),
    ],
    "prompts": [{
        "id": "P-09-B",
        "name": "Marketplace y checkout con entrega obligatoria",
        "when": "etapa 09, después de E06/E07/E08",
        "role": "Fullstack Senior con experiencia en e-commerce y pagos.",
        "context": [
            "Cada pedido debe generar una orden de entrega de Thimpson: es regla del negocio, no una opción.",
            "Envío: C$40 por parada para mandado, delivery y encomienda.",
            "Planes de negocio definen comisión; E19 la factura.",
        ],
        "goal": "Implementar descubrimiento, carrito, checkout, pago y entrega automática con integridad total.",
        "files": ["app/Modules/Orders/Domain/Marketplace/*", "app/Modules/Orders/Domain/Checkout/*", "resources/views/marketplace/*", "tests/Feature/Marketplace/*"],
        "avoid": ["Confirmar pedido sin orden de entrega", "Recalcular precio después del pago",
                  "Sobreventa por falta de bloqueo", "Confiar en el monto enviado por el cliente"],
        "rules": [
            "Confirmación en una sola transacción: precios, stock, pedido, entrega y comisión.",
            "Idempotency-Key obligatoria en la confirmación.",
            "Webhook de pago verificado y procesado de forma idempotente.",
            "El total se calcula siempre en servidor.",
        ],
        "steps": [
            "Implementa búsqueda con full-text y pg_trgm.",
            "Implementa páginas de negocio y producto con stock real.",
            "Implementa carrito persistente y su fusión al iniciar sesión.",
            "Implementa checkout con dirección, envío y resumen.",
            "Integra la pasarela y el webhook idempotente.",
            "Crea la orden de entrega y la comisión en la misma transacción.",
            "Implementa seguimiento y reseñas verificadas.",
            "Prueba concurrencia, pago tardío y atomicidad.",
        ],
        "verify": ["php artisan test --testsuite=Marketplace", "Prueba de dos compras simultáneas de la última unidad",
                   "Prueba de webhook duplicado", "Verificación de que cada pedido tiene orden de entrega"],
        "accept": ["Cero pedidos sin entrega.", "Cero sobreventa.", "Total pagado igual a suma de líneas.",
                   "Webhook duplicado no duplica el pedido."],
        "output": "Embudo completo y evidencia de pruebas.",
        "budget": "Máximo 45 archivos. Sin subastas.",
    }],
    "tests": {
        "unit": ["Cálculo de envío por parada.", "Totales con promociones.", "Relevancia de búsqueda."],
        "integration": ["Pedido confirmado crea orden de entrega.", "Pago fallido libera stock.",
                        "Precio congelado tras cambio del negocio.", "Reseña solo tras entrega."],
        "stress": ["200 compras simultáneas de la última unidad: una sola confirmada.",
                   "1 000 búsquedas por minuto: p95 &lt; 300 ms."],
        "acceptance": [
            ("Embudo completo funcional.", "Prueba de extremo a extremo"),
            ("Entrega automática garantizada.", "Consulta de integridad"),
            ("Sin sobreventa.", "Reporte de concurrencia"),
            ("Seguimiento en vivo.", "Prueba con pedido real"),
            ("Comisiones registradas.", "Conciliación con E19"),
        ],
    },
    "security": [
        "PCI: no se almacenan datos de tarjeta; solo referencias de la pasarela.",
        "Verificación de firma en webhooks y ventana de tiempo.",
        "Prevención de manipulación de precios y de envío.",
        "Límite de compras contra entrega por cliente e IP.",
    ],
    "observ": [
        ["Abandono en checkout", "&lt; 8%", "Embudo de eventos"],
        ["Latencia de búsqueda", "p95 &lt; 300 ms", "Métrica por endpoint"],
        ["Pagos fallidos", "&lt; 3%", "Pasarela + logs"],
        ["Pedidos sin entrega", "0", "Consulta de integridad programada"],
    ],
    "business_metrics": ["GMV", "Ticket promedio", "Conversión de visita a pedido", "Comisión generada"],
    "risks": [
        ["Sobreventa por concurrencia", "Alta", "Clientes molestos y reembolsos", "Bloqueo de fila + reserva con expiración"],
        ["Pedido pagado sin entrega", "Alta", "Pérdida directa y reputación", "Transacción única + consulta de integridad"],
        ["Pasarela con caídas", "Media", "Pérdida de ventas", "Reintentos, contra entrega y mensaje claro"],
    ],
    "dod": [
        "Embudo completo probado de punta a punta.",
        "Atomicidad pedido-entrega demostrada.",
        "Pruebas de concurrencia en verde.",
        "Comisiones conciliadas con E19.",
        "Política de devoluciones publicada.",
    ],
    "artifacts": ["Código del marketplace", "Integración de pago", "Suite de pruebas", "Reporte de carga", "Política de devoluciones"],
    "nav": [["E10 · Subastas", "E10_App_Web_Publica_Subastas.html"], ["E17 · Asignación", "E17_Motor_Asignacion_Logistica.html"], ["E19 · Facturación", "E19_Planes_Suscripciones_Facturacion.html"]],
}
S.append(E09)
