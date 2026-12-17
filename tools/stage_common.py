"""
stage_common.py - Bloques transversales que todos los documentos de etapa comparten.

Se definen UNA vez para que las 24 etapas digan exactamente lo mismo sobre
protocolo de prompts, economía de tokens, estrategia de pruebas, reglas de
evidencia y puertas de calidad. Si cambia una politica, se cambia aquí.
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from versiones import LAREVEL, PHP, TAILWIND, BOOTSTRAP
from ds import table

PROMPT_PROTOCOL = """
<h3>Protocolo de sesión con OpenCode</h3>
<ol>
<li><strong>Verifica la configuración de OpenCode del entorno antes de ejecutar.</strong> Lee su AGENTS.md, reglas de buenas prácticas, estilo de código y convenciones de comentarios de documentación, y respétalas además de las de este corpus; si contradicen, reporta la contradicción antes de continuar.</li>
<li><strong>Una etapa por sesión.</strong> Abre una sesión nueva por prompt. El historial largo es
el principal enemigo de la precisión y el principal consumidor de tokens.</li>
<li><strong>Contexto por referencia, no por pegado.</strong> Indica archivos concretos
(<code>@app/Services/...</code>) en lugar de pegar código. El agente lee lo que necesita; pegar
código duplica el contexto y lo desactualiza.</li>
<li><strong>Primero reconocimiento, después escritura.</strong> Exige un breve plan (máximo 10
líneas) y la lista de archivos que se tocarán antes de cualquier edición.</li>
<li><strong>Un prompt, un objetivo.</strong> Si necesitas dos cosas distintas, son dos prompts.
Mezclar "implementa" con "refactoriza" produce diffs inrevisables.</li>
<li><strong>Verificación al final del prompt.</strong> Todo prompt termina con comandos exactos
que el agente debe ejecutar y con el formato del resumen final.</li>
<li><strong>Si el agente se desvía, se detiene.</strong> No se corrige sobre la marcha con diez
mensajes: se cierra la sesión y se relanza el prompt con el alcance más estrecho.</li>
</ol>
"""

TOKEN_RULES = """
<h3>Economía de tokens (reglas para escribir prompts)</h3>
<ul>
<li><strong>Regla del 60/40.</strong> El prompt debe ser 60% restricciones y contratos, 40% contexto.
El relleno narrativo es lo primero que sobra.</li>
<li><strong>Prohibido pegar el documento completo.</strong> Se pasan identificadores, rutas y
contratos; nunca las 15 secciones del documento.</li>
<li><strong>Vocabulario estable.</strong> Usa los mismos nombres que el modelo de datos
(<code>orders</code>, <code>orders.paradas_pedido</code>, <code>dispatch_offers</code>). La ambigüedad de
nombres cuesta tokens en correcciones.</li>
<li><strong>Presupuesto declarado.</strong> Fija un techo (por ejemplo, "no más de 400 líneas
netas nuevas"). Los límites explícitos reducen la sobreproducción.</li>
<li><strong>Salida acotada.</strong> Pide diff y resumen, no la reimpresión de archivos completos.</li>
<li><strong>Sin duplicar reglas.</strong> Las reglas globales viven en <code>AGENTS.md</code>; en el
prompt solo se citan las que esta tarea necesita.</li>
</ul>
"""

TEST_STRATEGY = """
<h3>Política de pruebas del ecosistema</h3>
<ul>
<li><strong>Pirámide invertida controlada:</strong> muchas pruebas de regla de negocio (rápidas), pruebas
de integración contra PostgreSQL real para repositorios y transacciones, y pocas pruebas E2E de los
flujos que mueven dinero o estados.</li>
<li><strong>Prohibido mockear la base de datos</strong> en pruebas de integración: los errores
reales aparecen en constraints, transacciones y bloqueos, no en el mock.</li>
<li><strong>Cada bug corregido deja una prueba de regresión</strong> nombrada con el ID del incidente.</li>
<li><strong>Pruebas de concurrencia obligatorias</strong> en: pujas, asignación de órdenes, webhooks de
pago, creación de órdenes y cualquier contador de inventario.</li>
<li><strong>Umbral de calidad:</strong> 85% de cobertura global, 90% en lógica financiera y acceso a
datos. La cobertura es un piso, no una meta.</li>
<li><strong>Datos de prueba deterministas</strong> con factories y seeds versionados; nada de datos
reales de clientes en entornos de prueba.</li>
</ul>
"""

EVIDENCE_RULES = """
<h3>Regla de evidencia</h3>
<p>Una afirmación sin evidencia se trata como falsa. Cada entregable se acompaña de: ruta del archivo,
comando ejecutado y salida (o captura) que demuestra el resultado. La bitácora registra commit,
fecha, responsable y estado. La documentación se actualiza en el mismo commit que el código: si la
documentación va después, no va.</p>
"""

NOT_DONE = """
<div class="callout warn"><b>Lo que no se acepta como prueba.</b> "Debería funcionar", una captura sin
fecha, un test comentado, un <code>skip</code> sin issue asociado, o un resultado de estrés estimado
en lugar de medido. Si no hay medición, se reporta como no verificado.</div>
"""

OBS_RULES = """
<h3>Reglas de observabilidad</h3>
<ul>
<li><strong>Todo request tiene <code>request_id</code></strong> y aparece en logs estructurados JSON.</li>
<li><strong>Logs con nivel correcto:</strong> <code>error</code> solo para fallos que requieren acción
humana; el resto es ruido que encarece el diagnóstico.</li>
<li><strong>Sin datos personales en logs</strong> (teléfono, correo, dirección, documento). Se enmascaran.</li>
<li><strong>Alertas accionables:</strong> cada alerta apunta a un runbook de <code>R08</code>. Alerta sin
runbook se elimina o se documenta.</li>
<li><strong>Retención:</strong> métricas 90 días, logs 30 días, trazas 7 días, auditoría 5 años.</li>
</ul>
"""

PLATFORM_MAP = table(
    ["#", "Plataforma", "Repositorio", "Usuario principal", "Función"],
    [
        ["P1", "Base de datos", "1-ThimpsonExpressDB", "Motor interno", "Fuente única de verdad relacional"],
        ["P2", "API REST + Gateway", "2-ThimpsonExpressAPI", "Todas las plataformas", "Contratos, reglas y seguridad"],
        ["P3", "Panel Administrativo", "3-ThimpsonExpressPanelAdministrativo", "Cuerpo administrativo / CEO", "Control total del ecosistema"],
        ["P4", "App Web Pública", "4-ThimpsonExpressAppWeb", "Público, negocios, postores", "Servicios, marketplace, subastas, CMS"],
        ["P5", "App Cliente", "5-ThimpsonExpressAppCliente", "Cliente final", "Misma oferta que la web, en móvil"],
        ["P6", "App Conductor", "6-ThimpsonExpressAppConductor", "Riders y socios conductores", "Carga de trabajo y ganancias"],
        ["P7", "App Negocios", "7-ThimpsonExpressAppNegocios", "Negocios afiliados", "Gestión móvil del negocio"],
        ["P8", "Panel de Negocios", "8-ThimpsonExpressPanelNegocios", "Negocios afiliados", "Catálogo, stock y plan"],
    ],
)

GLOBAL_STACK = table(
    ["Capa", "Decisión", "Justificación"],
    [
        ["Backend", f"Laravel {LAREVEL['version']} + PHP {PHP['version']}", f"Ecosistema maduro, ORM robusto, colas y scheduler incluidos. Soporte hasta {LAREVEL['soporte_hasta']} / {PHP['soporte_hasta']}"],
        ["Base de datos", "PostgreSQL 16 + PostGIS", "Integridad transaccional, geoespacial, particiones, RLS"],
        ["Caché y colas", "Redis 7 + Horizon", "Colas confiables, locks distribuidos, caché de lectura"],
        ["Tiempo real", "Laravel Reverb (WebSocket)", "Autoalojado, sin costo por conexión, control total"],
        ["Web pública", "Blade + Livewire 4 + Alpine.js + Tailwind", "SEO real, render en servidor, islas de interactividad; Livewire 4 reduce JS, Alpine cubre micro-interacciones, Tailwind acelera UI. Se elige sobre SPA React/Vue porque el público objetivo (Nicaragua, gama media/baja) necesita carga rápida y indexación real en Google; la interactividad rica se resuelve con Livewire sin duplicar estado en el cliente."],
        ["Móvil", "React Native + Expo", "Un código para Android e iOS, entrega OTA"],
        ["Panel de negocios", "Laravel + AdminLTE 3.2", "Continuidad visual con lo ya construido"],
        ["IA conversacional", "LLM + RAG sobre catálogo", "Respuestas ancladas a datos reales, no inventadas"],
        ["WhatsApp", "WhatsApp Cloud API (Meta)", "Oficial, sin intermediarios, plantillas aprobadas"],
        ["Observabilidad", "OpenTelemetry + Sentry + Prometheus", "Trazas, errores y métricas en un solo lugar"],
    ],
)


# ---------------------------------------------------------------------------
# Politicas extendidas (esteroides) - mapas, tiempo real, GPS, IA, PHP moderno
# ---------------------------------------------------------------------------

MAPS_REALTIME_POLICY = """
<h3>Política de mapas y tiempo real (transversal)</h3>
<ul>
<li><strong>Un solo mapa por vista operativa.</strong> No se duplican mapas en el mismo panel: el mapa principal
es el de <code>dispatch</code> y los demás consumen su estado por canales.</li>
<li><strong>Dónde se muestra mapa en el panel administrativo (solo estas vistas):</strong>
  (1) Despacho en vivo (riders, órdenes activas, ofertas, zonas, incidentes);
  (2) Detalle de orden (origen/destino, rider asignado, traza bajo demanda);
  (3) Perfil de rider (última posición, historial de la jornada bajo demanda);
  (4) Cobertura/zonas de servicio (configuración, solo lectura + edición de polígonos);
  (5) Incidentes (ubicación del incidente y del rider).
  En el resto del panel (usuarios, negocios, catálogo, facturación, CMS, métricas) NO hay mapa.</li>
<li><strong>Actividades que SÍ se pintan en tiempo real:</strong> posición de riders/socios conductores
 (cada 5 s o al moverse &gt; 20 m), estado de órdenes activas, ofertas de despacho pendientes,
 zonas de servicio y alertas de incidente.</li>
<li><strong>Actividades que NO se pintan en tiempo real (costo/batería):</strong> historial completo de traza
 (se consulta bajo demanda), métricas agregadas (polling cada 30 s), catálogo y CMS.</li>
<li><strong>Tecnología de mapa:</strong> MapLibre GL JS (web) y react-native-maps con proveedor OSM/Mapbox
 según costo; clusters por densidad, WebGL, sin tiles propietarios cuando no sea necesario.</li>
<li><strong>Privacidad:</strong> la posición del rider solo se comparte con el cliente mientras la orden está
 activa; se deja de compartir al entregar; se retiene 90 días y luego se agrega/anonimiza.</li>
<li><strong>Fallback sin conexión:</strong> última posición conocida + ETA recalculado al reconectar; nunca se
 bloquea la UI por falta de tiles.</li>
</ul>
"""

IA_ASSIGNMENT_POLICY = """
<h3>Política de asignación por IA (motor de despacho)</h3>
<ul>
<li><strong>Objetivo del modelo:</strong> minimizar tiempo de entrega y balancear carga, no maximizar
 throughput a costa del rider.</li>
<li><strong>Señales de entrada:</strong> distancia real (PostGIS), carga activa del rider, rating, historial
 de aceptación, tipo de vehículo, zona, hora del día, clima (opcional), prioridad del servicio.</li>
<li><strong>Restricciones duras (no negociables):</strong> rider a &lt;= 3.5 km del origen; máximo 3 órdenes
 activas por rider; solo riders en turno; solo riders con documentos vigentes.</li>
<li><strong>Estrategia:</strong> filtro duro por restricciones → scoring heurístico (v1) → modelo ML (v2 con
 datos del piloto). El modelo ML nunca reemplaza las restricciones duras.</li>
<li><strong>Oferta al rider:</strong> push con tiempo de aceptación (60 s); si rechaza o expira, se ofrece al
 siguiente candidato; máximo 3 ofertas por orden antes de escalar a humano.</li>
<li><strong>Auditoría:</strong> cada decisión de asignación se registra con el score y las features usadas,
 para explicabilidad y reentrenamiento.</li>
<li><strong>Fairness:</strong> rotación para evitar que un rider acumule toda la carga; penalización suave por
 rechazo, no bloqueo.</li>
</ul>
"""

PHP_MODERN_STANDARDS = """
<h3>Estándares PHP modernos (Laravel 13.45 / PHP 8.5.12)</h3>
<ul>
<li><strong>PHP 8.5.12:</strong> readonly classes, typed class constants, json_validate, Random/Randomizer;
 usar atributos (<code>#[...]</code>) en lugar de docblocks cuando exista equivalente.</li>
<li><strong>Laravel 13.45:</strong> estructura esbelta (sin Kernel.php), middleware en bootstrap/app.php,
 comandos en routes/console.php, health check en /up, configuración por defecto mínima.</li>
<li><strong>Tipado estricto:</strong> <code>declare(strict_types=1)</code> en todo archivo PHP; sin
 <code>mixed</code> salvo casos justificados; DTOs con constructor promotion y readonly.</li>
<li><strong>Seguridad:</strong> FormRequest para toda entrada; políticas (Policies) y Gates; hashing con
 Argon2id; CSRF en web; Sanctum para API; CORS explícito; rate limiting por ruta.</li>
<li><strong>Base de datos:</strong> Eloquent con casts (AsEnumCollection, AsArrayObject), scopes, transacciones
 con <code>DB::transaction</code>, bloqueo pesimista cuando haya concurrencia.</li>
<li><strong>Colas:</strong> jobs con <code>$tries</code>, <code>$backoff</code>, <code>$timeout</code> y
 middleware de rate limit; jobs idempotentes; Horizon supervisa.</li>
<li><strong>Observabilidad:</strong> logs estructurados JSON con contexto (request_id, tenant_id, user_id);
 sin datos personales; OpenTelemetry para trazas.</li>
<li><strong>Calidad:</strong> PHPStan nivel 8/9, Laravel Pint, Pest o PHPUnit, cobertura mínima 85%.</li>
</ul>
"""

USER_TABLE_COMPATIBILITY = """
<h3>Compatibilidad con la tabla <code>users</code> existente</h3>
<ul>
<li><strong>Regla:</strong> no se renombra ni se elimina la tabla <code>users</code> existente; se migra por
 adición de columnas (additive migration) y se conserva el ID original como <code>usuario_heredado_id</code>
 cuando difiera del nuevo UUID.</li>
<li><strong>Columnas a agregar (si no existen):</strong> <code>uuid</code> (UUID v7, único),
 <code>tenant_id</code> (FK), <code>telefono</code>, <code>idioma_local</code>, <code>zona_horaria</code>,
 <code>estado</code> (enum), <code>ultimo_acceso_at</code>, <code>deleted_at</code>, <code>created_at</code>,
 <code>updated_at</code>.</li>
<li><strong>Mapeo de roles:</strong> los roles existentes se migran a Spatie Permission; se mantiene una tabla
 de mapeo <code>user_role_mappings</code> para auditoría de la migración.</li>
<li><strong>Contraseñas:</strong> se conservan los hashes si usan bcrypt/argon2; si usan MD5/SHA1 se fuerza
 reset de contraseña con notificación.</li>
<li><strong>Verificación:</strong> prueba de migración en staging con copia anonimizada de producción antes
 de aplicar en producción; rollback documentado.</li>
<li><strong>Si hay que cambiar la tabla:</strong> se hace en una migración dedicada con ventana de mantenimiento,
 respaldo previo y script de reversión; nunca se edita una migración ya aplicada.</li>
</ul>
"""

PUBLIC_SERVICE_REQUESTS = """
<h3>Solicitudes de servicio del público (funcionalidades clave)</h3>
<ul>
<li><strong>Tipos de servicio:</strong> mandado, delivery, encomienda, viaje expreso, transporte, acarreo y
 mudanza; cada uno con flujo propio (paradas, ítems, peso/volumen, pasajeros).</li>
<li><strong>Solicitud express:</strong> origen/destino, tipo de vehículo, número de pasajeros, notas; precio
 calculado por paradas (C$40/parada) o manual según tipo.</li>
<li><strong>Seguimiento:</strong> estado en vivo, posición del rider en mapa, ETA, prueba de entrega (foto/firma).</li>
<li><strong>Reprogramación y cancelación:</strong> ventanas de cancelación sin costo, reasignación si el rider
 no llega.</li>
<li><strong>Pago:</strong> en efectivo o digital; comprobante; propina opcional.</li>
<li><strong>Calificación:</strong> rating bilateral cliente↔rider con comentario moderado.</li>
<li><strong>Historial:</strong> todas las solicitudes del cliente con filtros y reorden.</li>
</ul>
"""

EXTENSIBILITY_RULES = """
<h3>Reglas de extensibilidad (obligatorias en toda etapa)</h3>
<p>Estas reglas existen para que la plataforma crezca por adición y no por reescritura. Se verifican en
revisión de código; un PR que las viola se rechaza aunque funcione.</p>
<ol>
<li><strong>Abierto/cerrado.</strong> Agregar un tipo de servicio, un proveedor de pago, un canal de
 notificación o un tipo de bloque de CMS no puede exigir modificar el núcleo: se registra en un
 <em>registro de extensión</em> (config o tabla de códigos) y se implementa contra una interfaz.</li>
<li><strong>Dependencias en una sola dirección.</strong> Presentación → Aplicación → Dominio ←
 Infraestructura. El Dominio no conoce Laravel, HTTP, Eloquent ni el mapa. La infraestructura
 implementa interfaces del dominio; nunca al revés.</li>
<li><strong>Un módulo, un dueño del dato.</strong> Solo el módulo propietario escribe sus tablas. Los
 demás leen a través de su contrato (servicio de aplicación o evento).</li>
<li><strong>Contratos antes que implementación.</strong> Toda funcionalidad nueva define primero su
 contrato de entrada/salida (DTO + evento) y después el código.</li>
<li><strong>Aditivo por defecto.</strong> Cambios de esquema, API y eventos son aditivos. Si requieren
 ruptura: migración expand/contract, versión nueva y periodo de coexistencia.</li>
<li><strong>Sin lógica de negocio en controladores, componentes de UI ni jobs.</strong> Controladores
 orquestan; jobs encolan; la regla vive en el dominio y tiene prueba propia.</li>
<li><strong>Idempotencia y reintento.</strong> Todo consumidor de webhook, job de cola y operación que
 mueva dinero debe ser idempotente por clave explícita.</li>
<li><strong>Observabilidad por defecto.</strong> Cada caso de uso emite log estructurado con
 <code>request_id</code>, <code>tenant_id</code> y resultado; sin datos personales.</li>
<li><strong>Feature flag para lo incompleto.</strong> Lo que no está listo se despliega apagado
 (<code>config/flags.php</code>), nunca en rama eterna.</li>
<li><strong>Presupuesto de cambio.</strong> Si una tarea obliga a tocar más de 3 módulos, el diseño está
 mal: se replantea antes de escribir código.</li>
</ol>
"""

DB_TABLE_NAMING = """
<h3>Convención de nombres de tablas y campos (obligatoria)</h3>
<ul>
<li><strong>Esquema por dominio</strong> (core, geo, business, catalog, orders, fleet, auction, cms, chat,
 billing, notifications, dispatch, analytics, support, ops).</li>
<li><strong>Tablas:</strong> plural, snake_case (<code>orders.paradas_pedido</code>, <code>fleet.ubicaciones_conductor</code>).</li>
<li><strong>PK:</strong> <code>id</code> bigint interno; <code>uuid</code> UUID v7 público.</li>
<li><strong>FK:</strong> <code>{tabla_singular}_id</code>.</li>
<li><strong>Tenant:</strong> <code>tenant_id</code> UUID NOT NULL + RLS.</li>
<li><strong>Dinero:</strong> <code>{concepto}_centavos</code> bigint.</li>
<li><strong>Estados:</strong> enum nativo PG snake_case.</li>
<li><strong>Fechas:</strong> created_at, updated_at, deleted_at, published_at, expires_at (timestamptz).</li>
<li><strong>Geo:</strong> <code>geom geography(Point,4326)</code> + GiST.</li>
<li><strong>Auditoría:</strong> created_by, updated_by (uuid).</li>
<li><strong>Índices:</strong> idx_{tabla}_{columnas}; únicos uq_{tabla}_{columnas}.</li>
<li><strong>Constraints:</strong> chk_{tabla}_{regla}.</li>
</ul>
"""
