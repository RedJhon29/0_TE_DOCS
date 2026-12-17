"""
export_corpus.py - Exporta el corpus a formatos consumibles por agentes.

Genera dos artefactos que NO son HTML:

  prompts/README.md                  Router: protocolo + indice de los 72 packs.
  prompts/E{nn}/P-{nn}-{B|H|A}.md    Un prompt por archivo, con front-matter YAML.
  docs/index.json                    Indice maquina-legible de todo el corpus.

Regla de ingenieria: este modulo no inventa contenido. Toma los prompts que ya
viven en los datos de etapa (render_stage.enrich_prompt + hardening/audit) y los
serializa. Asi el HTML y el Markdown nunca pueden contradecirse: se generan del
mismo objeto en la misma ejecucion.

Uso (desde la raiz del repositorio):
    python tools/export_corpus.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS")
PROMPTS = os.path.join(ROOT, "prompts")
DOCS = os.path.join(ROOT, "docs")
sys.path.insert(0, HERE)

from ds import build_prompt, DOC_VERSION, DOC_DATE, PROJECT  # noqa: E402
import render_stage  # noqa: E402

PACK_TYPES = {
    "B": ("construccion", "Construccion de la etapa"),
    "H": ("endurecimiento", "Endurecimiento, pruebas y observabilidad"),
    "A": ("auditoria", "Auditoria de cierre de etapa"),
}

# Orden canonico de aplicacion de los packs. Se documenta en el README para
# que nadie ejecute la auditoria antes de construir.
PACK_ORDER = ["B", "H", "A"]


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def _plain_list(value):
    """Normaliza un campo de prompt (str, list, tuple) a lista de texto plano."""
    if not value:
        return []
    items = value if isinstance(value, (list, tuple)) else [value]
    out = []
    for item in items:
        text = re.sub(r"<[^>]+>", "", str(item))
        text = text.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            out.append(text)
    return out


def _slug(text):
    text = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return text.strip("-")


def stage_file(stage):
    """Nombre canonico del HTML de la etapa (misma regla que build_docs)."""
    for _, fname in stage.get("nav", []):
        if re.match(rf"E{stage['num']}_", fname):
            return fname
    return None


def _stage_html_name(stage, stage_files):
    return stage_files.get(stage["num"])


def packs_of(stage):
    """Devuelve [(letra, dict_prompt)] con la misma composicion que el HTML."""
    build = render_stage.enrich_prompt(stage["prompts"][0], stage)
    hard = render_stage.enrich_prompt(render_stage.hardening_prompt(stage), stage)
    audit = render_stage.enrich_prompt(render_stage.audit_prompt(stage), stage)
    return [("B", build), ("H", hard), ("A", audit)]


def acceptance_ids(stage):
    return [f"AC-{stage['num']}.{i:02d}"
            for i, _ in enumerate(stage["tests"]["acceptance"], 1)]


def task_ids(stage):
    return [f"T-{stage['num']}.{i:02d}" for i, _ in enumerate(stage["tasks"], 1)]


# ---------------------------------------------------------------------------
# Markdown de un pack
# ---------------------------------------------------------------------------
def front_matter(stage, letter, prompt, html_name):
    kind, label = PACK_TYPES[letter]
    files = _plain_list(prompt.get("files"))
    verify = _plain_list(prompt.get("verify"))
    data = [
        ("id", prompt["id"]),
        ("etapa", f"E{stage['num']}"),
        ("titulo", prompt.get("name", label)),
        ("tipo", kind),
        ("plataforma", stage["platform"]),
        ("repositorio", stage["repo"]),
        ("fase", stage["phase"]),
        ("sprint", stage["sprint"]),
        ("criticidad", stage["criticality"]),
        ("depende_de", list(stage.get("depends", []))),
        ("habilita_a", list(stage.get("related", []))),
        ("archivos_autorizados", files),
        ("criterios", acceptance_ids(stage)),
        ("tareas", task_ids(stage)),
        ("verificacion", verify),
        ("presupuesto", _plain_list(prompt.get("budget"))),
        ("documento", f"ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/{html_name}" if html_name else ""),
        ("generado", DOC_DATE),
        ("version", DOC_VERSION),
    ]
    lines = ["---"]
    for key, value in data:
        if isinstance(value, list):
            if not value:
                lines.append(f"{key}: []")
                continue
            lines.append(f"{key}:")
            for item in value:
                lines.append(f"  - {json.dumps(item, ensure_ascii=False)}")
        else:
            lines.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines)


def pack_markdown(stage, letter, prompt, html_name):
    text = build_prompt(prompt)
    header = (
        f"> Pack **{prompt['id']}** · etapa **E{stage['num']}** · "
        f"{PACK_TYPES[letter][1]}\n"
        f"> Repositorio `{stage['repo']}` · {stage['platform']}\n"
        f"> Uso: una sesion nueva por pack. Pega solo el cuerpo (desde `## ROL`).\n"
    )
    return f"{front_matter(stage, letter, prompt, html_name)}\n\n{header}\n{text}\n"


# ---------------------------------------------------------------------------
# README router
# ---------------------------------------------------------------------------
def readme_markdown(stages, html_names):
    total = len(stages) * len(PACK_ORDER)
    rows = []
    for s in stages:
        packs = ", ".join(
            f"[{p['id']}](E{s['num']}/{p['id']}.md)"
            for _, p in packs_of(s)
        )
        rows.append(f"| `E{s['num']}` | {s['title']} | `{s['repo']}` | {packs} |")
    table = "\n".join(rows)
    return f"""# Prompts ejecutables · {PROJECT}

Paquete de **{total} prompts** ({len(stages)} etapas × 3 packs) listos para pegar en OpenCode.
Generado desde el corpus documental v{DOC_VERSION} ({DOC_DATE}). No editar a mano:
se regenera con `python tools/build_docs.py`.

## Como se usa

1. **Una sesion por pack.** Construccion → endurecimiento → auditoria, en ese orden y en
   conversaciones distintas. Encadenarlos degrada la precision y multiplica el costo.
2. **Contexto por referencia, no por pegado.** Abre el pack, usa el front-matter para saber
   que archivos autoriza y pide esos archivos con `@ruta/archivo`. Nunca pegues el documento
   HTML completo.
3. **Copia desde `## ROL`.** El front-matter es metadata para ti y para el agente; el cuerpo
   del prompt empieza en `## ROL`.
4. **Exige evidencia.** El prompt ya termina en `## CIERRE` con el formato de resumen y la
   prohibicion de declarar terminado sin verificacion.
5. **Si el agente se desvia, se detiene.** Cierra la sesion y relanza con el alcance mas
   estrecho, no con diez mensajes correctivos.

## Orden de los packs

| Letra | Tipo | Cuando se usa | Que produce |
|---|---|---|---|
| `B` | Construccion | Al iniciar la etapa | Codigo de la etapa con su plan de tareas |
| `H` | Endurecimiento | Inmediatamente despues, en sesion nueva | Pruebas, metricas y evidencia |
| `A` | Auditoria | Antes de cerrar la etapa o un release | Veredicto APTO / NO APTO con hallazgos |

## Indice de packs

| Etapa | Titulo | Repositorio | Packs |
|---|---|---|---|
{table}

## Que hay en el front-matter

| Campo | Para que sirve |
|---|---|
| `etapa`, `repositorio`, `plataforma` | Ubicar el trabajo sin abrir el HTML |
| `depende_de`, `habilita_a` | Saber que debe existir antes y que se desbloquea |
| `archivos_autorizados` | Limite duro de escritura del agente |
| `criterios` | IDs `AC-xx.yy` que el prompt exige demostrar |
| `tareas` | IDs `T-xx.yy` del plan de ejecucion |
| `verificacion` | Comandos y resultados esperados |
| `presupuesto` | Techo de archivos y lineas netas |

## Verificacion

```bash
python tools/build_docs.py     # regenera HTML, prompts y docs/index.json
python tools/verify_links.py   # estructura + consistencia cruzada
```
"""


# ---------------------------------------------------------------------------
# Indice JSON
# ---------------------------------------------------------------------------
def _sections_of(html_path):
    """Extrae [(ancla, numero, titulo)] de un HTML ya generado."""
    if not os.path.exists(html_path):
        return []
    text = open(html_path, encoding="utf-8").read()
    found = re.findall(
        r'<section class="[^"]*" id="(s\d{2})"><h2><span class="n">(\d{2})</span>([^<]+)</h2>',
        text)
    return [(a, n, t.strip()) for a, n, t in found]


def _count_files(directory, suffix):
    if not os.path.isdir(directory):
        return 0
    return sum(1 for f in os.listdir(directory) if f.endswith(suffix))


def build_index(stages, html_names, ref_files):
    stage_entries = []
    prompt_entries = []
    endpoint_entries = []
    for s in stages:
        html = html_names.get(s["num"])
        packs = []
        for letter, p in packs_of(s):
            rel = f"prompts/E{s['num']}/{p['id']}.md"
            packs.append({"id": p["id"], "tipo": PACK_TYPES[letter][0], "ruta": rel})
            prompt_entries.append({
                "id": p["id"], "etapa": f"E{s['num']}", "tipo": PACK_TYPES[letter][0],
                "ruta": rel, "palabras": len(build_prompt(p).split()),
            })
        endpoints = [{"etapa": f"E{s['num']}", "metodo": r[0], "ruta": r[1],
                      "proposito": re.sub(r"<[^>]+>", "", str(r[2])),
                      "autorizacion": re.sub(r"<[^>]+>", "", str(r[3]))}
                     for r in s.get("endpoints", []) if r[0] != "—"]
        endpoint_entries.extend(endpoints)
        stage_entries.append({
            "id": f"E{s['num']}",
            "titulo": s["title"],
            "archivo": html,
            "plataforma": s["platform"],
            "repositorio": s["repo"],
            "fase": s["phase"],
            "sprint": s["sprint"],
            "criticidad": s["criticality"],
            "depende_de": list(s.get("depends", [])),
            "habilita_a": list(s.get("related", [])),
            "conteos": {
                "tablas": len([t for t in s.get("tables", []) if t[0] != "—"]),
                "endpoints": len(endpoints),
                "tareas": len(s["tasks"]),
                "criterios": len(s["tests"]["acceptance"]),
                "prompts": len(packs),
            },
            "criterios": acceptance_ids(s),
            "tareas": [t[0] for t in s["tasks"]],
            "prompts": packs,
            "secciones": _sections_of(os.path.join(OUT, html)) if html else [],
        })

    refs = []
    for num, fname in sorted(ref_files.items()):
        refs.append({
            "id": f"R{num}",
            "archivo": fname,
            "secciones": _sections_of(os.path.join(OUT, fname)),
        })

    return {
        "proyecto": PROJECT,
        "version": DOC_VERSION,
        "fecha": DOC_DATE,
        "generado_por": "tools/export_corpus.py",
        "rutas": {
            "html": "ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS",
            "prompts": "prompts",
            "openapi": "docs/openapi.yaml",
        },
        "resumen": {
            "etapas": len(stage_entries),
            "referencias": len(refs),
            "prompts": len(prompt_entries),
            "endpoints": len({(e["metodo"], e["ruta"]) for e in endpoint_entries}),
            "endpoints_declarados": len(endpoint_entries),
            "archivos_html": _count_files(OUT, ".html"),
        },
        "etapas": stage_entries,
        "referencias": refs,
        "prompts": prompt_entries,
        "endpoints": endpoint_entries,
    }


# ---------------------------------------------------------------------------
# Entrada
# ---------------------------------------------------------------------------
def export_all(stages, html_names, ref_files, tables=None):
    """Escribe prompts/*.md, prompts/README.md y docs/index.json.

    Devuelve (n_prompts, rutas_escritas) para que el build pueda reportar.
    """
    os.makedirs(PROMPTS, exist_ok=True)
    os.makedirs(DOCS, exist_ok=True)
    written = []
    count = 0

    for s in stages:
        html = html_names.get(s["num"])
        folder = os.path.join(PROMPTS, f"E{s['num']}")
        os.makedirs(folder, exist_ok=True)
        # Limpieza: un pack retirado no debe quedar como archivo huerfano.
        for f in os.listdir(folder):
            if f.endswith(".md"):
                os.remove(os.path.join(folder, f))
        for letter, p in packs_of(s):
            path = os.path.join(folder, f"{p['id']}.md")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(pack_markdown(s, letter, p, html))
            written.append(os.path.relpath(path, ROOT).replace(os.sep, "/"))
            count += 1

    readme = os.path.join(PROMPTS, "README.md")
    with open(readme, "w", encoding="utf-8", newline="\n") as f:
        f.write(readme_markdown(stages, html_names))
    written.append("prompts/README.md")

    index = build_index(stages, html_names, ref_files)
    if tables is not None:
        index["tablas"] = tables
        index["resumen"]["tablas"] = len(tables)
    path = os.path.join(DOCS, "index.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    written.append("docs/index.json")

    written_adrs = export_adrs()
    written.extend(written_adrs)

    return count, written


def adr_markdown(adr):
    """Markdown de un ADR desde la misma fuente que R04 (nunca diverge)."""
    adr_id, title, status, context, alternatives, consequences = adr[:6]
    fecha = adr[6] if len(adr) > 6 else "2026-12-05"
    return (f"# {adr_id} · {title}\n\n"
            f"**Estado**: {status} · **Fecha**: {fecha}\n\n"
            f"## Contexto\n\n{context}\n\n"
            f"## Alternativas consideradas\n\n{alternatives}\n\n"
            f"## Decisión\n\n{title}\n\n"
            f"## Consecuencias\n\n{consequences}\n\n"
            f"---\n\n"
            f"*Fuente única: <code>tools/reference_a.py</code> (R04). Generado por "
            f"<code>tools/build_docs.py</code>; no editar a mano.*\n")


def export_adrs():
    """Escribe adr/*.md desde la misma lista que genera R04."""
    from reference_a import ADRS
    adr_dir = os.path.join(ROOT, "adr")
    os.makedirs(adr_dir, exist_ok=True)
    valid = {f"{a[0]}.md" for a in ADRS}
    for f in os.listdir(adr_dir):
        if f.endswith(".md") and f not in valid:
            os.remove(os.path.join(adr_dir, f))
    written = []
    for adr in ADRS:
        rel = f"adr/{adr[0]}.md"
        with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n") as f:
            f.write(adr_markdown(adr))
        written.append(rel)
    return written


if __name__ == "__main__":
    import build_docs  # noqa: F401  (solo para reutilizar el ensamblado)
    print("Este modulo se ejecuta desde tools/build_docs.py.")
