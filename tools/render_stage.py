"""
render_stage.py - Renderiza un documento de etapa (E00..E23) desde datos estructurados.

Anatomía fija de 17 secciones. La anatomía es contractual: si un documento de etapa
no trae una sección, el pipeline falla. Eso impide que el corpus se degrade con el
tiempo (fue exactamente el fallo de la versión 1: documentos que parecian completos
pero no tenian modelo de datos, contratos ni criterios verificables).
"""

import re

from ds import (e, ul, ol, table, callout, cards, kpis, section, prompt_card, page,
                mermaid, DOC_VERSION, DOC_DATE)
from stage_common import (PROMPT_PROTOCOL, TOKEN_RULES, TEST_STRATEGY, EVIDENCE_RULES,
                          NOT_DONE, OBS_RULES, MAPS_REALTIME_POLICY, IA_ASSIGNMENT_POLICY,
                          PHP_MODERN_STANDARDS, USER_TABLE_COMPATIBILITY, PUBLIC_SERVICE_REQUESTS,
                          DB_TABLE_NAMING, EXTENSIBILITY_RULES)


def mermaid_label(text):
    """Convierte texto plano en una etiqueta segura para un nodo Mermaid."""
    return (text.replace('\\', '\\\\')
                .replace('"', "#quot;")
                .replace('\n', '<br/>')
                .replace('\r', ''))


def _recortar(texto, limite=76):
    """Primera frase del texto, recortada por palabra, para una etiqueta de nodo."""
    limpio = re.sub(r"<[^>]+>", "", str(texto)).strip()
    limpio = limpio.split(". ")[0]
    if len(limpio) <= limite:
        return limpio
    corte = limpio[:limite].rsplit(" ", 1)[0]
    return corte + "…"


def flujo_mermaid(st, limite=6):
    """Diagrama real de la etapa: cada tarea del plan es un nodo encadenado.

    Antes la etapa mostraba el mapa ASCII dentro de un solo nodo, que se veia
    como una caja de texto. Ahora el flujo es un flowchart de verdad y el mapa
    ASCII queda como detalle plegable para no perder informacion.
    """
    tareas = [_recortar(t[0], 62) for t in st.get("tasks", []) if str(t[0]).strip()][:limite]
    if not tareas:
        return mermaid(st.get("diagram", ""))
    lineas = ["flowchart TD"]
    for i, tarea in enumerate(tareas, 1):
        lineas.append(f'  T{i}("{i}. {mermaid_label(_envolver(tarea))}")')
        if i > 1:
            lineas.append(f"  T{i - 1} --> T{i}")
    return "\n".join(lineas)


def _envolver(texto, ancho=34):
    """Corta la etiqueta en lineas parejas para que el nodo no quede estrecho."""
    palabras, lineas, actual = str(texto).split(), [], ""
    for palabra in palabras:
        if actual and len(actual) + len(palabra) + 1 > ancho:
            lineas.append(actual)
            actual = palabra
        else:
            actual = f"{actual} {palabra}".strip()
    if actual:
        lineas.append(actual)
    return "<br/>".join(lineas)


# Base de lectura y reglas heredadas que todo prompt de etapa recibe sin repetirlas
# en cada archivo de datos. Se inyectan aquí para que las 24 etapas sean homogeneas.
def _baseline(st):
    return [
        "Configuración de OpenCode con la que se va a trabajar: lee su AGENTS.md, reglas de buenas prácticas, estilo de código y convenciones de comentarios de documentación, y respétalas además de las de este corpus.",
        f"<code>AGENTS.md</code> (reglas permanentes: stack, convenciones, prohibiciones).",
        f"<code>memory/PROJECT_MEMORY.md</code> y <code>memory/OPEN_QUESTIONS.md</code> (estado y supuestos).",
        f"Documento de la etapa E{st['num']} de este corpus (contrato de la tarea).",
        f"<code>R03_Diccionario_Datos.html</code> para nombres de tablas y <code>R02_Contratos_API.html</code> para rutas ya existentes.",
        f"<code>R11_Blueprint_Ingenieria_Extensibilidad.html</code>: estructura de carpetas, capas y puntos de extensión.",
    ]


def _boundary(st):
    return [
        "Verifica y respeta la configuración de OpenCode del entorno (buenas prácticas, estilo de código, comentarios de documentación); si contradice estas fronteras, reporta la contradicción antes de continuar.",
        "Solo toca el repositorio y las rutas listadas en ALCANCE; cualquier otro archivo requiere autorizacion explicita.",
        "No leas ni escribas tablas de otro módulo por fuera de la API o de su servicio de aplicación.",
        "No renombres tablas ni columnas existentes; el cambio de esquema es aditivo (expand/contract).",
        "No cambies contratos de API existentes: agrega campos opcionales o una ruta versionada.",
        "No alteres migraciones ya aplicadas ni el historial de git.",
    ]


STOP_RULES = [
    "Verifica la configuración de OpenCode del entorno antes de ejecutar; detente y reporta si sus reglas contradicen las de este corpus.",
    "Detente y reporta si un archivo requerido no existe, no compila o su contrato contradice el documento.",
    "Detente si el cambio exige tocar más de 3 módulos o más de 12 archivos: el diseño esta mal, propone el plan y espera.",
    "Detente si una prueba falla por una causa fuera del alcance: no la comentes ni la saltes, reporta el fallo.",
    "No inventes requisitos: registra la duda como pregunta abierta y aplica el supuesto mas conservador.",
]

POST_TASK = [
    "Verifica que el código resultante respeta las reglas de OpenCode del entorno (estilo y comentarios de documentación) además de las de este corpus.",
    "Actualiza <code>memory/PROJECT_MEMORY.md</code> en el mismo commit que el código.",
    "Registra la bitácora de la etapa con fecha, cambio, evidencia (commit/comando) y estado.",
    "Si cambio el alcance, actualiza <code>R01_Matriz_Trazabilidad.html</code>.",
    "Deja el arbol en estado desplegable: sin TODOs en rutas criticas ni código comentado.",
]


def enrich_prompt(p, st):
    """Completa el prompt con la base heredada para que sea ejecutable sin ambiguedad."""
    p = dict(p)
    p.setdefault("baseline", _baseline(st))
    p.setdefault("boundary", _boundary(st))
    p.setdefault("stop", STOP_RULES)
    p.setdefault("post", POST_TASK)
    steps = p.get("steps")
    if isinstance(steps, list):
        step0 = ("Verifica la configuración de OpenCode con la que se va a trabajar (reglas de buenas "
                 "prácticas, estilo de código y comentarios de documentación) y aplícala junto con AGENTS.md; "
                 "reporta cualquier contradicción antes de escribir código.")
        if step0 not in steps:
            p["steps"] = [step0] + list(steps)
    if not p.get("budget"):
        p["budget"] = ("Máximo 12 archivos tocados y 400 líneas netas nuevas. Si el trabajo excede "
                       "cualquiera de los dos limites, divide la tarea y pide confirmacion.")
    return p

REQUIRED = ["num", "title", "platform", "repo", "phase", "sprint", "criticality", "rule",
            "exec", "objective", "krs", "in_scope", "out_scope", "arch", "tables",
            "endpoints", "rules", "edge", "tasks", "prompts", "tests", "security",
            "observ", "risks", "dod", "artifacts", "diagram"]

PILL = {"Transversal": "tr", "P1": "p1", "P2": "p2", "P3": "p3", "P4": "p4",
        "P5": "p5", "P6": "p6", "P7": "p7", "P8": "p8"}


def pill(stage):
    key = stage.get("pill", "tr")
    return f'<span class="pill {PILL.get(key,"tr")}">{e(stage["platform"])}</span>'


def hardening_prompt(st):
    """Prompt 2: endurecimiento y pruebas. Se deriva de los datos de la etapa."""
    return {
        "id": f"P-{st['num']}-H",
        "name": "Endurecimiento, pruebas y observabilidad",
        "when": "misma sesión, inmediatamente después del prompt de construcción",
        "role": "Ingeniero de Calidad y SRE Senior con criterio de producción.",
        "context": [
            f"Etapa {st['num']} ya implementada en {st['repo']}.",
            "No agregues funcionalidad de negocio: solo robustez, pruebas y evidencia.",
            "Toda prueba nueva debe fallar si se rompe la regla que protege.",
        ],
        "goal": f"Cerrar la etapa {st['num']} con pruebas ejecutables, métricas y evidencia verificable.",
        "files": [f"tests/ de {st['repo']}", "config/ y .env.example", "docs/ de la etapa"],
        "avoid": ["Eliminar o debilitar aserciones para que pasen las pruebas",
                  "Silenciar excepciones con try/catch vacíos o @ts-ignore",
                  "Agregar dependencias sin justificar peso y mantenimiento"],
        "rules": [
            "Una prueba por criterio de aceptación, nombrada con el ID del criterio.",
            "Los casos límite de la sección 8 se convierten en pruebas de regresión.",
            "Las pruebas de estrés declaran usuarios concurrentes, duración y umbral de error.",
        ],
        "steps": [
            "Lista los criterios de aceptación y mapéalos a archivos de prueba existentes o nuevos.",
            "Escribe pruebas unitarias de las reglas de negocio centrales de la etapa.",
            "Escribe pruebas de integración contra PostgreSQL real, nunca contra mocks de la base de datos.",
            "Agrega la prueba de estrés con umbral explícito y registra el resultado en la bitácora.",
            "Instrumenta las métricas de la sección 13 (SLI) y deja un panel o consulta documentada.",
            "Registra riesgos residuales que no se pudieron cerrar.",
        ],
        "verify": [
            "Suite unitaria en verde con cobertura de las reglas críticas.",
            "Suite de integración en verde contra base de datos real.",
            "Prueba de estrés ejecutada y resultado anexado (no estimado).",
            "php artisan test / npm test / flutter test según corresponda, sin omisiones.",
        ],
        "accept": st["tests"]["acceptance"],
        "output": "Matriz criterio → prueba → resultado y archivo de evidencia.",
    }


def audit_prompt(st):
    """Prompt 3: auditoría de cierre con ojo de Tech Lead / Red Team."""
    return {
        "id": f"P-{st['num']}-A",
        "name": "Auditoría de cierre de etapa",
        "when": "antes de marcar la etapa como cerrada y antes de cada release",
        "role": "Tech Lead Auditor y Red Team. Tono implacable, sin cortesías.",
        "context": [
            f"Revisa exclusivamente la etapa {st['num']} y sus fronteras.",
            "No reescribas la solución completa: entrega hallazgos priorizados y parches mínimos.",
            "Si algo no puede verificarse, se reporta como NO VERIFICADO, nunca como correcto.",
        ],
        "goal": "Demostrar que la etapa es segura, mantenible y operable, o bloquear el cierre.",
        "files": [f"todo el árbol de {st['repo']}", "este documento como contrato"],
        "avoid": ["Aprobar por cortesía", "Reportar como probado algo solo compilado",
                  "Sugerir refactors fuera del alcance de la etapa"],
        "rules": [
            "Cada hallazgo lleva severidad (Bloqueante/Alta/Media/Baja), evidencia y parche propuesto.",
            "Verifica autorización por tenant en cada endpoint listado en la sección 6.",
            "Busca N+1, consultas sin índice, escrituras sin transacción y carreras de concurrencia.",
            "Contrasta el resultado contra la Definición de Terminado de la sección 14.",
        ],
        "steps": [
            "Recorre la lista de verificación de seguridad de la sección 11.",
            "Ejecuta las consultas de EXPLAIN sobre las operaciones de mayor volumen.",
            "Revisa idempotencia, reintentos y manejo de errores de cada contrato externo.",
            "Compara la bitácora contra el repositorio: todo cambio debe tener evidencia.",
            "Emite veredicto: APTO, APTO CON CONDICIONES o NO APTO, con la lista de bloqueantes.",
        ],
        "verify": ["Salida de EXPLAIN anexada", "Lista de endpoints y su control de tenant",
                   "Veredicto firmado con fecha"],
        "accept": [
            "Cero hallazgos bloqueantes abiertos.",
            "Todos los riesgos de severidad alta tienen mitigación verificada.",
            "La bitácora refleja el estado real del repositorio.",
        ],
        "output": "Informe de auditoría en tabla: Gravedad | Ubicación | Hallazgo | Solución | Estado.",
    }


def render(st):
    for key in REQUIRED:
        if key not in st:
            raise SystemExit(f"Etapa {st.get('num','?')}: falta el campo obligatorio '{key}'")

    num, title = st["num"], st["title"]

    # --- bloques de politicas extendidas (esteroides) ---
    php_block = PHP_MODERN_STANDARDS if num in {"02", "03", "04", "05", "06", "07"} else ""
    maps_block = MAPS_REALTIME_POLICY if num in {"04", "05", "08", "12", "13", "14", "17", "18"} else ""
    ia_block = IA_ASSIGNMENT_POLICY if num in {"17", "18"} else ""
    public_block = PUBLIC_SERVICE_REQUESTS if num in {"08", "09", "10", "11", "12"} else ""
    db_block = (DB_TABLE_NAMING + USER_TABLE_COMPATIBILITY) if num == "01" else ""

    # --- 0. ficha -----------------------------------------------------------
    ficha = table(
        ["Atributo", "Valor"],
        [
            ["Identificador", f"<code>E{num}</code> · prompt pack <code>P-{num}-B</code>, <code>P-{num}-H</code>, <code>P-{num}-A</code>"],
            ["Plataforma", pill(st)],
            ["Repositorio", f"<code>{e(st['repo'])}</code>"],
            ["Fase / Sprint", f"{e(st['phase'])} · {e(st['sprint'])}"],
            ["Criticidad", e(st["criticality"])],
            ["Responsable", e(st.get("owner", "Tech Lead + Backend Senior"))],
            ["Depende de", e(", ".join(st.get("depends", ["—"])))],
            ["Habilita a", e(", ".join(st.get("related", ["—"])))],
            ["Entorno de referencia", "Local → Staging → Producción (Ocotal)"],
            ["Estado", "Abierto · documentación viva"],
        ],
    )
    metrics = kpis([
        (e(st["kpi_primary"][0]), e(st["kpi_primary"][1])),
        (e(st["kpi_secondary"][0]), e(st["kpi_secondary"][1])),
        (str(len(st["tasks"])), "tareas atómicas"),
        (str(len(st["tests"]["acceptance"])), "criterios de aceptación"),
    ]) if st.get("kpi_primary") else ""
    sec0 = section("00", "Ficha de control", ficha + metrics +
                   callout("Esta ficha es el contrato operativo de la etapa. Si cambia el repositorio, "
                           "el responsable o la criticidad, se actualiza aquí y en la matriz de "
                           "trazabilidad (<code>R01</code>) en el mismo commit.", "rule", "Regla"))

    # --- 1. frontera --------------------------------------------------------
    sec1 = section("01", "Frontera de responsabilidad", f"""
{callout(e(st["rule"]), "rule", "Regla de oro de la etapa")}
<h3>Qué entra en esta etapa</h3>{ul(st["in_scope"])}
<h3>Qué queda explícitamente fuera</h3>{ul(st["out_scope"])}
<h3>Contratos con otras etapas</h3>
{table(["Etapa / Plataforma", "Tipo de relación", "Contrato"], st.get("interfaces", [["—", "—", "—"]]))}
{callout("Ninguna plataforma lee ni escribe tablas de otra por fuera de la API. Toda frontera se "
         "cruza con un contrato versionado y un actor autenticado. Si una tarea exige romper esta "
         "regla, la tarea está mal definida: se corrige el diseño, no la regla.", "warn", "Frontera dura")}
""", "hi")

    # --- 2. resumen ---------------------------------------------------------
    sec2 = section("02", "Resumen ejecutivo", f"""
{st["exec"]}
<h3>Diagrama de flujo de la etapa</h3>
{mermaid(flujo_mermaid(st), "Orden de ejecución de la etapa: cada nodo es una tarea del plan.")}
<details class="diagram-source"><summary>Mapa de dependencias entre tablas (texto plano)</summary>
<pre>{e(st['diagram'])}</pre></details>
{callout(st.get("why_now", "Esta etapa se ejecuta en este orden porque desbloquea a las siguientes y "
         "su costo de corrección crece de forma no lineal si se pospone."), "rule", "Por qué ahora")}
""")

    # --- 3. objetivos -------------------------------------------------------
    sec3 = section("03", "Objetivos y resultados clave", f"""
<p><strong>Objetivo específico.</strong> {e(st['objective'])}</p>
<h3>Resultados clave medibles (KR)</h3>{ul(st["krs"])}
<h3>Fuera de objetivo</h3>
<p class="small">Todo lo que no esté en los KR de arriba no se implementa en esta etapa, aunque sea
útil. Se registra como idea en el backlog del proyecto para no contaminar el alcance.</p>
""")

    # --- 4. arquitectura ----------------------------------------------------
    sec4 = section("04", "Arquitectura de la etapa", f"""
{table(["Componente", "Responsabilidad única", "Tecnología", "Notas de diseño"], st["arch"])}
<h3>Decisiones que condicionan la implementación</h3>{ul(st.get("decisions", []))}
{callout("Preferimos monolito modular sobre microservicios en esta fase: un solo despliegue por "
         "repositorio, límites por módulo y contratos internos explícitos. La extracción a servicios "
         "solo se justifica cuando exista una medición que demuestre el cuello de botella.", "rule",
         "Sesgo arquitectónico")}
{EXTENSIBILITY_RULES}
{php_block}
{maps_block}
""")

    # --- 5. datos -----------------------------------------------------------
    # --- bloque de modelo ER (solo si la etapa lo trae) ---
    er_block = ""
    if st.get("er_flow"):
        er_block += ("<h3>Mapa del modelo</h3>\n"
                     + mermaid(st["er_flow"],
                               "Cada nodo es un esquema de la base y el numero de tablas que contiene.") + "\n")
    elif st.get("er_diagram"):
        er_block += ("<h3>Diagrama entidad-relación (ER) simplificado</h3>\n"
                     "<figure class=\"diagram\"><pre class=\"mermaid\">flowchart TD\n  E[\"" + mermaid_label(st["er_diagram"]) + "\"]</pre>"
                     "<figcaption>Mapa del modelo, en Mermaid.</figcaption></figure>\n")
    if st.get("er_entities"):
        er_block += "<h3>Entidades principales</h3>\n" + table(
            ["Entidad", "Atributos clave", "Notas"], st["er_entities"]) + "\n"
    if st.get("er_relationships"):
        er_block += "<h3>Relaciones entre entidades</h3>\n" + table(
            ["Relación", "Cardinalidad", "FK / ON DELETE"], st["er_relationships"]) + "\n"
    if st.get("er_normalization"):
        er_block += "<h3>Normalización aplicada</h3>\n" + ul(st["er_normalization"]) + "\n"
    if st.get("er_mermaid"):
        er_block += ("<h3>Diagrama ER legible por maquina (Mermaid)</h3>\n"
                    + mermaid(st["er_mermaid"],
                              "Mismo modelo que el ER de arriba, en DSL Mermaid: editable, versionable y "
                              "legible por OpenCode sin interpretar imagenes.") + "\n")
    for titulo, dsl in st.get("er_mermaids", []):
        er_block += (f"<h3>Diagrama ER · {e(titulo)} (Mermaid)</h3>\n"
                    + mermaid(dsl, f"Subconjunto del modelo: {titulo}.") + "\n")

    sec5 = section("05", "Modelo de datos involucrado", f"""
{table(["Tabla / entidad", "Propósito", "Reglas e índices relevantes"], st["tables"])}
{db_block}
{er_block}
<h3>Invariantes de datos</h3>{ul(st.get("data_invariants", [
        "Toda tabla de negocio incluye <code>tenant_id</code> con índice compuesto por estado y fecha.",
        "Las escrituras multi-tabla se ejecutan dentro de una transacción.",
        "Ningún borrado físico de datos con valor contable o legal: se usa borrado lógico auditado.",
    ]))}
{callout("El diccionario completo de columnas, tipos y políticas de retención vive en "
         "<code>R03_Diccionario_Datos.html</code>. Este documento define solo lo que la etapa toca.", "rule")}
""")

    # --- 6. API -------------------------------------------------------------
    api_rows = st["endpoints"]
    sec6 = section("06", "Contratos de API y superficie expuesta", f"""
{table(["Método", "Ruta", "Propósito", "Autorización"], api_rows)}
<h3>Formato de error esperado</h3>
<pre>{e(st.get("error_example", '''{
  "error": {
    "code": "ORDER_STATE_INVALID",
    "message": "La orden no permite esta transición.",
    "details": { "from": "delivered", "to": "in_transit" },
    "request_id": "req_01J8Z8Q9K2"
  }
}'''))}</pre>
<h3>Reglas de contrato</h3>{ul(st.get("api_rules", [
        "Versionado en la ruta: <code>/api/v1/...</code>. Nunca se rompe un contrato existente.",
        "Paginación por cursor, no por offset, en colecciones grandes.",
        "Idempotency-Key obligatorio en POST que crean dinero, órdenes o pujas.",
        "Toda respuesta incluye <code>request_id</code> para trazabilidad.",
    ]))}
""")

    # --- 7. reglas ----------------------------------------------------------
    sec7 = section("07", "Reglas de negocio y casos límite", f"""
{table(["ID", "Regla", "Verificación"], st["rules"])}
<h3>Casos límite que deben estar cubiertos</h3>{ul(st["edge"])}
{public_block}
{ia_block}
{callout("Un caso límite sin prueba es una promesa, no una garantía. Cada elemento de esta lista "
         "debe aparecer como prueba en la sección 10 con su identificador.", "warn", "Cierre de brecha")}
""")

    # --- 8. plan ------------------------------------------------------------
    task_rows = [(f"<code>T-{num}.{i:02d}</code>", t[0], t[1], t[2], t[3])
                 for i, t in enumerate(st["tasks"], 1)]
    sec8 = section("08", "Plan de ejecución", f"""
<p class="small">Orden de ejecución quirúrgico: cada tarea deja el repositorio en estado desplegable.
No se abre la siguiente sin verificación de la anterior.</p>
{table(["ID", "Tarea", "Salida verificable", "Estimación", "Depende de"], task_rows)}
<h3>Puertas de calidad por tarea</h3>{ul([
        "La tarea compila y pasa el análisis estático antes de cerrarse.",
        "Cada tarea termina con commit atómico y mensaje Conventional Commits.",
        "La bitácora (sección 15) se actualiza en el mismo commit que el código.",
        "Si una tarea crece más de 1.5 días, se parte: el tamaño es un riesgo, no un mérito.",
    ])}
""")

    # --- 9. prompts ---------------------------------------------------------
    prompts = [prompt_card(enrich_prompt(st["prompts"][0], st)),
               prompt_card(enrich_prompt(hardening_prompt(st), st)),
               prompt_card(enrich_prompt(audit_prompt(st), st))]
    sec9 = section("09", "Prompts quirúrgicos para OpenCode", f"""
{callout("Orden de uso: <strong>construcción → endurecimiento → auditoría</strong>. Un prompt por "
         "sesión. No encadenar los tres en la misma conversación: el contexto acumulado degrada la "
         "precisión y multiplica el costo en tokens.", "warn", "Protocolo de uso")}
{PROMPT_PROTOCOL}
{TOKEN_RULES}
<h3>Pack de prompts de la etapa</h3>
{"".join(prompts)}
""", "hi")

    # --- 10. pruebas --------------------------------------------------------
    t = st["tests"]
    sec10 = section("10", "Estrategia de pruebas y aceptación", f"""
{cards([
        ("Unitarias", ul(t["unit"])),
        ("Integración", ul(t["integration"])),
        ("Estrés y concurrencia", ul(t["stress"])),
    ])}
<h3>Criterios de aceptación (verificables)</h3>
{table(["ID", "Criterio", "Evidencia esperada"],
       [(f"<code>AC-{num}.{i:02d}</code>", c[0], c[1]) for i, c in enumerate(t["acceptance"], 1)])}
{TEST_STRATEGY}
{NOT_DONE}
""")

    # --- 11. seguridad ------------------------------------------------------
    sec11 = section("11", "Seguridad y cumplimiento de la etapa", f"""
{ul(st["security"])}
<h3>Controles mínimos heredados del ecosistema</h3>{ul([
        "Autorización por política en cada endpoint, jamás por ocultamiento en la interfaz.",
        "Validación de entrada con FormRequest / zod / class-validator; nunca confiar en el cliente.",
        "Secretos solo en variables de entorno; prohibido en el repositorio y en logs.",
        "Consultas parametrizadas vía ORM o Query Builder; SQL crudo solo con bindings.",
        "Registro de auditoría para toda acción administrativa o que mueva dinero.",
    ])}
{callout("El marco completo de privacidad y cumplimiento (Ley 787 de Protección de Datos Personales, "
         "Ley 822 de Concertación Tributaria, Ley 185 - Código del Trabajo y reglas de conservación "
         "contable) se desarrolla en <code>E22_Seguridad_Privacidad_Cumplimiento.html</code>.",
         "rule")}
""")

    # --- 12. observabilidad -------------------------------------------------
    sec12 = section("12", "Observabilidad, métricas y SLO", f"""
{table(["Indicador (SLI)", "Objetivo (SLO)", "Cómo se mide"], st["observ"])}
{OBS_RULES}
<h3>Métricas de negocio de la etapa</h3>{ul(st.get("business_metrics", []))}
""")

    # --- 13. riesgos --------------------------------------------------------
    risk_rows = []
    for r in st["risks"]:
        sev = r[1]
        cls = "tag-bad" if sev == "Alta" else ("tag-warn" if sev == "Media" else "tag-ok")
        risk_rows.append((r[0], f'<span class="{cls}">{sev}</span>', r[2], r[3]))
    sec13 = section("13", "Riesgos y mitigaciones", f"""
{table(["Riesgo", "Severidad", "Impacto si ocurre", "Mitigación y disparador"], risk_rows)}
{callout("Un riesgo sin disparador definido no se monitorea. Si el disparador se activa, se abre "
         "incidente y se actualiza esta tabla el mismo día.", "warn")}
""")

    # --- 14. DoD ------------------------------------------------------------
    sec14 = section("14", "Definición de Terminado (DoD)", f"""
{ul(st["dod"])}
<h3>Lo que NO cuenta como terminado</h3>{ul([
        "Compila pero no tiene pruebas de la regla de negocio.",
        "Funciona en local sin evidencia en staging.",
        "La bitácora o la matriz de trazabilidad quedaron desactualizadas.",
        "Hay TODOs en rutas críticas o código comentado sin referencia a un issue.",
    ])}
""")

    # --- 15. artefactos -----------------------------------------------------
    sec15 = section("15", "Artefactos, evidencias y bitácora", f"""
<h3>Artefactos obligatorios</h3>{ul(st["artifacts"])}
{EVIDENCE_RULES}
<h3>Bitácora de avance</h3>
{table(["Fecha", "Cambio", "Responsable", "Evidencia (commit / artefacto)", "Estado"],
       [["2026-12-05", f"Reescritura de élite del documento E{num} (v2.0.0).", "Equipo Thimpson Express",
         "Commit documental", "Vigente"],
        ["", "", "", "", ""], ["", "", "", "", ""]])}
""")

    # --- 16. navegación -----------------------------------------------------
    nav = table(["Siguiente paso", "Documento"], st.get("nav", []))
    sec16 = section("16", "Navegación y continuidad", nav + callout(
        "Al cerrar esta etapa, actualiza <code>R07_Memoria_Contexto.html</code> y "
        "<code>R01_Matriz_Trazabilidad.html</code>. Ese es el mecanismo que permite que otra persona "
        "—o tú en tres meses— retome el proyecto sin reconstruir el contexto desde cero.", "ok"))

    body = sec0 + sec1 + sec2 + sec3 + sec4 + sec5 + sec6 + sec7 + sec8 + sec9 + sec10 + sec11 + sec12 + sec13 + sec14 + sec15 + sec16

    toc = [("s00", "Ficha de control"), ("s01", "Frontera de responsabilidad"),
           ("s02", "Resumen ejecutivo"), ("s03", "Objetivos y KR"), ("s04", "Arquitectura"),
           ("s05", "Modelo de datos"), ("s06", "Contratos de API"), ("s07", "Reglas y casos límite"),
           ("s08", "Plan de ejecución"), ("s09", "Prompts OpenCode"), ("s10", "Pruebas y aceptación"),
           ("s11", "Seguridad"), ("s12", "Observabilidad"), ("s13", "Riesgos"),
           ("s14", "Definición de Terminado"), ("s15", "Artefactos y bitácora"),
           ("s16", "Navegación")]

    subtitle = (f"Especificación de nivel empresarial de la etapa {num}: alcance, arquitectura, modelo "
                f"de datos, contratos, reglas verificables, plan de ejecución, pruebas de estrés y "
                f"prompts optimizados para OpenCode. Plataforma: {st['platform']}.")
    badges = [("", f"Etapa {num}"), ("info", st["platform"]), ("", st["repo"]),
              ("warn", st["criticality"]), ("ok", "Documento vivo")]
    return page(f"Etapa {num} · {title}", subtitle, body, toc, badges,
                crumb=f'<a href="index.html">Índice</a> / <a href="index.html#etapas">Etapas</a> / E{num}')
