"""Fuente única y autorizada de conteos del corpus.
Deriva C1-C4: todos los verificadores y documentos deben usar estas constantes.
"""

# Conteos oficiales del corpus v2.5.0 (línea base)
N_STAGES = 24          # Etapas E00-E23
N_REFS = 12            # Referencias R00-R11
N_PROMPTS = 72         # Prompts P-00-P-23 (3 por etapa × 24)
TABLES = 112           # Tablas en schema/model.yaml
SCHEMAS = 15           # Esquemas en model.yaml
ADRS = 29              # ADRs en R04_HTML (ADR-001..029)

# Derivados para consistencia
ENDPOINTS_VERIFICADOS = 156  # Lo que verify_links.py efectivamente cuenta
ENDPOINTS_INDEX_JSON = 156   # Únicos en docs/index.json (pares método+ruta), igual que verify_links.py

# Literales prohibidos (deben aparecer 0 veces en los tools/*.py)
# Los dos primeros los checa verify_links.py; los dos siguientes son hallazgos de auditoría.
LITERALES_PROHIBIDOS = [
    "Laravel 11",
    "PHP 8.3",
    "Tailwind 3",
    "AdminLTE 3.2",
    "108 tablas",  # conteo obsoleto
    "110 tablas",  # conteo obsoleto
    "111 tablas",  # conteo obsoleto
    "12 ADRs",   # vs 17 reales (o 24 en DECISIONS_LOG) - usar ADRs de R04
    # Consistencia: index.json dice 171, verify_links.py cuenta 156
    "CONSISTENCIA_ENDPOINTS",
]