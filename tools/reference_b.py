"""
reference_b.py - Documentos de referencia R07 a R10.
Memoria y contexto, runbooks, plan maestro, reporte de intervención.
"""

from ds import (page, section, table, ul, ol, cards, callout, kpis, e, mermaid)
from datetime import date

# ---------------------------------------------------------------------------
# R07 - Memoria y contexto
# ---------------------------------------------------------------------------
MEMORY_FILES = [
    ("README.md", "Puerta de entrada del proyecto: qué es, cómo correrlo, dónde está cada cosa."),
    ("AGENTS.md", "Reglas permanentes para los agentes de código: stack, convenciones, prohibiciones."),
    ("memory/PROJECT_MEMORY.md", "Estado actual del proyecto: qué está hecho, qué falta, decisiones vigentes."),
    ("memory/CONTEXT_MAP.md", "Mapa de repos, módulos, owners y dependencias."),
    ("memory/DECISIONS_LOG.md", "Decisiones tomadas con fecha, autor y justificación."),
    ("memory/OPEN_QUESTIONS.md", "Preguntas abiertas al CEO/producto con impacto."),
    ("memory/SESSION_PROTOCOL.md", "Cómo iniciar y cerrar una sesión de trabajo."),
    ("memory/LESSONS_LEARNED.md", "Lecciones y errores para no repetir."),
]

def build_R07():
    body = section("00", "Por qué existe la memoria del proyecto", f"""
<p>El mayor riesgo de un proyecto de 8 repositorios y 24 etapas no es técnico: es la pérdida de
contexto. Un desarrollador que entra en la semana 30 no puede reconstruir 6 meses de decisiones
leyendo código. La memoria del proyecto es el mecanismo que permite continuar sin reconstruir.</p>
{callout("La memoria se actualiza en el mismo commit que el código. Si el código va primero y la "
         "memoria después, la memoria no va.", "rule", "Regla")}
""")
    body += section("01", "Archivos de memoria", table(["Archivo", "Propósito"], MEMORY_FILES))
    body += section("02", "Formato de PROJECT_MEMORY.md", f"""
<pre>{e('''# Memoria del proyecto - Thimpson Express
Última actualización: 2026-12-05
Estado general: Fase 0 - Gobierno

## Hecho
- E00: marco de gobierno aprobado.

## En curso
- E01: modelo de datos.

## Siguiente
- E02: API core.

## Decisiones vigentes
- Monolito modular (ADR-001).
- Multi-tenancy con tenant_id + RLS (ADR-002).

## Riesgos abiertos
- Selección de pasarela de pago local.

## Preguntas al CEO
- ¿Se permite pago contra entrega sin límite?''')}</pre>
""")
    body += section("03", "Protocolo de sesión", ul([
        "Al iniciar: leer <code>PROJECT_MEMORY.md</code>, <code>OPEN_QUESTIONS.md</code> y la bitácora de la etapa en curso.",
        "Durante: anotar decisiones y desvíos en <code>DECISIONS_LOG.md</code>.",
        "Al cerrar: actualizar <code>PROJECT_MEMORY.md</code>, la bitácora de la etapa y la matriz de trazabilidad.",
        "Nunca cerrar una sesión dejando el repositorio en estado no desplegable.",
    ]))
    body += section("04", "Onboarding en 30 minutos", ol([
        "Leer <code>README.md</code> (5 min).",
        "Leer <code>AGENTS.md</code> (5 min).",
        "Leer <code>R00_Mapa_Mental_Ecosistema.html</code> (5 min).",
        "Leer <code>memory/PROJECT_MEMORY.md</code> (5 min).",
        "Leer la etapa en curso y su bitácora (10 min).",
    ]))
    toc = [("s00", "Por qué existe"), ("s01", "Archivos de memoria"), ("s02", "Formato"),
           ("s03", "Protocolo de sesión"), ("s04", "Onboarding")]
    return page("R07 · Memoria y contexto del proyecto", "Memoria durable del ecosistema: archivos, "
                "formato, protocolo de sesión y onboarding.", body, toc,
                [("", "Referencia"), ("info", "Memoria")],
                crumb='<a href="index.html">Índice</a> / Referencias / R07')


# ---------------------------------------------------------------------------
# R08 - Runbooks
# ---------------------------------------------------------------------------
RUNBOOKS = [
    ("RB-01", "API devuelve 5xx sostenido",
     "Latencia p95 > 1 s o tasa de 5xx > 1% durante 5 min.",
     "Revisar logs estructurados por request_id, verificar conexión a PostgreSQL y Redis, revisar "
     "profundidad de cola en Horizon.",
     "Si es una migración reciente: rollback del despliegue. Si es la base: verificar PgBouncer y "
     "conexiones activas. Si es Redis: reiniciar workers tras drenar la cola."),
    ("RB-02", "Base de datos sin conexiones disponibles",
     "Errores 'too many connections' o pool agotado.",
     "Verificar PgBouncer, conexiones activas por aplicación, consultas largas en pg_stat_activity.",
     "Terminar consultas colgadas, reiniciar PgBouncer, escalar el pool temporalmente."),
    ("RB-03", "Cola de Horizon con profundidad creciente",
     "Profundidad > 1 000 por más de 5 min.",
     "Identificar el job que se acumula, verificar fallos y dead letter.",
     "Pausar el productor si es seguro, escalar workers, reprocesar dead letter tras la corrección."),
    ("RB-04", "WebSocket (Reverb) caído",
     "Clientes no reciben eventos en tiempo real.",
     "Verificar el servicio Reverb, conexión a Redis y certificados.",
     "Reiniciar Reverb; los clientes se resincronizan por polling. No se pierden eventos (outbox)."),
    ("RB-05", "Webhook de WhatsApp fallando",
     "Tasa de error > 5% o dead letter con mensajes de WhatsApp.",
     "Verificar firma, vigencia del token, estado de plantillas en Meta.",
     "Reprocesar dead letter, renovar token si expiró, contactar a Meta si el problema es del proveedor."),
    ("RB-06", "Job de cierre de subasta no ejecutado",
     "Subastas vencidas sin cerrar.",
     "Verificar el scheduler y el estado del job.",
     "Ejecutar el job manualmente de forma idempotente; verificar que no se duplique la adjudicación."),
    ("RB-07", "Motor de asignación sin candidatos",
     "Órdenes sin asignar por más de 3 min.",
     "Verificar riders disponibles, ubicaciones actualizadas y radio configurado.",
     "Ampliar radio con aprobación de operaciones, activar riders de respaldo, notificar al cliente."),
    ("RB-08", "Webhook de pago no procesado",
     "Pagos aprobados sin reflejo en el sistema.",
     "Verificar firma, idempotencia y cola de procesamiento.",
     "Reprocesar el webhook manualmente, reconciliar con la pasarela."),
    ("RB-09", "Espacio en disco crítico",
     "Uso > 85%.",
     "Identificar archivos grandes, logs antiguos y respaldos.",
     "Rotar logs, mover respaldos a almacenamiento frío, ampliar volumen."),
    ("RB-10", "Despliegue fallido",
     "Health check falla tras el despliegue.",
     "Revisar logs del contenedor, migraciones y variables de entorno.",
     "Rollback automático; si no ocurre, ejecutar rollback manual en menos de 5 min."),
    ("RB-11", "Solicitud recibida fuera del horario de los riders de entrega",
     "Mensajes o pedidos de entrega en motocicleta fuera del horario de los riders: 09:00–22:00 de lunes a sábado o 09:00–17:00 del domingo.",
     "Verificar el horario de los riders configurado en <code>core.inquilinos.configuracion</code> y la hora en America/Managua; los negocios gestionan su propio horario y los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
     "Confirmar que el canal mostró el horario de los riders y no creó la solicitud de entrega en motocicleta; si se creó, anularla con motivo y reportar."),
]

def build_R08():
    body = section("00", "Cómo usar los runbooks", f"""
<p>Un runbook es una receta operativa: síntoma, diagnóstico y acción. Toda alerta apunta a un runbook.
Si una alerta no tiene runbook, se elimina o se documenta antes de activarla.</p>
{callout("Un runbook sin fecha de última prueba es una promesa. Se prueba al menos una vez por "
         "trimestre.", "rule", "Regla")}
""")
    for rb_id, title, symptom, diagnosis, action in RUNBOOKS:
        body += section(rb_id.split("-")[1], f"{rb_id} · {title}", f"""
<h3>Síntoma</h3><p>{symptom}</p>
<h3>Diagnóstico</h3><p>{diagnosis}</p>
<h3>Acción</h3><p>{action}</p>
""")
    toc = [("s00", "Cómo usar")] + [(f"s{i+1}", r[0]) for i, r in enumerate(RUNBOOKS)]
    return page("R08 · Runbooks de operación", "Recetas operativas para los incidentes más probables "
                "del ecosistema, con síntoma, diagnóstico y acción.", body, toc,
                [("", "Referencia"), ("info", "Runbooks")],
                crumb='<a href="index.html">Índice</a> / Referencias / R08')


# ---------------------------------------------------------------------------
# R09 - Plan maestro
# ---------------------------------------------------------------------------
PHASES = [
    ("Fase 0", "Gobierno y arquitectura", "E00", "Semana 1", "Decisiones congeladas"),
    ("Fase 1", "Núcleo de datos y API", "E01–E03", "Semanas 2–12", "API v1 operativa"),
    ("Fase 2", "Paneles (admin y negocios)", "E04–E07", "Semanas 13–32", "Operación interna"),
    ("Fase 3", "Web pública", "E08–E11", "Semanas 33–50", "Marketplace, subastas y CMS"),
    ("Fase 4", "Aplicaciones móviles", "E12–E14", "Semanas 51–64", "Paridad móvil"),
    ("Fase 5", "Automatización e IA", "E15–E18", "Semanas 65–78", "Chatbots y despacho"),
    ("Fase 6", "Monetización y calidad", "E19–E22", "Semanas 79–96", "Cobros y cumplimiento"),
    ("Fase 7", "Lanzamiento", "E23", "Semanas 97–104", "Piloto y lanzamiento"),
    ("Fase 8", "Expansión geográfica", "Post-v1", "Año 2 en adelante", "Somoto, Madriz, centro, Pacífico y Managua"),
]

def build_R09():
    body = section("00", "Resumen del plan", f"""
<p>Plan maestro de 104 semanas (24 meses) para construir y lanzar el ecosistema Thimpson Express en
Ocotal. Es un plan vivo: se actualiza al cerrar cada fase con las métricas reales. Después del piloto
arranca la expansión geográfica gradual descrita en la sección 07.</p>
{kpis([("24", "meses"), ("24", "etapas"), ("8", "repositorios"), ("104", "semanas")])}
""")
    body += section("01", "Fases y etapas", table(
        ["Fase", "Nombre", "Etapas", "Ventana", "Hito de salida"], PHASES))
    body += section("02", "Roles y responsabilidades (RACI resumido)", table(
        ["Rol", "Responsabilidad principal", "Etapas clave"],
        [["CEO (Allan Thimpson)", "Visión, aprobación, precios manuales", "E00, E08, E23"],
         ["Arquitecto / Tech Lead", "Decisiones, revisiones, calidad", "E00–E23"],
         ["Backend Senior", "Datos, API, automatización", "E01–E03, E15–E19"],
         ["Fullstack Laravel", "Paneles web", "E04–E07, E11"],
         ["Frontend", "Web pública", "E08–E11"],
         ["Mobile Lead", "Apps RN", "E12–E14"],
         ["QA / SRE", "Calidad, infra, operación", "E20–E21, E23"],
         ["Seguridad / Legal", "Cumplimiento", "E22"],
         ["Operations Manager", "Piloto y lanzamiento", "E23"]],
    ))
    body += section("03", "Criterios de salida por fase", ul([
        "Fase 0: ADRs firmados y estándares activos.",
        "Fase 1: API v1 con pruebas de carga y OpenAPI publicado.",
        "Fase 2: paneles con paridad y RBAC operativos.",
        "Fase 3: web pública con marketplace, subastas y CMS en producción.",
        "Fase 4: apps móviles publicadas en tiendas internas con paridad.",
        "Fase 5: chatbots y motor de asignación operativos.",
        "Fase 6: cobros, CI/CD y cumplimiento verificados.",
        "Fase 7: piloto completado y lanzamiento comercial.",
    ]))
    body += section("04", "Riesgos del plan", ul([
        "Dependencia de un solo desarrollador por área: mitigar con documentación y rotación.",
        "Cambios de alcance del CEO: congelar alcance por fase con firma.",
        "Pasarela de pago local no disponible: adaptador listo y método alterno (contra entrega).",
        "Baja adopción de negocios: onboarding en menos de 10 min y plan Free generoso.",
        "Riders insuficientes: capacitación continua y incentivos por desempeño.",
    ]))
    gantt_dsl = """gantt
  title Roadmap Thimpson Express - 104 semanas
  dateFormat YYYY-MM-DD
  axisFormat %m/%Y
  excludes weekends
  section Gobierno
  E00 Gobierno y arquitectura      :e00, 2026-12-08, 7d
  section Núcleo de datos y API
  E01 Base de datos               :e01, after e00, 21d
  E02 API core y E03 Gateway      :e02, after e01, 56d
  section Paneles
  E04-E05 Panel administrativo    :e04, after e02, 70d
  E06-E07 Panel de negocios       :e06, after e04, 70d
  section Web pública
  E08 Web base y E11 CMS          :e08, after e06, 63d
  E09 Marketplace y E10 Subastas  :e09, after e08, 63d
  section Móvil
  E12 App cliente                 :e12, after e09, 42d
  E13 App conductor y E14 Negocios:e13, after e12, 56d
  section Automatizacion
  E15-E16 Chatbots                :e15, after e13, 56d
  E17-E18 Despacho y tiempo real  :e17, after e15, 42d
  section Monetizacion y calidad
  E19 Planes y facturacion        :e19, after e17, 42d
  E20 QA y E21 CI CD              :e20, after e19, 56d
  E22 Seguridad y cumplimiento    :e22, after e20, 28d
  section Lanzamiento
  E23 Piloto Ocotal               :e23, after e22, 56d"""
    body += section("05", "Roadmap visual (Mermaid Gantt)", f"""
<p>El roadmap es DSL Mermaid: duraciones, orden y dependencias son legibles y editables. Un agente
puede responder "¿qué etapa desbloquea la siguiente?" sin interpretar una imagen.</p>
{mermaid(gantt_dsl, "Distancias en días laborables; el orden de las barras es la secuencia obligatoria de fases.")}
{callout("El roadmap visual resume las 8 fases. Cada hito de salida debe verificarse antes de avanzar a la "
         "siguiente fase.", "rule")}
""")
    phase_dsl = """flowchart LR
  F0[Fase 0<br/>Gobierno] --> F1[Fase 1<br/>Datos y API]
  F1 --> F2[Fase 2<br/>Paneles]
  F2 --> F3[Fase 3<br/>Web publica]
  F3 --> F4[Fase 4<br/>Movil]
  F4 --> F5[Fase 5<br/>Automatizacion]
  F5 --> F6[Fase 6<br/>Monetizacion y calidad]
  F6 --> F7[Fase 7<br/>Lanzamiento Ocotal]
  F0 -. ADRs firmados .-> F1
  F1 -. API v1 sin breaking changes .-> F2
  F5 -. Motor de asignacion medido .-> F7"""
    body += section("06", "Secuencia de fases y puertas de salida (Mermaid)", f"""
{mermaid(phase_dsl, "Cada arista punteada es una puerta de calidad: no se avanza sin su evidencia.")}
{callout("Regla de secuencia: una fase no empieza hasta que la anterior tenga su hito de salida "
         "verificado y registrado en la bitácora.", "info")}
""")
    expansion = """flowchart LR
  O[Ocotal<br/>piloto] --> NS[Resto de<br/>Nueva Segovia]
  NS --> SO[Somoto y<br/>Madriz]
  SO --> MZ[Todos los municipios<br/>de Madriz]
  MZ --> CP[Departamentos del<br/>centro y el Pacífico]
  CP --> MN[Managua]"""
    body += section("07", "Expansión geográfica gradual (post-v1)", f"""
<p>El objetivo del ecosistema es crecer por etapas, no abrir todo el país de golpe. La expansión usa el
mismo esquema multi-tenant por sucursal (ADR-025): abrir una sucursal nueva es crear un inquilino y
su equipo, no cambiar el modelo de datos.</p>
{mermaid(expansion, "Cada municipio o departamento se abre solo cuando el anterior cumpla los KPIs de E23.")}
{table(["Orden", "Zona", "Condición para abrir"], [
        ["1", "Ocotal, Nueva Segovia (piloto)", "Checklist de lanzamiento E23 al 100%."],
        ["2", "Resto de municipios de Nueva Segovia", "Piloto estable 8 semanas y riders capacitados."],
        ["3", "Somoto, Madriz", "Sucursal con local, flota y negocios ancla aprobados."],
        ["4", "Todos los municipios de Madriz", "Operación de Somoto estable y rentable."],
        ["5", "Departamentos del centro y el Pacífico", "Runbooks probados y soporte escalable."],
        ["6", "Managua", "Capacidad operativa y financiera para el mercado más grande."],
    ])}
{callout("Un negocio afiliado de una sucursal puede vender a cualquier persona del país; la sucursal "
         "solo acota la operación local (pedidos, riders e inventario).", "rule", "Visibilidad nacional")}
""")
    body += section("08", "Modelo de rentabilidad (referencia)", f"""
<p>Modelo financiero de referencia para el ecosistema. Los montos son supuestos de trabajo para el piloto
en Ocotal; se deben reemplazar con datos reales al cerrar cada fase. La moneda de presentación es NIO;
los centavos se manejan como enteros en la base de datos.</p>
{table(["Fuente de ingreso", "Regla", "Base"], [
    ["Comisión por servicio (mandado, delivery, encomienda)", "C$40 por parada", "Por orden"],
    ["Comisión por servicio (viaje expreso, transporte, acarreo, mudanza)", "Precio manual del CEO", "Por orden"],
    ["Comisión de negocio afiliado", "Porcentaje sobre venta", "Por transacción"],
    ["Comisión de subasta", "Porcentaje sobre el precio final", "Por subasta cerrada"],
    ["Planes y suscripciones (Free, Pro, Premium, Gold)", "Tarifa mensual", "Por negocio"],
])}
{table(["Costo", "Tipo", "Notas"], [
    ["Infraestructura (servidores, base de datos, mapas)", "Fijo", "Escalar con sucursales"],
    ["Personal operativo y soporte", "Fijo", "CEO, operaciones, soporte"],
    ["Marketing y onboarding de negocios", "Variable", "Por negocio afiliado"],
    ["Depreciación de medios de socioconductores", "Variable", "Descontada del neto del conductor"],
    ["Pasarela de pago local", "Variable", "Por transacción"],
])}
{callout("Reparto: el conductor recibe el neto después de descontar la comisión por tipo de servicio y "
         "la depreciación del medio. Thimpson no sale perdiendo ni ajustado; la tasa de depreciación se "
         "revisa cada trimestre.", "rule")}
{callout("Liquidación: cuando el saldo del conductor alcanza C$3.000 (o equivalente en USD según "
         "billing.tasas_cambio) se notifica al conductor y a Thimpson. Si la diferencia supera el umbral, "
         "se bloquean nuevos turnos hasta regularizar.", "info")}
<p>Fórmula de ganancia neta de Thimpson por orden: comisión por tipo de servicio menos los costos
variables atribuibles. El punto de equilibrio se alcanza cuando la suma de comisiones supera los costos
fijos mensuales divididos entre el margen promedio por orden.</p>
""")
    toc = [("s00", "Resumen"), ("s01", "Fases"), ("s05", "Roadmap Gantt"), ("s06", "Puertas de salida"),
           ("s07", "Expansión"), ("s08", "Rentabilidad"), ("s02", "Roles"), ("s03", "Criterios de salida"), ("s04", "Riesgos del plan")]
    return page("R09 · Plan maestro y roadmap", "Plan de 104 semanas para construir y lanzar el "
                "ecosistema Thimpson Express en Ocotal.", body, toc,
                [("", "Referencia"), ("info", "Roadmap")],
                crumb='<a href="index.html">Índice</a> / Referencias / R09')


# ---------------------------------------------------------------------------
# R10 - Reporte de intervención (builder con datos reales)
# ---------------------------------------------------------------------------
def build_R10(stages, file_inventory):
    before = [
        ["Archivos HTML", "41", "Mezcla de dos generaciones con numeración contradictoria."],
        ["Etapa 11 (subastas)", "1 archivo pequeño (5 KB)", "Sin modelo de datos ni contratos."],
        ["Etapa 11 (CMS)", "1 archivo (9 KB)", "Duplicaba el número de etapa con subastas."],
        ["Prompts", "1 por etapa", "Genéricos, sin archivos autorizados ni verificación."],
        ["Matriz de trazabilidad", "Inexistente", "No había vínculo etapa → código → prueba."],
        ["Mapa mental", "Inexistente", "Sin vista de conjunto."],
        ["Memoria del proyecto", "Inexistente", "Sin protocolo de sesión ni onboarding."],
        ["Runbooks", "Inexistentes", "Sin recetas operativas."],
    ]
    after = [
        ["Archivos HTML", str(len(file_inventory)), "Numeración única, anatomía contractual de 17 secciones."],
        ["Etapas documentadas", str(len(stages)), "E00 a E23, con frontera, datos, contratos, reglas, plan, prompts, pruebas, seguridad, observabilidad, riesgos, DoD."],
        ["Prompts", str(len(stages) * 3), "Construcción, endurecimiento y auditoría por etapa."],
        ["Documentos de referencia", "12", "R00 a R11 (incluye el blueprint de ingeniería y extensibilidad)."],
        ["Archivos de memoria", "8", "README, AGENTS y 6 archivos en memory/."],
        ["Herramientas", "3", "Generador reproducible, verificador de enlaces y reporte."],
    ]
    body = section("00", "Resumen ejecutivo", f"""
<p>Se realizó una intervención de nivel empresarial sobre el corpus documental del ecosistema Servicio
Express Thimpson. El objetivo fue elevar la precisión, la profesionalidad y la durabilidad del
proyecto: eliminar la duplicación y la numeración contradictoria, reescribir cada etapa con anatomía
contractual y profundidad de ingeniería, añadir documentos de referencia (mapa mental, trazabilidad,
contratos, diccionario, ADRs, prompts, memoria, runbooks, roadmap), y automatizar la generación y
verificación para que el corpus no se degrade con el tiempo.</p>
{kpis([("41 → " + str(len(file_inventory)), "archivos HTML"), ("24", "etapas reescritas"),
       ("3", "prompts por etapa"), ("12", "docs de referencia")])}
""")
    body += section("01", "Inventario antes / después", table(
        ["Métrica", "Antes", "Después"], before) + table(["Métrica", "Cantidad", "Descripción"], after))
    body += section("02", "Problemas detectados en la v1", ul([
        "Dos generaciones de archivos (5 KB y 9 KB) con la misma numeración, sin indicar cuál era la vigente.",
        "Dos documentos distintos compartiendo el número de etapa 11 (Subastas y CMS).",
        "Prompts genéricos de una línea, sin archivos autorizados, pasos ni verificación.",
        "Listas de tareas de una línea sin ID, estimación ni dependencia.",
        "Criterios de aceptación no verificables ('CMS funcional', 'pruebas').",
        "Sin matriz de trazabilidad entre etapa, repositorio, tablas, endpoints y pruebas.",
        "Sin mapa mental ni guía de lectura por rol.",
        "Sin memoria del proyecto ni protocolo de sesión.",
        "Sin runbooks ni plan de respuesta a incidentes.",
        "Sin ADRs: decisiones implícitas y no auditables.",
        "Sin diccionario de datos ni catálogo de contratos.",
        "Sin estrategia de economía de tokens en los prompts.",
    ]))
    body += section("03", "Qué se hizo", ul([
        "Se archivó la v1 en <code>_archivo/v1_documentacion_html.zip</code> y se eliminó del directorio activo.",
        "Se creó un sistema de diseño único (<code>tools/ds.py</code>) aplicado a todos los archivos generados.",
        "Se reescribieron las 24 etapas con anatomía contractual de 17 secciones.",
        "Se generaron 3 prompts por etapa (construcción, endurecimiento, auditoría) con formato quirúrgico.",
        "Se crearon 12 documentos de referencia (R00 a R11).",
        "Se crearon 8 archivos de memoria (README, AGENTS y 6 en <code>memory/</code>).",
        "Se agregó un generador reproducible (<code>tools/build_docs.py</code>) y un verificador de enlaces.",
        "Se documentaron reglas globales de tokens, pruebas, evidencia y observabilidad.",
    ]))
    body += section("04", "Archivos generados", table(
        ["Archivo", "Tipo"],
        [(f"<code>{f}</code>", "HTML" if f.endswith(".html") else "Otro") for f in file_inventory],
    ))
    body += section("05", "Reglas de calidad aplicadas al corpus", ul([
        "Anatomía contractual: toda etapa tiene las 17 secciones o el build falla.",
        "Frontera de responsabilidad explícita: qué entra y qué queda fuera.",
        "Prompts con archivos autorizados, pasos, verificación y criterios de aceptación.",
        "Economía de tokens documentada y aplicada.",
        "Evidencia obligatoria: nada se declara probado sin medición.",
        "Bitácora y matriz de trazabilidad actualizadas en el mismo commit.",
        "Diagramas en Mermaid/ASCII verificados por <code>tools/verify_links.py</code>: sin imágenes ni placeholders.",
        "Prompts con 14 bloques heredados por las 24 etapas (base de lectura, fronteras, parada, post-tarea).",
    ]))
    body += section("06", "Lo que NO se hizo (y por qué)", ul([
        "No se tocó código de aplicación: este repositorio es solo documentación.",
        "No se desplegó nada: el corpus se entrega como archivos estáticos.",
        "No se crearon migraciones ni endpoints: eso corresponde a las etapas E01–E19.",
        "No se tradujeron los documentos al inglés: el público objetivo es hispanohablante.",
    ]))
    body += section("07", "Extensiones de esteroides (v2.1)", ul([
        "Política de mapas y tiempo real: un solo mapa operativo, actividades en vivo acotadas, privacidad de posición.",
        "Política de asignación por IA: restricciones duras (3.5 km, 3 órdenes), scoring y auditoría de decisiones.",
        "Estándares PHP modernos: Laravel 13.45 / PHP 8.5.12, tipado estricto, seguridad, colas y observabilidad.",
        "Compatibilidad aditiva con la tabla <code>users</code> existente y convención de nombres de tablas/campos.",
        "Solicitudes de servicio del público: mandado, delivery, encomienda, viaje expreso, transporte, acarreo, mudanza.",
        "Columnas clave documentadas en el diccionario de datos (R03) y convención de nombres (R05).",
        "Canales de tiempo real (Reverb) y endpoints de mapa en el panel administrativo.",
        "ADRs nuevos: PHP moderno, mapas/tiempo real, IA, compatibilidad users, web pública en servidor.",
    ]))
    body += section("08", "Intervención v2.2.0 (escaneo estructural)", ul([
        "Se sustituyeron los mapas mentales y roadmaps basados en CSS e imágenes (incluido el SVG del ER "
        "y los placeholders 'subtítulo') por diagramas Mermaid en texto, legibles y versionables.",
        "Se amplió el motor de prompts de 11 a 14 bloques: base de lectura, fronteras, condiciones de "
        "parada y post-tarea se heredan automáticamente en las 24 etapas.",
        "Se creó <code>R11_Blueprint_Ingenieria_Extensibilidad.html</code>: estructura canónica de repos, "
        "reglas de dependencia, contextos, puntos de extensión, evolución sin ruptura, NFR, topología "
        "de infraestructura y playbook post-v1.",
        "Se reforzó <code>AGENTS.md</code> con la arquitectura modular, las reglas de extensión y el "
        "protocolo de prompts.",
        "Se eliminó el diagrama binario no referenciado (<code>assets/er_diagram.jpg</code>) y se "
        "verificó que ningún documento contiene imágenes ni placeholders.",
        "Se documentaron nueve brechas estructurales con severidad y corrección en R11 sección 00.",
    ]))
    body += section("09", "Intervención v2.3.0 (modelo de datos unificado)", ul([
        "Se centralizó el modelo de datos en <code>schema/model.yaml</code>: 105 tablas, 581 columnas de "
        "dominio, enums, FKs y etapas que las tocan.",
        "Se creó <code>tools/schema_model.py</code>: carga el modelo y genera R03 (columnas/tipos/relaciones), "
        "el ER de E01 (Mermaid + entidades + relaciones) y <code>docs/openapi.yaml</code> (OpenAPI 3.1).",
        "Se regeneró <code>R03_Diccionario_Datos.html</code> completo desde el modelo, con las 105 tablas y "
        "sus columnas.",
        "Se actualizó <code>docs/index.json</code> con <code>tablas</code> (105 entradas) para agentes.",
        "Se amplió <code>tools/verify_links.py</code> con el bloque H (OpenAPI) y la verificación de "
        "<code>tablas</code> en el índice; pasa con 0 hallazgos.",
        "Bump de versión del corpus a v2.3.0 y actualización de memoria, AGENTS.md y README.",
    ]))
    body += section("10", "Próximos pasos recomendados", ol([
        "Revisar el corpus con el CEO y aprobarlo como baseline.",
        "Iniciar E00 con el prompt <code>P-00-B</code> en una sesión dedicada.",
        "Mantener la memoria actualizada en cada commit.",
        "Ejecutar el verificador de enlaces antes de cada release documental.",
    ]))
    toc = [("s00", "Resumen"), ("s01", "Inventario"), ("s02", "Problemas v1"),
           ("s03", "Qué se hizo"), ("s04", "Archivos generados"),
           ("s05", "Reglas de calidad"), ("s06", "Lo que no se hizo"), ("s07", "Extensiones"),
           ("s08", "Intervención v2.2.0"), ("s09", "Intervención v2.3.0"),
           ("s10", "Próximos pasos")]
    return page("R10 · Reporte de intervención documental", "Reporte de la intervención realizada sobre "
                "el corpus documental del ecosistema Thimpson Express.", body, toc,
                [("", "Reporte"), ("ok", "Intervención completada")],
                crumb='<a href="index.html">Índice</a> / Referencias / R10')


def build_index(stages, ref_files):
    # Build the master index dynamically
    etapas = "".join(
        f'<a href="E{s["num"]}_{slug(s["title"])}.html"><span class="num">{s["num"]}</span>{s["title"]}</a>'
        for s in stages
    )
    # Actually filenames fixed; build explicit list
    return None


def slug(text):
    import re
    t = text.lower()
    t = t.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u").replace("ñ", "n")
    t = re.sub(r"[^a-z0-9]+", "_", t).strip("_")
    return t
