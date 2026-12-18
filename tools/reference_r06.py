"""
reference_r06.py - R06 Playbook de prompts para OpenCode.

Un prompt de este corpus no es una frase: es un contrato ejecutable. Este módulo
define la anatomía obligatoria (14 bloques), las plantillas canónicas por tipo de
tarea y las condiciones de parada. Todo prompt generado por render_stage.py hereda
la misma base (baseline, fronteras, stop, post-tarea) desde stage_common/render.
"""

from ds import page, section, table, ul, ol, callout, kpis, e, prompt_card
import sys
sys.path.insert(0, ".")
from versiones import LAREVEL, PHP, TAILWIND, BOOTSTRAP

BASELINE_BASE = [
    "Configuración de OpenCode con la que se va a trabajar: lee su AGENTS.md, reglas de buenas prácticas, estilo de código y convenciones de comentarios de documentación, y respétalas además de las de este corpus.",
    "<code>AGENTS.md</code> (reglas permanentes y prohibiciones).",
    "<code>R11_Blueprint_Ingenieria_Extensibilidad.html</code> (capas, estructura y puntos de extensión).",
    "<code>R02_Contratos_API.html</code> y <code>R03_Diccionario_Datos.html</code> (nombres ya decididos).",
    "<code>memory/PROJECT_MEMORY.md</code> y <code>memory/OPEN_QUESTIONS.md</code> (estado y supuestos).",
]

BOUNDARY_BASE = [
    "Verifica y respeta la configuración de OpenCode del entorno (buenas prácticas, estilo de código, comentarios de documentación); si contradice estas fronteras, reporta la contradicción antes de continuar.",
    "Solo se modifican las rutas listadas en ALCANCE; cualquier otra ruta requiere autorización.",
    "No se leen ni escriben tablas de otro módulo fuera de la API o de su servicio de aplicación.",
    "Los cambios de esquema y de contrato son aditivos; una ruptura exige versión nueva.",
    "No se editan migraciones ya aplicadas, ni se reescribe el historial de git.",
]

STOP_BASE = [
    "Verifica la configuración de OpenCode del entorno antes de ejecutar; detente y reporta si sus reglas contradicen las de este corpus.",
    "Detente si falta un archivo, si no compila o si el contrato contradice el documento.",
    "Detente y propone plan si el cambio excede 12 archivos o 3 módulos.",
    "Detente ante una prueba en rojo por causa externa: no la comentes ni la omitas.",
    "No inventes requisitos: registra la duda y aplica el supuesto mas conservador.",
]

POST_BASE = [
    "Verifica que el código resultante respeta las reglas de OpenCode del entorno (estilo y comentarios de documentación) además de las de este corpus.",
    "Actualiza <code>memory/PROJECT_MEMORY.md</code> en el mismo commit.",
    "Registra la bitácora con fecha, cambio, comando y resultado.",
    "Actualiza <code>R01</code> si cambio el alcance o la superficie de API.",
]


def _prompt(pid, name, when, role, goal, files, steps, verify, accept,
            avoid=None, rules=None, budget=None, output=None, context=None):
    """Construye un prompt completo aplicando los bloques heredados."""
    _steps = list(steps or [])
    _step0 = ("Verifica la configuración de OpenCode con la que se va a trabajar (reglas de buenas "
              "prácticas, estilo de código y comentarios de documentación) y aplícala junto con AGENTS.md; "
              "reporta cualquier contradicción antes de escribir código.")
    if _step0 not in _steps:
        _steps = [_step0] + _steps
    return {
        "id": pid,
        "name": name,
        "when": when,
        "role": role,
        "baseline": BASELINE_BASE,
        "context": context or [
            "Ecosistema Servicio Express Thimpson (Ocotal, Nicaragua).",
            "8 repositorios, monolito modular, multi-tenant con tenant_id + RLS.",
            "Laravel 13.45 / PHP 8.5.12 (parcheado contra php2shell), PostgreSQL 18.3 + PostGIS 3.7.0, Redis 7, Reverb, React Native + Expo.",
            "Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en español de Nicaragua con notación camelCase; interfaz y documentación también en español de Nicaragua.",
        ],
        "goal": goal,
        "files": files,
        "avoid": avoid or [
            "Microservicios, colas nuevas o dependencias no aprobadas en AGENTS.md.",
            "SQL crudo sin bindings, secretos en el repositorio o datos personales en logs.",
            "Refactors de archivos fuera del alcance para 'aprovechar el viaje'.",
        ],
        "boundary": BOUNDARY_BASE,
        "rules": rules or [
            "Contrato primero: define DTO, ruta y evento antes de implementar.",
            "La regla de negocio vive en el dominio y tiene prueba propia.",
            "Toda escritura multi-tabla va en una transacción.",
            "Idempotencia obligatoria en webhooks, jobs y operaciones con dinero.",
        ],
        "steps": _steps,
        "verify": verify,
        "accept": accept,
        "stop": STOP_BASE,
        "post": POST_BASE,
        "output": output or ("Diff resumido por archivo, comandos ejecutados con su salida y lista de "
                             "lo que quedo fuera de alcance."),
        "budget": budget or ("Máximo 12 archivos y 400 líneas netas. Si se excede, divide la tarea y "
                             "pide confirmacion antes de continuar."),
    }


TEMPLATES = [
    _prompt(
        "PB-01", "Arranque de repositorio (scaffold verificable)",
        "primera sesión de cualquier repositorio, antes de la primera funcionalidad",
        "Staff Engineer con experiencia en modular y monorepos de 8 servicios.",
        "Dejar el repositorio con esqueleto compilable, estructura modular, health check y CI en verde, "
        "sin lógica de negocio.",
        [
            "composer.json, bootstrap/app.php, config/*.php, routes/api.php, routes/console.php",
            "app/Modules/{Core,Identity,Orders,Fleet,Catalog,Billing}/ (capas Domain/Application/Infrastructure)",
            ".github/workflows/ci.yml, .env.example, phpstan.neon, pint.json, .editorconfig",
        ],
        [
            "Crea el esqueleto Laravel 13.45 y pública la configuración base (sin secretos reales).",
            "Crea los módulos con la estructura de R11: Domain/, Application/, Infrastructure/.",
            "Agrega el endpoint GET /up (health) y un comando app:doctor que verifique DB y Redis.",
            "Configura CI en matriz PHP 8.5.12 con Pint, PHPStan nivel 8, tests y escaneo de secretos.",
            "Declara en .env.example TODAS las variables con comentario y valor de ejemplo inerte.",
            "Ejecuta la verificación completa y detente si algo queda en rojo.",
        ],
        [
            "composer install --no-interaction",
            "php artisan about",
            "./vendor/bin/pint --test",
            "./vendor/bin/phpstan analyse --level=8 --memory-limit=1G",
            "php artisan test",
            "gitleaks detect --no-git --source . || true  (reportar hallazgos, no silenciar)",
        ],
        [
            "Los seis comandos de verificación terminan en verde (o con hallazgos reportados).",
            "GET /up responde 200 con JSON {status: ok}.",
            "No existe lógica de negocio ni migración de dominio.",
            "El arbol de carpetas coincide exactamente con el de R11 sección 02.",
        ],
    ),
    _prompt(
        "PB-02", "Rebanada vertical de funcionalidad (feature end-to-end)",
        "cuando hay que construir una funcionalidad completa dentro de una etapa",
        "Backend Senior del dominio correspondiente, con criterio de producción.",
        "Implementar una sola funcionalidad de punta a punta (contrato, datos, regla, prueba) sin tocar "
        "otros módulos.",
        [
            "app/Modules/<Modulo>/Domain/, Application/, Infrastructure/, Presentation/ (solo lo nuevo)",
            "database/migrations/ (aditiva), routes/api.php (una ruta nueva)",
            "tests/Unit/, tests/Feature/, tests/Integration/",
        ],
        [
            "Lee el contrato de la etapa y el diccionario de datos; lista los nombres exactos que usaras.",
            "Escribe el DTO y la interfaz del caso de uso; no implementes todavia.",
            "Crea la migración aditiva con índices y constraints nombrados segun R03.",
            "Implementa la accion de dominio y su repositorio; sin lógica en el controlador.",
            "Expone la ruta con FormRequest, Policy y respuesta con request_id.",
            "Emite el evento de dominio por outbox dentro de la misma transacción.",
            "Escribe prueba unitaria de la regla, de integración contra PostgreSQL real y de concurrencia.",
            "Ejecuta verificación y entrega el diff por archivo.",
        ],
        [
            "php artisan test --filter=<NombreDelCaso>",
            "./vendor/bin/phpstan analyse --level=8",
            "./vendor/bin/pint --test",
            "php artisan migrate --pretend  (confirmar que la migración es aditiva)",
            "Ejecuta dos veces la prueba de concurrencia para descartar intermitencia.",
        ],
        [
            "Existe una prueba que falla si se rompe la regla de negocio.",
            "La ruta nueva devuelve errores con code, message, details y request_id.",
            "La operación es idempotente ante reintento con la misma Idempotency-Key.",
            "No se modifico ningun archivo de otro módulo.",
        ],
        rules=[
            "Contrato primero: DTO, ruta y evento definidos antes del código.",
            "La regla vive en Domain; el controlador solo orquesta.",
            "Migración aditiva: nunca rename ni drop en el mismo cambio.",
            "Idempotencia por clave explícita en todo lo que crea dinero u ordenes.",
        ],
    ),
    _prompt(
        "PB-03", "Agregar un punto de extensión (nuevo tipo, proveedor o canal)",
        "cuando el negocio pide una variante nueva de algo que ya existe",
        "Arquitecto de Software con experiencia en diseño abierto/cerrado.",
        "Agregar la variante nueva sin modificar el núcleo: registro, interfaz, implementación, flag y prueba.",
        [
            "config/extensions.php (registro) y app/Modules/<Modulo>/Domain/Contracts/",
            "app/Modules/<Modulo>/Infrastructure/<NuevaVariante>/",
            "tests/Unit/Extensions/ y docs/ del módulo",
        ],
        [
            "Identifica en R11 sección 05 el punto de extensión y su interfaz; no la cambies sin ADR.",
            "Registra la variante en config/extensions.php con su clave estable en snake_case.",
            "Implementa la interfaz; prohibido usar if/switch sobre el tipo dentro del núcleo.",
            "Enciende la variante detras de un feature flag apagado por defecto.",
            "Agrega prueba de contrato que TODAS las variantes deben cumplir.",
            "Documenta como se agrega la siguiente variante en docs/ del módulo.",
        ],
        [
            "php artisan test --filter=Extensión",
            "./vendor/bin/phpstan analyse --level=8",
            "grep -R 'switch' app/Modules/<Modulo>/Domain  (debe estar vacio)",
            "php artisan config:cache && php artisan about",
        ],
        [
            "El núcleo no contiene ningun condicional nuevo por tipo.",
            "La variante nueva pasa la misma prueba de contrato que las existentes.",
            "Desactivar el flag deja el sistema exactamente como antes.",
            "Agregar una tercera variante solo requiere un archivo nuevo y una línea de registro.",
        ],
    ),
    _prompt(
        "PB-04", "Cambio de esquema sin ruptura (expand / contract)",
        "cuando una columna o tabla debe cambiar y ya hay datos o clientes en producción",
        "DBA y Backend Senior trabajando juntos.",
        "Aplicar el cambio de esquema en dos despliegues sin detener el servicio ni romper clientes.",
        [
            "database/migrations/ (dos migraciones: expand y contract)",
            "app/Modules/<Modulo>/Infrastructure/Persistence/",
            "tests/Integration/Migrations/",
        ],
        [
            "Fase expand: agrega columnas/tablas nuevas nullable, índices y backfill idempotente por lotes.",
            "Adapta el código para escribir en ambos lados y leer del nuevo, con fallback.",
            "Despliega y verifica durante al menos una ventana de trafico real.",
            "Fase contract: solo en un cambio posterior, elimina el lado viejo con respaldo previo.",
            "Documenta el rollback exacto de cada fase y prueba el de la fase expand.",
        ],
        [
            "php artisan migrate --pretend  (revisar SQL generado)",
            "php artisan migrate && php artisan migrate:rollback --step=1  (en staging)",
            "Prueba de backfill: ejecutar dos veces y verificar que no duplica filas.",
            "EXPLAIN de las consultas que usan el índice nuevo.",
        ],
        [
            "El despliegue expand no rompe ninguna versión anterior de la API.",
            "El backfill es idempotente y reanudable.",
            "Existe un rollback probado y documentado.",
            "La fase contract queda en un ticket separado, no en este cambio.",
        ],
        budget="Dos migraciones y hasta 8 archivos. Sin cambios de UI.",
    ),
    _prompt(
        "PB-05", "Corregir un bug con prueba de regresion",
        "cuando hay un incidente o un comportamiento incorrecto reportado",
        "Ingeniero de diagnóstico: primero reproduce, después corrige, nunca al reves.",
        "Reproducir el fallo con una prueba que falle, corregir la causa raiz y dejar la prueba como escudo.",
        [
            "tests/Regression/ (prueba nueva nombrada con el ID del incidente)",
            "solo el archivo de producción que contiene la causa raiz",
        ],
        [
            "Reproduce el fallo con una prueba que falle por la razon correcta; pega la salida.",
            "Identifica la causa raiz y escribela en una línea antes de tocar código.",
            "Aplica el parche mínimo; prohibido refactorizar de paso.",
            "Verifica que la prueba nueva pasa y que el resto de la suite sigue verde.",
            "Registra el incidente, la causa y la mitigacion en la bitácora.",
        ],
        [
            "La prueba nueva falla antes del parche (evidencia) y pasa después.",
            "Suite completa en verde: php artisan test / npm test.",
            "./vendor/bin/phpstan analyse --level=8",
        ],
        [
            "Existe una prueba de regresion nombrada con el ID del incidente.",
            "El diff de producción es el mínimo posible.",
            "No se debilito ninguna asercion existente.",
        ],
        budget="Máximo 3 archivos y 80 líneas netas.",
    ),
    _prompt(
        "PB-06", "Auditoria de PR y veredicto de cierre",
        "antes de fusionar un PR grande o de cerrar una etapa",
        "Tech Lead Auditor y Red Team. Tono implacable, sin cortesias.",
        "Demostrar que el cambio es seguro, mantenible y operable, o bloquear el cierre con evidencia.",
        ["Todo el arbol del repositorio afectado", "El documento de la etapa como contrato"],
        [
            "Verifica autorizacion por tenant en cada endpoint nuevo o modificado.",
            "Busca N+1, consultas sin índice, escrituras sin transacción y carreras de concurrencia.",
            "Revisa idempotencia, reintentos y manejo de errores de cada contrato externo.",
            "Contrasta cada criterio de aceptación con su evidencia real en el repositorio.",
            "Emite veredicto: APTO, APTO CON CONDICIONES o NO APTO, con bloqueantes numerados.",
        ],
        [
            "EXPLAIN de las consultas de mayor volumen, anexado.",
            "Lista de endpoints con su control de tenant y su Policy.",
            "./vendor/bin/phpstan analyse --level=8 y suite completa.",
        ],
        [
            "Cero hallazgos bloqueantes abiertos.",
            "Todo riesgo alto tiene mitigacion verificada.",
            "La bitácora refleja el estado real, sin afirmaciones sin evidencia.",
        ],
        avoid=["Aprobar por cortesia", "Reportar como probado algo solo compilado",
               "Sugerir refactors fuera del alcance de la etapa"],
        output="Tabla: Gravedad | Archivo/línea | Hallazgo | Solucion propuesta | Estado.",
    ),
]


def build_R06(stages):
    body = section("00", "Por qué este documento es un contrato", f"""
<p>OpenCode no falla por falta de inteligencia: falla por prompts ambiguos. Un prompt de una línea
obliga al agente a adivinar alcance, archivos, convenciones y criterio de exito. Este playbook
convierte cada instrucción en un contrato ejecutable con 14 bloques obligatorios, plantillas por tipo
de tarea y condiciones de parada.</p>
{kpis([("14", "bloques por prompt"), ("6", "plantillas canónicas"), ("24", "packs de etapa"),
       ("0", "prompts sin verificación")])}
{callout("Regla de oro: si el prompt no declara BASE DE LECTURA, ARCHIVOS AUTORIZADOS y Verificación, "
         "no se envia. Un prompt sin verificación es un deseo, y un deseo no es ingenieria.", "rule")}
""")

    body += section("01", "Anatomía obligatoria (14 bloques, en orden)", f"""
<p>El orden importa: el modelo pondera mas lo que esta al principio y al final. Por eso el rol y la
base de lectura abren, y las condiciones de parada y la post-tarea cierran.</p>
{ol([
    "<strong>ROL:</strong> quien actua, con que seniority y que sesgo profesional.",
    "<strong>BASE DE LECTURA OBLIGATORIA:</strong> archivos exactos que debe leer antes de escribir.",
    "<strong>CONTEXTO PERMANENTE:</strong> hechos que no cambian (stack, repos, reglas de negocio fijas).",
    "<strong>OBJETIVO:</strong> una sola cosa medible, en una frase.",
    "<strong>ALCANCE Y ARCHIVOS AUTORIZADOS:</strong> rutas exactas que puede crear o modificar.",
    "<strong>PROHIBIDO:</strong> lo que no debe hacer, incluido lo que parece util.",
    "<strong>REGLAS DE FRONTERA:</strong> limites entre módulos, tenants y contratos que no puede romper.",
    "<strong>REGLAS DE EJECUCIÓN:</strong> como trabajar (contrato primero, transacciones, idempotencia).",
    "<strong>PASOS:</strong> secuencia atomica; cada paso deja el repositorio desplegable.",
    "<strong>VERIFICACIÓN OBLIGATORIA:</strong> comandos exactos y salida esperada.",
    "<strong>CRITERIOS DE ACEPTACIÓN:</strong> condiciones binarias, sin adjetivos.",
    "<strong>FORMATO DE ENTREGA:</strong> diff resumido, evidencia, pendientes.",
    "<strong>PRESUPUESTO:</strong> techo de archivos y líneas netas.",
    "<strong>CONDICIONES DE PARADA + POST-TAREA:</strong> cuando detenerse y que actualizar al cerrar.",
])}
{callout("Los 24 packs de etapa de este corpus ya incluyen los 14 bloques. Al escribir un prompt a "
         "mano, copia la plantilla mas cercana de la sección 05 y adapta solo objetivo, alcance y "
         "pasos: la base heredada no se reescribe.", "ok")}
""")

    body += section("02", "De frase vaga a instrucción verificable", f"""
<p>La diferencia entre un prompt que produce código util y uno que produce deuda no es el largo: es la
cantidad de decisiones que el agente ya no tiene que tomar.</p>
{table(["Instrucción vaga", "Instrucción verificable", "Por qué funciona"], [
    ["\"Implementa las subastas\"", "\"Implementa el cierre de subasta vencida en <code>CloseExpiredAuction</code>; "
     "prueba que dos ejecuciones simultaneas producen una sola adjudicacion\"", "Alcance único + condicion binaria"],
    ["\"Agrega validaciones\"", "\"Agrega FormRequest a POST /api/v1/orders con reglas de R03 y prueba de 422 por "
     "cada campo\"", "Superficie exacta y evidencia"],
    ["\"Mejora el rendimiento\"", "\"Reduce p95 de GET /catalog/products de 210 ms a < 80 ms con índice compuesto; "
     "anexa EXPLAIN antes y después\"", "Métrica y prueba de medicion"],
    ["\"Hazlo escalable\"", "\"La consulta debe usar índice; la prueba de estres con 500 usuarios concurrentes "
     "debe mantener error < 1%\"", "Traduce un adjetivo a umbral"],
    ["\"Cuida la seguridad\"", "\"Verifica que ningun endpoint filtre datos de otro tenant; agrega prueba con dos "
     "tenants que debe devolver 404\"", "Define el fallo observable"],
], "Sustituciones que se aplican al redactar cualquier prompt.")}
""")

    body += section("03", "Economía de tokens", ul([
        "Regla 60/40: 60% restricciones y contratos, 40% contexto. El relleno narrativo es lo primero que sobra.",
        "Contexto por referencia (<code>@ruta</code>), nunca pegado: pegar duplica y desactualiza.",
        "Vocabulario estable: los mismos nombres de R03 (<code>orders</code>, <code>orders.paradas_pedido</code>, "
        "<code>dispatch_offers</code>).",
        "Un prompt, un objetivo. Si necesitas dos cosas, son dos sesiones.",
        "Presupuesto declarado: techo de archivos y líneas netas reduce la sobreproduccion.",
        "Salida acotada: diff y resumen, no reimpresion de archivos completos.",
        "Las reglas globales viven en <code>AGENTS.md</code>; el prompt solo cita las que esta tarea necesita.",
    ]))

    body += section("04", "Anti-patrones y su corrección", table(
        ["Anti-patron", "Consecuencia", "Corrección"],
        [["Pegar el documento completo de la etapa", "Contexto inflado, reglas diluidas", "Citar la ruta y los IDs de regla"],
         ["Mezclar implementar y refactorizar", "Diff inrevisable", "Dos prompts, dos sesiones"],
         ["No declarar archivos autorizados", "El agente toca lo que quiere", "Lista exacta de rutas"],
         ["Omitir verificación", "Exito declarado sin evidencia", "Comandos exactos obligatorios"],
         ["Corregir con diez mensajes", "Deriva y costo", "Cerrar sesión y relanzar mas estrecho"],
         ["Aceptar 'deberia funcionar'", "Deuda silenciosa", "Exigir salida o marcar NO VERIFICADO"]],
    ))

    body += section("05", "Protocolo de sesión con OpenCode", ol([
        "Verifica la configuración de OpenCode del entorno antes de ejecutar: lee su AGENTS.md, reglas de buenas prácticas, estilo de código y convenciones de comentarios de documentación, y respétalas además de las de este corpus.",
        "Abre una sesión nueva por prompt; el historial largo degrada precision y multiplica costo.",
        "Exige un plan de máximo 10 líneas y la lista de archivos antes de editar.",
        "Revisa el diff completo, archivo por archivo, antes de aceptar.",
        "Ejecuta tu mismo la verificación obligatoria; no confies en el resumen del agente.",
        "Si se desvia, cierra y relanza con alcance mas estrecho; no corrijas sobre la marcha.",
        "Actualiza la bitácora y la memoria en el mismo commit; si van después, no van.",
    ]))

    body += section("06", "Plantillas canónicas (copiar y adaptar)", f"""
<p>Seis plantillas cubren el 90% del trabajo real. Cada una ya trae los 14 bloques; solo cambia
OBJETIVO, ALCANCE, PASOS y los comandos de verificación del repositorio concreto.</p>
{''.join(prompt_card(t) for t in TEMPLATES)}
""", "hi")

    body += section("07", "Checklist antes de enviar un prompt", ul([
        "La configuración de OpenCode del entorno se verificó y sus reglas se respetan.",
        "El objetivo cabe en una frase y tiene un resultado observable.",
        "La lista de archivos autorizados es exacta y no incluye rutas de otros módulos.",
        "Los nombres de tablas, campos y rutas coinciden con R03 y R02.",
        "Hay al menos un comando de verificación por criterio de aceptación.",
        "Están escritas las condiciones de parada (que hacer si falla, si falta algo o si crece).",
        "El presupuesto de archivos y líneas esta declarado.",
        "La post-tarea indica que memoria y bitácora actualizar.",
    ]))

    body += section("08", "Índice de packs por etapa", table(
        ["ID", "Etapa", "Nombre", "Cuando usar"],
        [(f"<code>P-{s['num']}-B</code>", f"E{s['num']}", s["prompts"][0]["name"], s["prompts"][0]["when"]) for s in stages] +
        [(f"<code>P-{s['num']}-H</code>", f"E{s['num']}", "Endurecimiento y pruebas", "Después de construir") for s in stages] +
        [(f"<code>P-{s['num']}-A</code>", f"E{s['num']}", "Auditoria de cierre", "Antes de cerrar la etapa") for s in stages],
    ))

    toc = [("s00", "Por qué es un contrato"), ("s01", "Anatomía de 14 bloques"),
           ("s02", "Vago vs verificable"), ("s03", "Economía de tokens"),
           ("s04", "Anti-patrones"), ("s05", "Protocolo de sesión"),
           ("s06", "Plantillas canónicas"), ("s07", "Checklist"),
           ("s08", "Índice de packs")]
    return page("R06 · Playbook de prompts para OpenCode",
                "Anatomía obligatoria, plantillas ejecutables, condiciones de parada y economía de tokens "
                "para que OpenCode implemente bien a la primera.",
                body, toc, [("", "Referencia"), ("info", "Prompts"), ("ok", "6 plantillas")],
                crumb='<a href="index.html">Índice</a> / Referencias / R06')
