"""
build_docs.py - Genera el corpus documental completo de Thimpson Express.

Uso (desde la raíz del repositorio):
    python tools/build_docs.py

Salida: ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/*.html
"""
import os, sys, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
OUT = os.path.join(ROOT, "ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS")
sys.path.insert(0, TOOLS)

import stages_a, stages_b, stages_c, stages_d, stages_e, stages_f, stages_g
STAGES = (stages_a.S + stages_b.S + stages_c.S + stages_d.S + stages_e.S +
          stages_f.S + stages_g.S)

import render_stage
import export_corpus
import schema_model

# Fuente unica del modelo de datos: inyecta ER/OpenAPI derivados en E01.
for _s in STAGES:
    if _s.get("num") == "01":
        schema_model.apply_to_stage(_s)
from reference_a import (build_R00, build_R02, build_R03, build_R04, build_R05)
from reference_r06 import build_R06
from reference_r11 import build_R11
from reference_b import (build_R07, build_R08, build_R09, build_R10)
from ds import (page, section, table, ul, ol, cards, callout, kpis, e,
                DOC_VERSION, DOC_DATE)

# ---------- nombres de archivo canónicos ----------
STAGE_FILE = {"00": "E00_Gobierno_Arquitectura_Ecosistema.html",
              "08": "E08_App_Web_Publica_Base.html",
              "12": "E12_App_Cliente_React_Native.html"}
for s in STAGES:
    for label, fname in s.get("nav", []):
        m = re.match(r"E(\d{2})_", fname)
        if m and m.group(1) not in STAGE_FILE:
            STAGE_FILE[m.group(1)] = fname
for s in STAGES:
    if s["num"] not in STAGE_FILE:
        STAGE_FILE[s["num"]] = f"E{s['num']}_{s['title'].replace(' ', '_')}.html"

REF_FILE = {
    "00": "R00_Mapa_Mental_Ecosistema.html",
    "01": "R01_Matriz_Trazabilidad.html",
    "02": "R02_Contratos_API.html",
    "03": "R03_Diccionario_Datos.html",
    "04": "R04_ADR_Decisiones.html",
    "05": "R05_Glosario_Convenciones.html",
    "06": "R06_Playbook_Prompts.html",
    "07": "R07_Memoria_Contexto.html",
    "08": "R08_Runbooks_SRE.html",
    "09": "R09_Plan_Maestro_Roadmap.html",
    "10": "R10_Reporte_Intervencion.html",
    "11": "R11_Blueprint_Ingenieria_Extensibilidad.html",
}

# ---------- R01 builder ----------
def build_R01(stages):
    # Conteo contractual: excluye las filas placeholder "—" de las etapas
    # transversales (E00 no tiene tablas ni endpoints, y la matriz debe decirlo).
    def _real(rows_):
        return sum(1 for r in rows_ if str(r[0]).strip() not in ("—", ""))

    rows = []
    for s in stages:
        rows.append((
            f"<code>E{s['num']}</code>",
            e(s["title"]),
            e(s["repo"]),
            e(s["platform"]),
            str(_real(s.get("tables", []))),
            str(_real(s.get("endpoints", []))),
            str(len(s.get("tasks", []))),
            str(len(s.get("tests", {}).get("acceptance", []))),
            str(len(s.get("prompts", [])) + 2),
        ))
    body = section("00", "Cómo usar la matriz", """
<p>La matriz de trazabilidad vincula cada etapa con su repositorio, plataforma, tablas, endpoints,
tareas, criterios de aceptación y prompts. Es el artefacto que permite responder en segundos:
\"¿qué etapa tocó esta tabla?\" o \"¿qué pruebas cubren este endpoint?\".</p>
""")
    body += section("01", "Matriz por etapa", table(
        ["Etapa", "Título", "Repositorio", "Plataforma", "Tablas", "Endpoints", "Tareas", "AC", "Prompts"],
        rows))
    body += section("02", "Cobertura por repositorio", table(
        ["Repositorio", "Etapas", "Tablas totales", "Endpoints totales"],
        _repo_coverage(stages)))
    body += section("03", "Regla de actualización", """
<p>La matriz se actualiza en el mismo commit que el código de la etapa. Si una etapa cambia su
alcance, se actualiza aquí antes de mergear. Un PR que modifica una tabla o endpoint sin actualizar
esta matriz se rechaza en revisión.</p>
""")
    toc = [("s00", "Cómo usar"), ("s01", "Matriz por etapa"), ("s02", "Cobertura por repositorio"),
           ("s03", "Regla de actualización")]
    return page("R01 · Matriz de trazabilidad", "Matriz que vincula etapas, repositorios, tablas, "
                "endpoints, tareas, criterios de aceptación y prompts del ecosistema.", body, toc,
                [("", "Referencia"), ("info", "Trazabilidad")],
                crumb='<a href="index.html">Índice</a> / Referencias / R01')

def _repo_coverage(stages):
    from collections import defaultdict
    r = defaultdict(lambda: [set(), 0, 0])
    for s in stages:
        rr = r[s["repo"]]
        rr[0].add(s["num"])
        rr[1] += sum(1 for x in s.get("tables", []) if str(x[0]).strip() not in ("—", ""))
        rr[2] += sum(1 for x in s.get("endpoints", []) if str(x[0]).strip() not in ("—", ""))
    return [[repo, ", ".join(sorted(v[0])), str(v[1]), str(v[2])] for repo, v in sorted(r.items())]


# ---------- build ----------
def main():
    os.makedirs(OUT, exist_ok=True)
    generated = []

    # etapas
    for s in STAGES:
        html = render_stage.render(s)
        fname = STAGE_FILE[s["num"]]
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            f.write(html)
        generated.append(fname)

    # referencias
    ref_builders = {
        "00": lambda: build_R00(STAGES),
        "01": lambda: build_R01(STAGES),
        "02": lambda: build_R02(STAGES),
        "03": lambda: build_R03(STAGES),
        "04": lambda: build_R04(),
        "05": lambda: build_R05(),
        "06": lambda: build_R06(STAGES),
        "07": lambda: build_R07(),
        "08": lambda: build_R08(),
        "09": lambda: build_R09(),
        "10": lambda: build_R10(STAGES, generated + list(REF_FILE.values())),
        "11": lambda: build_R11(),
    }
    for num, builder in ref_builders.items():
        html = builder()
        fname = REF_FILE[num]
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            f.write(html)
        generated.append(fname)

    # OpenAPI 3.1 generado desde endpoints + esquemas del modelo.
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    openapi_doc = schema_model.build_openapi(STAGES, DOC_VERSION, DOC_DATE)
    import yaml
    with open(os.path.join(ROOT, "docs", "openapi.yaml"), "w", encoding="utf-8") as f:
        yaml.safe_dump(openapi_doc, f, sort_keys=False, allow_unicode=True, width=120)

    # index
    index_html = build_index(STAGES, generated)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    generated.append("index.html")

    # Tablas del modelo para el indice JSON de agentes.
    tables_index = [
        {"nombre": t["name"], "proposito": t.get("purpose"),
         "etapas": t.get("stages", []), "columnas": len(t["columns"]),
         "retencion": t.get("retention"), "tenant": t.get("tenant", True),
         "notas": t.get("notes")}
        for t in schema_model.tables()
    ]

    # Artefactos para agentes: 72 prompts en Markdown + indice JSON del corpus.
    n_prompts, agent_files = export_corpus.export_all(STAGES, STAGE_FILE, REF_FILE, tables=tables_index)

    print(f"Generados {len(generated)} archivos en {OUT}")
    print(f"Exportados {n_prompts} prompts + {len(agent_files)} artefactos para agentes")
    # verificar enlaces
    verify_links(OUT, generated)
    return generated


def build_index(stages, generated):
    # plataformas
    plat = {}
    for s in stages:
        plat.setdefault(s["platform"], []).append(s)
    plat_order = ["Plataforma 1 · Base de Datos", "Plataforma 2 · API REST",
                  "Plataforma 3 · Panel Administrativo", "Plataforma 4 · App Web Pública",
                  "Plataforma 5 · App Cliente (React Native)", "Plataforma 6 · App Conductor (React Native)",
                  "Plataforma 7 · App Negocios (React Native)", "Plataforma 8 · Panel de Negocios"]
    # map platform field values
    def pkey(p):
        return p
    body = ""
    body += section("00", "Cómo usar este corpus", """
<p>Este corpus es la fuente de verdad del ecosistema Servicio Express Thimpson. Cada etapa se
documenta con una anatomía contractual de 17 secciones: frontera, datos, contratos, reglas
verificables, plan, prompts, pruebas, seguridad, observabilidad, riesgos y definición de terminado.</p>
<p><strong>Empieza por</strong> <code>R11_Blueprint_Ingenieria_Extensibilidad.html</code> (estructura, capas,
reglas de dependencia y extensibilidad) y <code>R06_Playbook_Prompts.html</code> (cómo pedirle trabajo a
OpenCode). Los diagramas son texto Mermaid: se leen, se versionan y se editan sin herramientas gráficas.</p>
<p><strong>Regla de oro:</strong> si una etapa no aparece en la matriz de trazabilidad
(<code>R01</code>), no existe para el resto del equipo.</p>
""")
    # stages list
    links = "".join(
        f'<a href="{STAGE_FILE[s["num"]]}"><span class="num">{s["num"]}</span>{e(s["title"])} '
        f'<span class="small">· {e(s["repo"])}</span></a>'
        for s in stages
    )
    body += section("01", "Etapas del proyecto (E00 a E23)", f'<div class="linklist">{links}</div>')
    # references
    ref_links = "".join(
        f'<a href="{REF_FILE[n]}"><span class="num">R{n}</span>{title}</a>'
        for n, title in [("00","Mapa mental del ecosistema"),("01","Matriz de trazabilidad"),
                         ("02","Contratos de API"),("03","Diccionario de datos"),
                         ("04","ADRs"),("05","Glosario y convenciones"),
                         ("06","Playbook de prompts"),("07","Memoria y contexto"),
                         ("08","Runbooks"),("09","Plan maestro y roadmap"),
                         ("10","Reporte de intervención"),
                         ("11","Blueprint de ingeniería y extensibilidad")]
    )
    body += section("02", "Documentos de referencia (R00 a R11)", f'<div class="linklist">{ref_links}</div>')
    body += section("03", "Archivos de memoria", ul([
        "<code>README.md</code> — puerta de entrada del repositorio.",
        "<code>AGENTS.md</code> — reglas permanentes para agentes de código.",
        "<code>memory/PROJECT_MEMORY.md</code> — estado actual del proyecto.",
        "<code>memory/CONTEXT_MAP.md</code> — mapa de repos, módulos y owners.",
        "<code>memory/DECISIONS_LOG.md</code> — decisiones con fecha y justificación.",
        "<code>memory/OPEN_QUESTIONS.md</code> — preguntas abiertas al CEO.",
        "<code>memory/SESSION_PROTOCOL.md</code> — cómo iniciar y cerrar una sesión.",
        "<code>memory/LESSONS_LEARNED.md</code> — lecciones para no repetir.",
    ]))
    body += section("04", "Herramientas", ul([
        "<code>tools/build_docs.py</code> — regenera todo el corpus.",
        "<code>tools/verify_links.py</code> — verifica enlaces y numeración.",
        "<code>_archivo/v1_documentacion_html.zip</code> — archivo de la versión 1.",
    ]))
    # Add CSS for linklist
    extra_css = """
.linklist{display:grid;gap:8px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.linklist a{display:block;background:#0b1a2d;border:1px solid var(--line-soft);border-radius:10px;
  padding:10px 14px;color:#cfe0ff;border-bottom:0;font-size:.9rem}
.linklist a:hover{background:#102540;color:#fff}
.linklist .num{font-family:var(--mono);font-size:.78rem;color:var(--accent-2);margin-right:8px;
  background:#0a1b31;border:1px solid var(--line);border-radius:6px;padding:1px 6px}
"""
    # inject via style tag in body? page doesn't support. Append style in body.
    body = f'<style>{extra_css}</style>' + body
    toc = [("s00","Cómo usar"),("s01","Etapas"),("s02","Referencias"),("s03","Memoria"),("s04","Herramientas")]
    return page("Índice del corpus documental", "Puerta de entrada al corpus documental del ecosistema "
                "Servicio Express Thimpson: etapas, referencias, memoria y herramientas.", body, toc,
                [("", "Índice"), ("info", "24 etapas"), ("ok", f"v{DOC_VERSION}")],
                crumb="Inicio")


def verify_links(out_dir, generated):
    import pathlib
    files = set(os.listdir(out_dir))
    # check all href targets exist
    missing = []
    for fn in generated:
        p = os.path.join(out_dir, fn)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8").read()
        for m in re.finditer(r'href="([^"#]+)"', text):
            target = m.group(1)
            if target.startswith("http") or target.startswith("mailto"):
                continue
            if target not in files:
                missing.append((fn, target))
    if missing:
        print("ENLACES ROTOS:")
        for fn, t in missing:
            print(f"  {fn} -> {t}")
    else:
        print("Verificación de enlaces: OK")


if __name__ == "__main__":
    main()
