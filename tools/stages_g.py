"""
stages_g.py - Datos de las etapas E21 a E23.
CI/CD, seguridad integral y operación/lanzamiento en Ocotal.
"""

S = []

# ---------------------------------------------------------------------------
E21 = {
    "num": "21",
    "title": "CI/CD, DevOps y observabilidad",
    "platform": "Transversal",
    "pill": "tr",
    "repo": "Todos los repos",
    "phase": "Fase 6 · Plataforma",
    "sprint": "Sprints 44–46 (semanas 87–92)",
    "criticality": "Alta · sin esto no se despliega con confianza",
    "owner": "DevOps/SRE + Tech Lead",
    "depends": ["E20"],
    "related": ["E22", "E23"],
    "kpi_primary": ("< 30 min", "de commit a producción"),
    "kpi_secondary": ("≥ 99.9%", "disponibilidad de la API"),
    "rule": "La infraestructura se describe como código. Ningún cambio manual en producción sin "
            "registro. Si un despliegue no se puede reproducir en staging, no se despliega.",
    "exec": "Ocho repositorios, tres entornos y un equipo pequeño exigen automatización total. Esta "
            "etapa construye el pipeline de CI/CD por repositorio, la infraestructura como código, los "
            "entornos reproducibles, los respaldos automatizados y la observabilidad completa. El "
            "objetivo es que un commit aprobado llegue a producción en menos de 30 minutos con cero "
            "pasos manuales y con capacidad de rollback en minutos.",
    "objective": "Construir CI/CD, infraestructura como código, entornos reproducibles, respaldos y "
                 "observabilidad completa con rollback probado.",
    "krs": [
        "De commit a producción en menos de 30 minutos por repositorio.",
        "Rollback en menos de 5 minutos probado.",
        "Infraestructura 100% como código, sin cambios manuales.",
        "Respaldos diarios con restauración probada mensualmente.",
        "Observabilidad con trazas, métricas y logs correlacionados por request_id.",
        "Disponibilidad de la API ≥ 99.9% mensual.",
    ],
    "in_scope": [
        "Pipeline de CI por repositorio: lint, pruebas, build, seguridad.",
        "Pipeline de CD: despliegue a staging y producción con aprobación.",
        "Infraestructura como código: servidores, base de datos, Redis, Reverb.",
        "Contenedores y orquestación con Docker Compose o equivalente.",
        "Gestión de secretos y variables por entorno.",
        "Respaldos automatizados y pruebas de restauración.",
        "OpenTelemetry, Sentry y Prometheus/Grafana.",
        "Alertas con runbooks y guardias de turno.",
        "Plan de capacidad y escalado horizontal.",
    ],
    "out_scope": [
        "Multi-región y alta disponibilidad avanzada (fase posterior).",
        "Kubernetes (se evalúa cuando Docker Compose no alcance).",
        "CDN global.",
    ],
    "interfaces": [
        ["E20", "Ejecuta", "Pipeline de calidad"],
        ["E01", "Respalda", "Base de datos y archivos"],
        ["E22", "Cumple", "Hardening de servidores y secretos"],
        ["E23", "Provee", "Entorno productivo para el piloto"],
    ],
    "diagram": """Commit --> CI (lint + test + build + security)
        |
        +--> staging (auto) --> smoke tests
        |
        +--> aprobación --> producción (blue/green o rolling)
        |
        +--> migraciones --> health check --> monitoreo
        |
        Si falla: rollback automático + alerta""",
    "arch": [
        ["GitHub Actions", "CI/CD", "Workflows por repo", "Secrets por entorno"],
        ["Docker", "Contenedores", "Docker Compose", "Entornos reproducibles"],
        ["PostgreSQL", "Base de datos", "Managed o propio", "Respaldos + WAL archivado"],
        ["Redis", "Caché y colas", "Redis 7", "Persistencia y monitoreo"],
        ["Reverb", "WebSocket", "Servicio dedicado", "Escalado horizontal futuro"],
        ["OpenTelemetry", "Trazas y métricas", "OTel Collector", "Correlación por request_id"],
        ["Sentry", "Errores", "Sentry", "Release tracking y source maps"],
        ["Grafana", "Paneles", "Prometheus + Grafana", "Dashboards por servicio"],
    ],
    "decisions": [
        "<strong>Blue/green o rolling con health check</strong> antes de cortar el tráfico.",
        "<strong>Migraciones compatibles hacia atrás</strong>: primero la base, luego el código.",
        "<strong>Secretos en el gestor del proveedor</strong>, nunca en el repositorio.",
        "<strong>Observabilidad desde el día uno</strong>, no como añadido final.",
    ],
    "tables": [
        ["<code>ops.despliegues</code>", "Historial de despliegues", "Commit, entorno, resultado, duración"],
        ["<code>ops.respaldos</code>", "Respaldos", "Tipo, fecha, verificación"],
        ["<code>ops.incidentes</code>", "Incidentes", "Severidad, duración, causa raíz"],
        ["<code>ops.runbooks</code>", "Runbooks", "Enlace por alerta"],
    ],
    "data_invariants": [
        "Toda migración es compatible con la versión previa del código durante el despliegue.",
        "Todo despliegue deja registro con commit y resultado.",
        "Todo respaldo se prueba con restauración al menos una vez al mes.",
    ],
    "endpoints": [
        ["GET", "/health", "Salud del servicio", "Pública (sin datos)"],
        ["GET", "/ready", "Listo para tráfico", "Pública (sin datos)"],
        ["GET", "/metrics", "Métricas Prometheus", "Red interna"],
        ["POST", "/api/v1/admin/ops/deployments", "Registrar despliegue", "Servicio autenticado"],
    ],
    "rules": [
        ["OPS-01", "Ningún cambio manual en producción sin ticket y registro.", "Auditoría"],
        ["OPS-02", "Toda migración es compatible hacia atrás.", "Revisión de PR"],
        ["OPS-03", "Rollback probado antes de cada release.", "Evidencia en el pipeline"],
        ["OPS-04", "Respaldos diarios y restauración mensual probada.", "Reporte mensual"],
        ["OPS-05", "Toda alerta apunta a un runbook.", "Revisión de alertas"],
        ["OPS-06", "Secretos solo en el gestor del proveedor.", "Escaneo"],
    ],
    "edge": [
        "Despliegue parcialmente aplicado: el health check falla y se revierte automáticamente.",
        "Migración lenta en tabla grande: se ejecuta fuera del despliegue con estrategia online.",
        "Caída de un worker: Horizon reintenta en otro nodo.",
        "Proveedor de nube con incidente: runbook de degradación documentado.",
    ],
    "tasks": [
        ("Diseñar la topología de entornos y el plan de capacidad.", "Documento de infra", "1 d", "—"),
        ("Implementar pipelines de CI por repositorio.", "CI operativo", "2 d", "T-21.01"),
        ("Implementar CD con despliegue a staging y producción.", "CD operativo", "2 d", "T-21.02"),
        ("Codificar la infraestructura con Docker Compose.", "IaC operativo", "2.5 d", "T-21.03"),
        ("Configurar gestión de secretos por entorno.", "Secretos", "1 d", "T-21.04"),
        ("Implementar respaldos automatizados y prueba de restauración.", "Backups", "1.5 d", "T-21.04"),
        ("Implementar OpenTelemetry, Sentry y Prometheus/Grafana.", "Observabilidad", "2.5 d", "T-21.03"),
        ("Configurar alertas con runbooks y guardias.", "Alertas", "1.5 d", "T-21.07"),
        ("Probar rollback de extremo a extremo.", "Evidencia de rollback", "1 d", "T-21.08"),
    ],
    "prompts": [{
        "id": "P-21-B",
        "name": "CI/CD y observabilidad",
        "when": "etapa 21",
        "role": "DevOps/SRE senior con experiencia en plataformas Laravel.",
        "context": [
            "Ocho repositorios, tres entornos, equipo pequeño.",
            "Stack: Docker, GitHub Actions, PostgreSQL, Redis, Reverb.",
            "Objetivo: commit a producción en menos de 30 min.",
        ],
        "goal": "Construir CI/CD, infraestructura como código, respaldos y observabilidad con rollback probado.",
        "files": [".github/workflows/*", "docker-compose*.yml", "infra/*", "observability/*"],
        "avoid": ["Cambios manuales en producción", "Migraciones destructivas en el despliegue",
                  "Secretos en el repositorio", "Observabilidad como añadido final"],
        "rules": [
            "Infraestructura como código.",
            "Migraciones compatibles hacia atrás.",
            "Rollback probado antes de cada release.",
            "Toda alerta apunta a un runbook.",
        ],
        "steps": [
            "Diseña entornos y capacidad.",
            "Implementa pipelines de CI por repositorio.",
            "Implementa CD con aprobación y health checks.",
            "Codifica la infraestructura con Docker Compose.",
            "Configura secretos por entorno.",
            "Implementa respaldos y prueba de restauración.",
            "Implementa trazas, métricas y logs correlacionados.",
            "Configura alertas y prueba el rollback.",
        ],
        "verify": ["Pipeline completo verde en un commit de prueba",
                   "Rollback cronometrado en menos de 5 min",
                   "Restauración de respaldo verificada",
                   "Alertas disparadas en prueba controlada"],
        "accept": ["Commit a producción &lt; 30 min.", "Rollback &lt; 5 min.",
                   "Infra 100% como código.", "Observabilidad operativa."],
        "output": "Pipelines, infraestructura y runbooks.",
        "budget": "Máximo 30 archivos de configuración.",
    }],
    "tests": {
        "unit": ["No aplica: esta etapa es infraestructura."],
        "integration": ["Despliegue a staging y producción con smoke tests.", "Restauración de respaldo verificada."],
        "stress": ["Carga sostenida durante 30 min con métricas estables.", "Failover de un worker."],
        "acceptance": [
            ("Commit a producción &lt; 30 min.", "Cronometraje del pipeline"),
            ("Rollback &lt; 5 min.", "Evidencia cronometrada"),
            ("Respaldos probados.", "Acta de restauración"),
            ("Alertas con runbook.", "Prueba de disparo"),
            ("Disponibilidad ≥ 99.9%.", "Reporte mensual"),
        ],
    },
    "security": [
        "Hardening de servidores y contenedores.",
        "Gestión de secretos por entorno.",
        "TLS obligatorio y HSTS.",
        "Escaneo de imágenes de contenedor.",
    ],
    "observ": [
        ["Disponibilidad de la API", "≥ 99.9%", "Uptime"],
        ["Tiempo de despliegue", "&lt; 30 min", "CI metrics"],
        ["Tiempo de rollback", "&lt; 5 min", "Prueba periódica"],
        ["MTTR", "&lt; 30 min", "Incidentes"],
    ],
    "business_metrics": ["Deploys por semana", "Incidentes por release", "Tiempo de recuperación"],
    "risks": [
        ["Despliegue sin rollback", "Alta", "Caída prolongada", "Rollback probado por release"],
        ["Secretos filtrados", "Alta", "Compromiso total", "Gestor de secretos + escaneo"],
        ["Respaldos no probados", "Media", "Pérdida de datos", "Restauración mensual obligatoria"],
    ],
    "dod": [
        "Pipelines operativos en los 8 repos.",
        "Infraestructura como código.",
        "Respaldos y restauración probados.",
        "Observabilidad y alertas operativas.",
        "Rollback probado y documentado.",
    ],
    "artifacts": ["Pipelines", "Infraestructura", "Runbooks", "Dashboards", "Reporte de disponibilidad"],
    "nav": [["E22 · Seguridad", "E22_Seguridad_Privacidad_Cumplimiento.html"], ["E23 · Lanzamiento", "E23_Operacion_Lanzamiento_Ocotal.html"], ["R08 · Runbooks", "R08_Runbooks_SRE.html"]],
}
S.append(E21)

# ---------------------------------------------------------------------------
E22 = {
    "num": "22",
    "title": "Seguridad, privacidad y cumplimiento",
    "platform": "Transversal",
    "pill": "tr",
    "repo": "Todos los repos",
    "phase": "Fase 6 · Cumplimiento",
    "sprint": "Sprints 46–48 (semanas 91–96)",
    "criticality": "Crítica · sin esto no se opera legalmente",
    "owner": "Seguridad + Legal + DPO",
    "depends": ["E03", "E19", "E21"],
    "related": ["E23"],
    "kpi_primary": ("0", "incidentes de fuga de datos"),
    "kpi_secondary": ("100%", "controles del marco implementados"),
    "rule": "La seguridad no es una lista de tareas: es una propiedad del sistema. El cumplimiento "
            "legal no se improvisa en el lanzamiento; se construye en cada etapa y se audita aquí.",
    "exec": "El ecosistema maneja datos personales (teléfonos, direcciones, documentos), dinero y "
            "operaciones logísticas. En Nicaragua aplican la Ley 787 de Protección de Datos Personales, "
            "la Ley 822 de Concertación Tributaria y la Ley 185 - Código del Trabajo, además de "
            "obligaciones contables y de conservación. Esta etapa consolida el marco: clasificación de "
            "datos, cifrado, gestión de secretos, auditoría, políticas de retención, derechos del "
            "titular, respuesta a incidentes y pruebas de seguridad (SAST/DAST/penetración). El "
            "resultado es un informe de cumplimiento y un plan de respuesta a incidentes probado.",
    "objective": "Consolidar el marco de seguridad y cumplimiento: clasificación, cifrado, auditoría, "
                 "retención, derechos del titular, respuesta a incidentes y pruebas de seguridad.",
    "krs": [
        "100% de controles del marco implementados o con plan de mitigación aprobado.",
        "Cero datos personales en logs verificado por muestreo.",
        "Prueba de penetración sin hallazgos críticos abiertos.",
        "Política de retención y borrado implementada para cada tipo de dato.",
        "Procedimiento de respuesta a incidentes probado en menos de 1 hora.",
        "Derechos del titular (acceso, rectificación, supresión) operativos.",
    ],
    "in_scope": [
        "Clasificación de datos: público, interno, confidencial, sensible.",
        "Cifrado en tránsito y en reposo; cifrado de columna para datos sensibles.",
        "Gestión de secretos y rotación.",
        "Auditoría de accesos y acciones con retención de 5 años.",
        "Políticas de retención y borrado por tipo de dato.",
        "Derechos del titular y procedimiento de atención.",
        "Respuesta a incidentes y notificación.",
        "Pruebas SAST, DAST y de penetración.",
        "Política de cookies y consentimiento.",
        "Términos, privacidad y acuerdos de licencia.",
    ],
    "out_scope": [
        "Certificaciones formales (ISO 27001, SOC 2) — fase posterior.",
        "Legalización notarial de contratos.",
    ],
    "interfaces": [
        ["E03", "Extiende", "Seguridad perimetral"],
        ["E19", "Cumple", "Datos de facturación y comprobantes"],
        ["E21", "Cumple", "Hardening de infraestructura"],
        ["E23", "Provee", "Cumplimiento para el lanzamiento"],
    ],
    "diagram": """Clasificación de datos
        |
        +--> cifrado (tránsito + reposo + columna)
        +--> auditoría (5 años) + retención por tipo
        +--> derechos del titular (acceso, rectificación, supresión)
        +--> respuesta a incidentes (detección, contención, erradicación, recuperación)
        |
        Pruebas: SAST + DAST + penetración --> informe de cumplimiento""",
    "arch": [
        ["SAST", "Análisis estático de seguridad", "Semgrep / CodeQL", "En CI por PR"],
        ["DAST", "Pruebas dinámicas", "OWASP ZAP", "Contra staging"],
        ["Secretos", "Gestión", "Gestor del proveedor", "Rotación documentada"],
        ["Auditoría", "Registro", "audit_logs particionado", "Retención 5 años"],
        ["Cifrado", "Protección", "TLS + pgcrypto", "Columna para datos sensibles"],
        ["Respuesta", "Incidentes", "Runbook + equipo", "Simulacro probado"],
    ],
    "decisions": [
        "<strong>Clasificación por campo, no por tabla</strong>: un mismo registro mezcla niveles.",
        "<strong>Cifrado de columna para documento de identidad y licencia</strong>, con clave rotativa.",
        "<strong>Auditoría inmutable por 5 años</strong> para cumplir conservación contable.",
        "<strong>Derechos del titular con SLA de 15 días</strong> y registro de cada solicitud.",
    ],
    "tables": [
        ["<code>core.clasificaciones_datos</code>", "Clasificación por campo", "Nivel y justificación"],
        ["<code>core.registros_consentimiento</code>", "Consentimientos", "Versión de política y fecha"],
        ["<code>core.solicitudes_titular_datos</code>", "Solicitudes del titular", "Tipo, estado, SLA"],
        ["<code>core.registro_incidentes</code>", "Incidentes de seguridad", "Severidad, causa raíz, lecciones"],
        ["<code>core.politicas_retencion</code>", "Retención por tipo de dato", "Plazo y acción al vencer"],
    ],
    "data_invariants": [
        "Toda tabla con datos personales tiene clasificación documentada.",
        "Todo dato sensible cifrado a nivel de columna se descifra solo en el servidor.",
        "Toda solicitud del titular se responde dentro del SLA.",
        "Todo incidente de seguridad se registra con causa raíz y lecciones.",
    ],
    "endpoints": [
        ["POST", "/api/v1/privacy/requests", "Solicitar acceso/rectificación/supresión", "Titular autenticado"],
        ["GET", "/api/v1/privacy/requests/{id}", "Estado de la solicitud", "Titular o staff"],
        ["GET", "/api/v1/admin/security/incidents", "Incidentes", "Permiso security.audit"],
        ["POST", "/api/v1/admin/security/incidents", "Registrar incidente", "Staff autorizado"],
        ["GET", "/api/v1/admin/security/audit-report", "Informe de cumplimiento", "Super admin"],
    ],
    "rules": [
        ["SEC-01", "Cero datos personales en logs.", "Muestreo automatizado"],
        ["SEC-02", "Toda respuesta a incidente en menos de 1 hora.", "Simulacro"],
        ["SEC-03", "Toda solicitud del titular se atiende en 15 días.", "Métrica de SLA"],
        ["SEC-04", "Toda vulnerabilidad crítica se corrige o mitiga antes del release.", "Gate de seguridad"],
        ["SEC-05", "Retención implementada por tipo de dato.", "Auditoría de tablas"],
        ["SEC-06", "Términos y privacidad aceptados antes de usar el servicio.", "Flujo de registro"],
    ],
    "edge": [
        "Solicitud de supresión con órdenes abiertas: se suprimen datos personales pero se conservan los contables.",
        "Incidente detectado en fin de semana: runbook de guardia y escalamiento.",
        "Vulnerabilidad en dependencia sin parche: mitigación temporal y monitoreo.",
    ],
    "tasks": [
        ("Clasificar todos los datos del ecosistema.", "Matriz de clasificación", "1.5 d", "—"),
        ("Implementar cifrado de columna para datos sensibles.", "Migración + servicio", "2 d", "T-22.01"),
        ("Implementar políticas de retención y borrado.", "Jobs + tablas", "1.5 d", "T-22.01"),
        ("Implementar derechos del titular.", "Flujo completo", "2 d", "T-22.03"),
        ("Implementar respuesta a incidentes y simulacro.", "Runbook + simulacro", "1.5 d", "T-22.04"),
        ("Configurar SAST y DAST en CI.", "Escaneo automático", "1 d", "T-22.01"),
        ("Ejecutar prueba de penetración y corregir hallazgos.", "Informe de pentest", "3 d", "T-22.06"),
        ("Redactar términos, privacidad y acuerdos de licencia.", "Documentos legales", "2 d", "T-22.01"),
        ("Publicar informe de cumplimiento.", "Informe firmado", "1 d", "T-22.08"),
    ],
    "prompts": [{
        "id": "P-22-B",
        "name": "Marco de seguridad y cumplimiento",
        "when": "etapa 22",
        "role": "Ingeniero de seguridad y DPO con conocimiento del marco legal nicaragüense.",
        "context": [
            "Leyes relevantes: 787 (Protección de Datos Personales), 822 (Concertación Tributaria), 185 (Código del Trabajo).",
            "Datos sensibles: documento de identidad, licencia, dirección, teléfono, ubicación.",
            "Retención contable: 5 años.",
        ],
        "goal": "Consolidar seguridad y cumplimiento con clasificación, cifrado, auditoría, retención, derechos del titular y pruebas.",
        "files": ["docs/compliance/*", "app/Modules/Ops/Domain/Privacy/*", "tests/Security/*", ".github/workflows/security.yml"],
        "avoid": ["Inventar obligaciones legales no verificadas", "Guardar datos sin clasificación",
                  "Omitir derechos del titular", "Ignorar hallazgos de penetración"],
        "rules": [
            "Clasificación por campo.",
            "Cifrado de columna para datos sensibles.",
            "Auditoría inmutable por 5 años.",
            "SAST/DAST en CI y pentest antes del release.",
        ],
        "steps": [
            "Clasifica todos los datos del ecosistema.",
            "Implementa cifrado de columna y políticas de retención.",
            "Implementa derechos del titular.",
            "Configura SAST y DAST.",
            "Ejecuta prueba de penetración y corrige hallazgos.",
            "Redacta términos, privacidad y acuerdos.",
            "Ejecuta simulacro de incidente y publica el informe.",
        ],
        "verify": ["SAST sin hallazgos críticos", "DAST contra staging", "Pentest sin críticos abiertos",
                   "Simulacro de incidente en menos de 1 hora"],
        "accept": ["100% de controles implementados o mitigados.", "Cero PII en logs.",
                   "Pentest sin críticos.", "Informe de cumplimiento firmado."],
        "output": "Informe de cumplimiento y plan de respuesta.",
        "budget": "Máximo 25 archivos. Sin certificaciones formales.",
    }],
    "tests": {
        "unit": ["Validación de clasificación.", "Cifrado y descifrado.", "Cálculo de retención."],
        "integration": ["Derechos del titular operativos.", "Auditoría inmutable verificada.",
                        "SAST/DAST en CI.", "Pentest sin hallazgos críticos."],
        "stress": ["Simulacro de incidente de fuga de datos.", "Carga de solicitudes del titular."],
        "acceptance": [
            ("Controles implementados.", "Informe de cumplimiento"),
            ("Cero PII en logs.", "Muestreo automatizado"),
            ("Pentest sin críticos.", "Informe de pentest"),
            ("Derechos operativos.", "Prueba de los 3 derechos"),
            ("Simulacro en menos de 1 h.", "Evidencia cronometrada"),
        ],
    },
    "security": [
        "SAST/DAST/penetración en el pipeline.",
        "Gestión de vulnerabilidades con SLA por severidad.",
        "Formación del equipo en seguridad.",
    ],
    "observ": [
        ["Incidentes de fuga", "0", "Incident log"],
        ["Solicitudes del titular fuera de SLA", "0", "Métrica de SLA"],
        ["Hallazgos de pentest críticos", "0", "Informe"],
    ],
    "business_metrics": ["Costo de cumplimiento", "Incidentes por trimestre", "Tiempo de respuesta"],
    "risks": [
        ["Fuga de datos personales", "Alta", "Sanciones y pérdida de confianza", "Cifrado + auditoría + pruebas"],
        ["Incumplimiento legal", "Alta", "Sanciones regulatorias", "Marco legal revisado por abogado"],
        ["Incidente no detectado", "Media", "Daño prolongado", "Monitoreo + simulacros"],
    ],
    "dod": [
        "Marco de seguridad y cumplimiento implementado.",
        "Pruebas de seguridad sin críticos.",
        "Derechos del titular operativos.",
        "Términos y privacidad publicados y aceptados.",
        "Informe de cumplimiento firmado.",
    ],
    "artifacts": ["Matriz de clasificación", "Políticas", "Términos y privacidad", "Informe de pentest", "Informe de cumplimiento", "Runbook de incidentes"],
    "nav": [["E21 · CI/CD", "E21_CI_CD_DevOps_Observabilidad.html"], ["E23 · Lanzamiento", "E23_Operacion_Lanzamiento_Ocotal.html"], ["R08 · Runbooks", "R08_Runbooks_SRE.html"]],
}
S.append(E22)

# ---------------------------------------------------------------------------
E23 = {
    "num": "23",
    "title": "Operación, piloto y lanzamiento en Ocotal",
    "platform": "Transversal",
    "pill": "tr",
    "repo": "Todos los repos",
    "phase": "Fase 7 · Lanzamiento",
    "sprint": "Sprints 48–52 (semanas 95–104)",
    "criticality": "Crítica · aquí se valida con clientes reales",
    "owner": "Operations Manager + CEO + Tech Lead",
    "depends": ["E04", "E05", "E09", "E10", "E13", "E17", "E21", "E22"],
    "related": [],
    "kpi_primary": ("≥ 95%", "entregas a tiempo en el piloto"),
    "kpi_secondary": ("< 2%", "tasa de cancelación por error"),
    "rule": "El lanzamiento no es el final del desarrollo: es el inicio de la operación real. El piloto "
            "es controlado, medido y reversible. No se lanza al público sin métricas base y sin plan de "
            "contingencia.",
    "exec": "Todo el trabajo anterior se valida aquí con clientes, riders y negocios reales en Ocotal. "
            "El piloto es controlado: un número limitado de riders, negocios y clientes, con métricas "
            "diarias y una reunión de revisión cada mañana. Esta etapa define el plan de piloto, el "
            "checklist de lanzamiento, la capacitación, la gestión de incidencias, las métricas base y "
            "el plan de mejora continua. El resultado es el lanzamiento comercial documentado y la "
            "transición a operación sostenida.",
    "objective": "Ejecutar el piloto controlado en Ocotal, validar la operación real y preparar el "
                 "lanzamiento comercial con métricas base y plan de mejora.",
    "krs": [
        "Piloto de 4 semanas con métricas diarias y revisión cada mañana.",
        "≥ 95% de entregas a tiempo en el piloto.",
        "Tasa de cancelación por error &lt; 2%.",
        "Capacitación completada para riders, negocios y equipo.",
        "Plan de mejora con hallazgos priorizados y dueños.",
        "Lanzamiento comercial documentado con fecha y criterios.",
    ],
    "in_scope": [
        "Plan de piloto con alcance, duración y criterios de éxito.",
        "Checklist de lanzamiento por plataforma.",
        "Capacitación de riders, negocios y equipo administrativo.",
        "Gestión de incidencias con severidad y SLA.",
        "Métricas diarias: pedidos, entregas, tiempos, cancelaciones, satisfacción.",
        "Plan de mejora continua con hallazgos y dueños.",
        "Comunicación y marketing local inicial.",
        "Transición a operación sostenida con guardias y runbooks.",
        "Plan de expansión geográfica gradual (ADR-026): Ocotal → resto de municipios de Nueva Segovia → Somoto y Madriz → todos los municipios de Madriz → departamentos del centro y el Pacífico → Managua.",
        "Operación del piloto de entregas en motocicleta en el horario de los riders: lunes a sábado de 09:00 a 22:00 y domingo de 09:00 a 17:00 (America/Managua); los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson y los negocios gestionan su propio horario.",
    ],
    "out_scope": [
        "Desarrollo de funcionalidad nueva durante el piloto.",
        "Cambios de arquitectura o de stack.",
        "Operación del piloto de entregas en motocicleta fuera del horario de los riders; los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson.",
        "Abrir sedes fuera de Ocotal antes de cumplir los KPIs del piloto; la ruta de expansión queda documentada y cada salto se autoriza con evidencia de E23.",
    ],
    "interfaces": [
        ["E05", "Usa", "Consola operativa"],
        ["E13", "Usa", "App del rider"],
        ["E17", "Usa", "Motor de asignación"],
        ["E21/E22", "Cumple", "Infraestructura y cumplimiento"],
    ],
    "diagram": """Preparación --> Capacitación --> Piloto (4 semanas)
        |                |                |
        |                |                +--> métricas diarias
        |                |                +--> incidencias
        |                |                +--> revisión matutina
        |                |                |
        v                v                v
   Checklist de    Materiales y     Plan de mejora
   lanzamiento     manuales         (hallazgos + dueños)
        |
        v
   Lanzamiento comercial --> operación sostenida""",
    "arch": [
        ["Piloto", "Operación controlada", "Plan documentado", "Número limitado de actores"],
        ["Métricas", "Medición diaria", "Dashboard operativo", "Pedidos, entregas, tiempos, cancelaciones, NPS"],
        ["Incidencias", "Gestión", "Soporte con SLA", "Severidad y escalamiento"],
        ["Capacitación", "Preparación", "Manuales y sesiones", "Riders, negocios, equipo"],
        ["Mejora", "Iteración", "Backlog priorizado", "Dueños y fechas"],
        ["Comunicación", "Lanzamiento", "Canales locales", "Redes, radio, boca a boca"],
    ],
    "decisions": [
        "<strong>Piloto de 4 semanas</strong> antes de abrir al público completo.",
        "<strong>Métricas diarias con reunión matutina</strong> de 15 minutos.",
        "<strong>Ninguna funcionalidad nueva durante el piloto</strong>: solo correcciones de bloqueantes.",
        "<strong>Plan de contingencia</strong> documentado: riders de respaldo, canal alterno de atención.",
    ],
    "tables": [
        ["<code>ops.metricas_piloto</code>", "Métricas diarias del piloto", "Por día y por zona"],
        ["<code>ops.incidentes</code>", "Incidencias", "Severidad, SLA, resolución"],
        ["<code>ops.sesiones_capacitacion</code>", "Capacitaciones", "Asistentes y material"],
        ["<code>ops.lista_verificacion_lanzamiento</code>", "Checklist de lanzamiento", "Ítem, responsable, estado"],
    ],
    "data_invariants": [
        "Toda incidencia se registra con severidad y fecha de resolución.",
        "Toda métrica diaria se publica antes de la reunión matutina.",
        "Ningún lanzamiento se declara sin checklist completo.",
    ],
    "endpoints": [
        ["—", "—", "Esta etapa no implementa endpoints nuevos.", "—"],
        ["Ops", "Métricas del piloto", "Dashboard administrativo", "Permiso ops.view"],
    ],
    "rules": [
        ["LCH-01", "El piloto dura al menos 4 semanas con métricas diarias.", "Plan de piloto"],
        ["LCH-02", "Ninguna funcionalidad nueva durante el piloto.", "Acuerdo de equipo"],
        ["LCH-03", "Incidentes críticos se resuelven en menos de 2 horas.", "SLA"],
        ["LCH-04", "El checklist de lanzamiento debe estar al 100%.", "Revisión final"],
        ["LCH-05", "Las métricas base se documentan antes del lanzamiento comercial.", "Acta"],
        ["LCH-06", "El plan de mejora tiene dueños y fechas.", "Backlog"],
        ["LCH-07", "Ninguna sucursal nueva se abre sin cumplir los KPIs del piloto anterior; la expansión sigue la ruta de ADR-026 y usa el modelo de tenant por sucursal de ADR-025.", "Acta de autorización de expansión"],
        ["LCH-08", "El piloto de entregas en motocicleta opera solo en el horario de los riders; fuera de él no se despachan entregas en motocicleta. Los repartidores y conductores propios y los socioconductores se apegan al horario de la plataforma; los servicios de los socioconductores fuera de horario no son responsabilidad de Servicio Express Thimpson y los negocios gestionan su propio horario.", "Revisión de bitácora y registros"],
    ],
    "edge": [
        "Rider clave se enferma: riders de respaldo capacitados y listos.",
        "Caída de WhatsApp el día del lanzamiento: canal alterno por SMS y llamada.",
        "Pico de demanda inesperado: cola de espera y comunicación clara al cliente.",
        "Negocio con problemas en el primer pedido: atención prioritaria y compensación.",
    ],
    "tasks": [
        ("Definir plan de piloto con alcance, duración y criterios.", "Plan de piloto", "1 d", "—"),
        ("Construir checklist de lanzamiento por plataforma.", "Checklist", "1 d", "T-23.01"),
        ("Preparar materiales y sesiones de capacitación.", "Material de capacitación", "2 d", "T-23.01"),
        ("Ejecutar capacitación de riders y negocios.", "Sesiones realizadas", "2 d", "T-23.03"),
        ("Configurar métricas diarias y dashboard del piloto.", "Dashboard", "1.5 d", "T-23.01"),
        ("Ejecutar el piloto de 4 semanas con revisión diaria.", "Bitácora del piloto", "4 sem", "T-23.05"),
        ("Gestionar incidencias y mantener el SLA.", "Informe de incidencias", "Continuo", "T-23.06"),
        ("Elaborar plan de mejora con hallazgos y dueños.", "Plan de mejora", "1.5 d", "T-23.06"),
        ("Preparar lanzamiento comercial y comunicación local.", "Plan de comunicación", "2 d", "T-23.07"),
        ("Transición a operación sostenida con guardias.", "Runbooks + guardias", "1 d", "T-23.08"),
    ],
    "prompts": [{
        "id": "P-23-B",
        "name": "Piloto y lanzamiento en Ocotal",
        "when": "etapa 23, al final del proyecto",
        "role": "Operations Manager senior con experiencia en lanzamientos de plataformas logísticas.",
        "context": [
            "Operación inicial en Ocotal, Nueva Segovia, Nicaragua.",
            "Riders en moto; negocios locales; clientes con datos móviles.",
            "Toda la infraestructura y cumplimiento ya implementados (E21, E22).",
        ],
        "goal": "Ejecutar el piloto controlado, validar la operación real y preparar el lanzamiento comercial.",
        "files": ["docs/ops/pilot-plan.md", "docs/ops/launch-checklist.md", "docs/ops/runbooks/*"],
        "avoid": ["Implementar funcionalidad nueva", "Cambiar arquitectura durante el piloto",
                  "Lanzar sin métricas base", "Omitir la capacitación"],
        "rules": [
            "Piloto de 4 semanas con métricas diarias.",
            "Ninguna funcionalidad nueva durante el piloto.",
            "Incidentes críticos en menos de 2 horas.",
            "Checklist de lanzamiento al 100%.",
        ],
        "steps": [
            "Define el plan de piloto y el checklist de lanzamiento.",
            "Prepara materiales y ejecuta la capacitación.",
            "Configura métricas diarias y el dashboard del piloto.",
            "Ejecuta el piloto con revisión matutina.",
            "Gestiona incidencias y mantiene el SLA.",
            "Elabora el plan de mejora con hallazgos y dueños.",
            "Prepara la comunicación y el lanzamiento comercial.",
            "Transiciona a operación sostenida con guardias.",
        ],
        "verify": ["Checklist de lanzamiento al 100%", "Métricas base documentadas",
                   "Plan de mejora con dueños y fechas", "Simulacro de incidente exitoso"],
        "accept": ["Piloto de 4 semanas completado.", "≥ 95% entregas a tiempo.",
                   "Cancelación por error &lt; 2%.", "Lanzamiento comercial documentado."],
        "output": "Acta de lanzamiento y plan de mejora.",
        "budget": "Sin código nuevo. Solo operación y documentación.",
    }],
    "tests": {
        "unit": ["No aplica: esta etapa es operación."],
        "integration": ["Recorrido completo de un pedido en el piloto.", "Simulacro de incidente."],
        "stress": ["Pico de demanda simulado con riders reales.", "Caída de un servicio durante el piloto."],
        "acceptance": [
            ("Piloto de 4 semanas completado.", "Bitácora del piloto"),
            ("≥ 95% entregas a tiempo.", "Reporte de métricas"),
            ("Cancelación por error &lt; 2%.", "Reporte de cancelaciones"),
            ("Checklist al 100%.", "Checklist firmado"),
            ("Plan de mejora con dueños.", "Backlog priorizado"),
        ],
    },
    "security": [
        "Verificación de cumplimiento antes del lanzamiento.",
        "Prueba de respuesta a incidentes en producción.",
        "Auditoría de accesos del equipo operativo.",
    ],
    "observ": [
        ["Entregas a tiempo", "≥ 95%", "Métrica diaria"],
        ["Cancelación por error", "&lt; 2%", "Métrica diaria"],
        ["Satisfacción (NPS)", "≥ 60", "Encuesta semanal"],
        ["MTTR", "&lt; 30 min", "Incidentes"],
    ],
    "business_metrics": ["Pedidos/día", "GMV piloto", "Riders activos", "Negocios activos", "Clientes recurrentes"],
    "risks": [
        ["Baja adopción", "Media", "Piloto sin datos suficientes", "Capacitación y comunicación local"],
        ["Incidencias no gestionadas", "Alta", "Pérdida de confianza", "SLA + guardias + runbooks"],
        ["Dependencia de una persona", "Media", "Operación frágil", "Documentación + rotación de guardias"],
    ],
    "dod": [
        "Piloto de 4 semanas completado con métricas.",
        "Checklist de lanzamiento al 100%.",
        "Plan de mejora con dueños y fechas.",
        "Métricas base documentadas.",
        "Lanzamiento comercial realizado y comunicado.",
        "Transición a operación sostenida completada.",
    ],
    "artifacts": ["Plan de piloto", "Checklist de lanzamiento", "Bitácora del piloto", "Plan de mejora", "Acta de lanzamiento", "Manuales"],
    "nav": [["E21 · CI/CD", "E21_CI_CD_DevOps_Observabilidad.html"], ["E22 · Seguridad", "E22_Seguridad_Privacidad_Cumplimiento.html"], ["R09 · Plan maestro", "R09_Plan_Maestro_Roadmap.html"]],
}
S.append(E23)
