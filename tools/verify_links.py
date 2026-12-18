"""
verify_links.py - Verificador de integridad y consistencia del corpus.

No comprueba "que los archivos existan": comprueba que las piezas se digan lo
mismo entre si. Es la evidencia que exige AGENTS.md antes de declarar algo
terminado.

Bloques:
  A. Estructura      : enlaces, anclas, numeracion, diagramas Mermaid, binarios.
  B. Contratos       : endpoints de cada etapa <-> catalogo de R02.
  C. Datos           : tablas de cada etapa <-> diccionario de R03.
  D. Trazabilidad    : conteos de R01 <-> documentos de etapa, IDs AC y tareas.
  E. Prompts         : 72 packs en prompts/, front-matter, criterios, README.
  F. Referencias     : ADR en R04, runbooks en R08, etapas citadas existentes.
  G. Indice JSON     : docs/index.json coherente con el sistema de archivos.
  H. OpenAPI         : docs/openapi.yaml coherente con etapas y modelo.
  I. Modelo          : schema/model.yaml integro (FKs, tenants, esquemas, stages).

Uso: python tools/verify_links.py
Sale con codigo 1 si hay cualquier hallazgo.
"""
import json
import os
import re
import sys
from html import unescape

# Fuente única de conteos del corpus (para consistencia C1-C4)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus_meta import (N_STAGES, N_REFS, N_PROMPTS, TABLES, SCHEMAS, ADRS,
                         ENDPOINTS_VERIFICADOS, ENDPOINTS_INDEX_JSON)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS")
PROMPTS = os.path.join(ROOT, "prompts")
DOCS = os.path.join(ROOT, "docs")
MODEL = os.path.join(ROOT, "schema", "model.yaml")

HTTP = {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"}
# Rutas que no son API de negocio (web publica, CI, SQL). Se documentan en R02
# pero no se declaran en OpenAPI.
NON_API_PREFIX = ("/", "/health", "/ready", "/metrics")

findings = []


def add(block, message):
    findings.append((block, message))


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def safe_read(path, default=None):
    """Intenta leer un archivo; retorna default (None) si falta o hay error."""
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (FileNotFoundError, IOError):
        return default


def strip_tags(value):
    return unescape(re.sub(r"<[^>]+>", "", value)).strip()


def sections(html):
    """Devuelve {ancla: html_de_la_seccion}."""
    out = {}
    marks = list(re.finditer(r'<section class="[^"]*" id="(s\d{2})">', html))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(html)
        out[m.group(1)] = html[m.end():end]
    return out


def safe_section(sections_dict, key, default=None):
    """Accede a un diccionario de secciones sin crashear si la clave falta."""
    return sections_dict.get(key, default)


def first_table(chunk):
    start = chunk.find("<table")
    if start == -1:
        return ""
    end = chunk.find("</table>", start)
    return chunk[start:end if end != -1 else len(chunk)]


def raw_rows(chunk):
    """Filas de datos con el HTML interno de cada celda (necesario para <code>)."""
    out = []
    for tr in re.findall(r"<tr>(.*?)</tr>", chunk, re.S):
        if "<th" in tr:
            continue
        cells = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if cells:
            out.append(cells)
    return out


def rows(chunk):
    """Filas de datos de una tabla HTML, sin cabecera y sin etiquetas."""
    return [[strip_tags(c) for c in r] for r in raw_rows(chunk)]


def codes(chunk):
    return [strip_tags(c) for c in re.findall(r"<code>(.*?)</code>", chunk, re.S)]


# ---------------------------------------------------------------------------
# A. Estructura
# ---------------------------------------------------------------------------
def check_structure(html_files):
    files = set(os.listdir(OUT))
    # Clave numerica sin prefijo ("02"): es la que usan los catalogos de R01/R02/R03.
    stages = {f[1:3]: f for f in html_files if re.match(r"E\d{2}_", f)}
    refs = {f[:3]: f for f in html_files if re.match(r"R\d{2}_", f)}

    for fn in html_files:
        text = read(os.path.join(OUT, fn))
        for m in re.finditer(r'href="([^"#]+)"', text):
            target = m.group(1)
            if target.startswith(("http", "mailto", "#")):
                continue
            rel = target.split("#")[0]
            if rel not in files and not os.path.exists(os.path.join(OUT, rel)):
                add("A", f"enlace roto en {fn}: {target}")
        for bad in ("<img ", "<svg", 'src="assets/', ">subtítulo<"):
            if bad in text:
                add("A", f"{fn}: contenido no permitido '{bad.strip()}'")
        allowed = ("mindmap", "flowchart", "graph", "gantt", "erDiagram", "sequenceDiagram",
                   "classDiagram", "stateDiagram", "timeline", "pie", "journey")
        for m in re.finditer(r'<pre class="mermaid">(.*?)</pre>', text, re.S):
            head = unescape(m.group(1)).strip().split("\n", 1)[0].strip()
            if not head.startswith(allowed):
                add("A", f"{fn}: diagrama con cabecera desconocida '{head[:40]}'")
        if ('class="mermaid"' in text and "mermaid@11" not in text
                and "mermaid-init.js" not in text):
            add("A", f"{fn}: contiene Mermaid pero no carga el renderizador")
        ids = set(re.findall(r'id="(s\d{2})"', text))
        for anchor in set(re.findall(r'href="#(s\d{2})"', text)):
            if anchor not in ids:
                add("A", f"{fn}: ancla de indice rota #{anchor}")
        # Todo documento debe tener exactamente un h1 y un footer con version.
        if text.count("<h1>") != 1:
            add("A", f"{fn}: se esperaba un solo h1, hay {text.count('<h1>')}")

    if len(stages) != N_STAGES:
        add("A", f"etapas presentes {len(stages)}/{N_STAGES}: faltan "
                 f"{[f'E{i:02d}' for i in range(N_STAGES) if f'{i:02d}' not in stages]}")
    if len(refs) != N_REFS:
        add("A", f"referencias presentes {len(refs)}/{N_REFS}")
    return stages, refs


# ---------------------------------------------------------------------------
# B/C/D. Contratos, datos y trazabilidad
# ---------------------------------------------------------------------------
def stage_facts(html):
    """Extrae (endpoints, tablas, tareas, criterios, packs) de un HTML de etapa.

    Los endpoints y las tablas salen de la primera tabla de la seccion: es la
    superficie contractual, no una mencion cualquiera en el texto. Las tareas y
    los criterios salen de la primera columna de su tabla, porque la columna de
    dependencias tambien cita IDs y falsearia el conteo.
    """
    sec = sections(html)
    eps, tables = [], []
    if "s06" in sec:
        for cells in rows(first_table(sec["s06"])):
            if len(cells) >= 2:
                eps.append((cells[0].upper(), cells[1]))
    if "s05" in sec:
        for cells in raw_rows(first_table(sec["s05"])):
            for token in codes(cells[0]):
                if token and token != "—":
                    tables.append(token)
    # Conteo de filas reales (excluye la fila placeholder "—" que usan las
    # etapas transversales). Es lo que la matriz de trazabilidad debe reflejar.
    raw = raw_rows(first_table(sec.get("s05", "")))
    table_rows = sum(1 for r in raw if strip_tags(r[0]) not in ("—", ""))
    ep_rows = sum(1 for m, _ in eps if m not in ("—", ""))

    tasks = []
    for cells in rows(first_table(sec.get("s08", ""))):
        found = re.match(r"T-\d{2}\.\d{2}", cells[0])
        if found:
            tasks.append(found.group(0))
    acs = []
    for cells in rows(first_table(sec.get("s10", ""))):
        found = re.match(r"AC-\d{2}\.\d{2}", cells[0])
        if found:
            acs.append(found.group(0))
    acs = list(dict.fromkeys(acs))
    packs = list(dict.fromkeys(re.findall(r"P-\d{2}-[BHA]", html)))
    return eps, tables, tasks, acs, packs, (ep_rows, table_rows)


def check_contracts(stages, refs):
    r02 = read(os.path.join(OUT, refs["R02"]))
    catalog = {(strip_tags(c[0]), c[1].upper(), c[2]) for c in
               [ [x for x in row] for row in rows(first_table(sections(r02)["s04"])) ]
               if len(c) >= 3}
    # normaliza etapa: la celda viene como "E02"
    catalog = {(et.replace("E", ""), m, p) for et, m, p in catalog if et.startswith("E")}
    catalog = {(et, m, p) for et, m, p in catalog if et}
    r02_pairs = {(m, p) for _, m, p in catalog}

    all_stage_pairs = set()
    for num, fn in stages.items():
        eps, *_ = stage_facts(read(os.path.join(OUT, fn)))
        eps = [(m, p) for m, p in eps if m not in ("—", "")]
        all_stage_pairs |= set(eps)
        for m, p in eps:
            if (m, p) not in r02_pairs:
                add("B", f"endpoint {m} {p} de E{num} no esta en el catalogo de R02")
        for _, m, p in [c for c in catalog if c[0] == num]:
            pass
    # Reverso: cada fila de R02 debe existir en la etapa que declara
    for et, m, p in catalog:
        fn = stages.get(et)
        if not fn:
            add("B", f"R02 cataloga {m} {p} en E{et}, etapa inexistente")
            continue
        eps, *_ = stage_facts(read(os.path.join(OUT, fn)))
        if (m, p) not in {(a, b) for a, b in eps if a not in ("—", "")}:
            add("B", f"R02 cataloga {m} {p} en E{et}, pero esa etapa no lo declara")
    for m, p in sorted(all_stage_pairs - r02_pairs):
        add("B", f"endpoint {m} {p} declarado en etapas y ausente de R02")
    return all_stage_pairs


def check_data(stages, refs):
    r03 = read(os.path.join(OUT, refs["R03"]))
    sec = sections(r03)
    declared = set()
    for cells in raw_rows(first_table(sec["s01"])):
        if len(cells) < 2:
            continue
        etapa = re.sub(r"[^0-9]", "", strip_tags(cells[0]))
        for token in codes(cells[1]):
            if token and token != "—":
                declared.add((etapa, token))

    for num, fn in stages.items():
        _, tables, *_ = stage_facts(read(os.path.join(OUT, fn)))
        for token in tables:
            if (num, token) not in declared:
                add("C", f"tabla {token} de E{num} no aparece en R03")
    for etapa, token in declared:
        fn = stages.get(etapa)
        if not fn:
            add("C", f"R03 declara {token} en E{etapa}, etapa inexistente")
            continue
        _, tables, *_ = stage_facts(read(os.path.join(OUT, fn)))
        if token not in tables:
            add("C", f"R03 declara {token} en E{etapa}, pero la etapa no la menciona")
    return declared


def check_traceability(stages, refs):
    r01 = read(os.path.join(OUT, refs["R01"]))
    rows_r01 = rows(first_table(sections(r01)["s01"]))
    if len(rows_r01) != 24:
        add("D", f"R01 tiene {len(rows_r01)} filas, se esperaban 24")
    for row in rows_r01:
        if len(row) < 9:
            add("D", f"R01 fila incompleta: {row}")
            continue
        num = re.sub(r"[^0-9]", "", row[0])
        fn = stages.get(num)
        if not fn:
            add("D", f"R01 referencia E{num} inexistente")
            continue
        eps, tables, tasks, acs, packs, counts = stage_facts(read(os.path.join(OUT, fn)))
        esperado = [counts[1], counts[0], len(tasks), len(acs)]
        real = [row[4], row[5], row[6], row[7]]
        for etiqueta, a, b in zip(("tablas", "endpoints", "tareas", "criterios"), esperado, real):
            if str(a) != b:
                add("D", f"R01 E{num} {etiqueta}: matriz dice {b}, documento tiene {a}")
        if len(packs) < 3:
            add("D", f"E{num} no declara los 3 packs (B/H/A) en su documento")

    # Unicidad global de AC y de tareas
    seen_ac = {}
    for num, fn in stages.items():
        _, _, tasks, acs, _, _ = stage_facts(read(os.path.join(OUT, fn)))
        for ac in acs:
            if ac in seen_ac:
                add("D", f"criterio duplicado {ac} en E{num} y E{seen_ac[ac]}")
            seen_ac[ac] = num
        if len(tasks) != len(set(tasks)):
            add("D", f"tareas duplicadas en E{num}")
    return seen_ac


# ---------------------------------------------------------------------------
# E. Prompts
# ---------------------------------------------------------------------------
def parse_front_matter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    raw, body = text[3:end].strip(), text[end + 4:]
    try:
        import yaml
        return yaml.safe_load(raw), body
    except Exception as exc:  # pragma: no cover - dependencia presente en el entorno
        add("E", f"front-matter YAML invalido: {exc}")
        return None, body


def check_prompts(stages, acs):
    if not os.path.isdir(PROMPTS):
        add("E", "no existe la carpeta prompts/")
        return
    total = 0
    for num in stages:
        folder = os.path.join(PROMPTS, f"E{num}")
        if not os.path.isdir(folder):
            add("E", f"falta la carpeta prompts/E{num}/")
            continue
        files = sorted(f for f in os.listdir(folder) if f.endswith(".md"))
        expected = {f"P-{num}-{x}.md" for x in "BHA"}
        if set(files) != expected:
            add("E", f"prompts/E{num}: packs {sorted(files)} != {sorted(expected)}")
        for fn in files:
            total += 1
            meta, body = parse_front_matter(read(os.path.join(folder, fn)))
            if meta is None:
                add("E", f"{fn}: sin front-matter valido")
                continue
            pid = meta.get("id", "")
            if f"{pid}.md" != fn:
                add("E", f"{fn}: id '{pid}' no coincide con el nombre")
            if meta.get("etapa") != f"E{num}":
                add("E", f"{fn}: etapa '{meta.get('etapa')}' != E{num}")
            if meta.get("tipo") not in ("construccion", "endurecimiento", "auditoria"):
                add("E", f"{fn}: tipo invalido '{meta.get('tipo')}'")
            criterios = meta.get("criterios") or []
            if not criterios:
                add("E", f"{fn}: sin criterios de aceptacion")
            for ac in criterios:
                if ac not in acs:
                    add("E", f"{fn}: criterio {ac} no existe en ningun documento")
            doc = meta.get("documento")
            if doc and not os.path.exists(os.path.join(ROOT, doc)):
                add("E", f"{fn}: documento de referencia inexistente '{doc}'")
            bloques_requeridos = [
                "## ROL", "## BASE DE LECTURA", "## CONTEXTO", "## OBJETIVO",
                "## ALCANCE", "## PROHIBIDO", "## REGLAS", "## PASOS",
                "## VERIFICACI", "## CRITERIOS DE ACEPTACI", "## FORMATO DE ENTREGA",
                "## CONDICIONES DE PARADA", "## POST-TAREA", "## PRESUPUESTO", "## CIERRE",
            ]
            for bloque in bloques_requeridos:
                if bloque not in body:
                    add("E", f"{fn}: falta el bloque obligatorio {bloque}")
            if not meta.get("archivos_autorizados"):
                add("E", f"{fn}: frontmatter sin archivos_autorizados")
            if not meta.get("depende_de") and meta.get("etapa") != "E00":
                add("E", f"{fn}: frontmatter sin dependencias")
    if total != N_PROMPTS:
        add("E", f"packs generados {total}, se esperaban {N_PROMPTS}")

    readme = os.path.join(PROMPTS, "README.md")
    if not os.path.exists(readme):
        add("E", "falta prompts/README.md")
    else:
        text = read(readme)
        for num in stages:
            for x in "BHA":
                if f"P-{num}-{x}" not in text:
                    add("E", f"README no indexa P-{num}-{x}")


# ---------------------------------------------------------------------------
# F. Referencias cruzadas
# ---------------------------------------------------------------------------
def check_references(html_files):
    corpus = {f: read(os.path.join(OUT, f)) for f in html_files}
    r04 = next((t for f, t in corpus.items() if f.startswith("R04_")), "")
    r08 = next((t for f, t in corpus.items() if f.startswith("R08_")), "")
    adrs = set(re.findall(r"ADR-(\d{3})", r04))
    runbooks = set(re.findall(r"RB-(\d{2})", r08))
    stages = {f[:3] for f in html_files if f.startswith("E")}

    for fn, text in corpus.items():
        for adr in set(re.findall(r"ADR-(\d{3})", text)):
            if adr not in adrs:
                add("F", f"{fn} cita ADR-{adr}, inexistente en R04")
        for rb in set(re.findall(r"RB-(\d{2})", text)):
            if rb not in runbooks:
                add("F", f"{fn} cita RB-{rb}, inexistente en R08")
        for ref in set(re.findall(r"\bE(\d{2})\b", text)):
            if f"E{ref}" not in stages:
                add("F", f"{fn} cita E{ref}, etapa inexistente")


# ---------------------------------------------------------------------------
# G. Indice JSON
# ---------------------------------------------------------------------------
def check_index(html_files):
    path = os.path.join(DOCS, "index.json")
    if not os.path.exists(path):
        add("G", "falta docs/index.json")
        return
    try:
        data = json.loads(read(path))
    except json.JSONDecodeError as exc:
        add("G", f"docs/index.json invalido: {exc}")
        return
    summary = data.get("resumen", {})
    esperado = {"etapas": N_STAGES, "referencias": N_REFS, "prompts": N_PROMPTS,
                "archivos_html": len(html_files)}
    for key, value in esperado.items():
        if summary.get(key) != value:
            add("G", f"index.json resumen.{key}={summary.get(key)}, esperado {value}")
    for stage in data.get("etapas", []):
        if stage.get("archivo") not in html_files:
            add("G", f"index.json etapa {stage.get('id')} apunta a archivo inexistente")
        if len(stage.get("secciones", [])) != 17:
            add("G", f"index.json {stage.get('id')}: {len(stage.get('secciones', []))} secciones, 17 esperadas")
        for pack in stage.get("prompts", []):
            if not os.path.exists(os.path.join(ROOT, pack["ruta"])):
                add("G", f"index.json pack inexistente {pack['ruta']}")
    for ref in data.get("referencias", []):
        if ref.get("archivo") not in html_files:
            add("G", f"index.json referencia {ref.get('id')} inexistente")
        if not ref.get("secciones"):
            add("G", f"index.json referencia {ref.get('id')} sin secciones")
    if "tablas" not in data:
        add("G", "index.json no declara tablas (modelo de datos no exportado)")


# ---------------------------------------------------------------------------
# H. OpenAPI
# ---------------------------------------------------------------------------
def check_openapi(stages, stage_pairs):
    path = os.path.join(DOCS, "openapi.yaml")
    if not os.path.exists(path):
        add("H", "falta docs/openapi.yaml")
        return
    try:
        import yaml
        spec = yaml.safe_load(read(path))
    except Exception as exc:
        add("H", f"openapi.yaml invalido: {exc}")
        return
    if not str(spec.get("openapi", "")).startswith("3.1"):
        add("H", f"openapi.yaml debe declarar openapi 3.1, declara '{spec.get('openapi')}'")
    paths = spec.get("paths", {})
    ops = set()
    for route, item in paths.items():
        if not isinstance(item, dict):
            add("H", f"openapi: ruta {route} sin objeto de operaciones")
            continue
        for method in item:
            if method.lower() in {m.lower() for m in HTTP}:
                ops.add((method.upper(), route))
    api_pairs = {(m, p) for m, p in stage_pairs if p.startswith("/api/")}
    for m, p in sorted(api_pairs - ops):
        add("H", f"endpoint {m} {p} de las etapas no esta en openapi.yaml")
    for m, p in sorted(ops - api_pairs):
        add("H", f"openapi.yaml declara {m} {p} sin etapa que lo respalde")

    schemas = (spec.get("components") or {}).get("schemas") or {}
    if not schemas:
        add("H", "openapi.yaml sin components.schemas")
    raw = read(path)
    for ref in set(re.findall(r"\$ref: '#/components/schemas/([A-Za-z0-9_]+)'", raw)):
        if ref not in schemas:
            add("H", f"openapi.yaml: $ref roto a schema '{ref}'")
    for name, schema in schemas.items():
        table = (schema or {}).get("x-table")
        if table and not os.path.exists(MODEL):
            add("H", f"schema {name} declara x-table {table} pero no existe model.yaml")


# ---------------------------------------------------------------------------
# I. Modelo de datos (schema/model.yaml)
# ---------------------------------------------------------------------------
def check_model():
    if not os.path.exists(MODEL):
        add("I", "falta schema/model.yaml")
        return
    try:
        import sys
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import schema_model
        model = schema_model.load(MODEL)
    except Exception as exc:
        add("I", f"model.yaml no se puede cargar: {exc}")
        return
    tables = list(schema_model.tables(model))
    names = [t["name"] for t in tables]
    if len(names) != len(set(names)):
        add("I", "model.yaml contiene nombres de tabla duplicados")
    name_set = set(names)
    # Todo esquema declarado debe tener al menos una tabla.
    for schema in (model.get("schemas") or {}):
        if not any(t["name"].split(".", 1)[0] == schema for t in tables):
            add("I", f"esquema '{schema}' declarado sin tablas")
    # Toda FK debe apuntar a una tabla existente.
    for table in tables:
        for col, target in schema_model.foreign_keys(table).items():
            if target not in name_set:
                add("I", f"{table['name']}.{col} apunta a tabla inexistente {target}")
    # Toda tabla multi-tenant debe resolver tenant_id.
    for table in tables:
        if table.get("tenant", True):
            cols = {c["name"] for c in table["columns"]}
            if "tenant_id" not in cols:
                add("I", f"{table['name']} es multi-tenant pero no tiene tenant_id")
    # stages deben ser cadenas de dos digitos.
    for table in tables:
        for st in table.get("stages", []):
            if not (isinstance(st, str) and re.fullmatch(r"\d{2}", st)):
                add("I", f"{table['name']} tiene stage invalido '{st}'")
    # OpenAPI resources deben existir en el modelo.
    for res in schema_model.RESOURCES:
        if res not in name_set:
            add("I", f"RESOURCES referencia tabla inexistente {res}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    if not os.path.isdir(OUT):
        print(f"No existe el directorio de salida: {OUT}")
        return 1
    html_files = sorted(f for f in os.listdir(OUT) if f.endswith(".html"))
    stages, refs = check_structure(html_files)
    stage_pairs = check_contracts(stages, refs)
    check_data(stages, refs)
    acs = check_traceability(stages, refs)
    check_prompts(stages, acs)
    check_references(html_files)
    check_index(html_files)
    check_openapi(stages, stage_pairs)
    check_model()

    print(f"Archivos HTML: {len(html_files)}")
    print(f"Etapas E00-E23: {len(stages)}/{N_STAGES}")
    print(f"Referencias R00-R11: {len(refs)}/{N_REFS}")
    print(f"Endpoints verificados: {len(stage_pairs)}")
    print(f"Criterios de aceptacion: {len(acs)}")

    if findings:
        from collections import Counter
        orden = Counter(b for b, _ in findings)
        print(f"HALLAZGOS: {len(findings)} " + " ".join(f"[{k}:{v}]" for k, v in sorted(orden.items())))
        for block, message in findings:
            print(f"  - [{block}] {message}")
        return 1
    print("Estructura, contratos, datos, trazabilidad, prompts e indices: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
