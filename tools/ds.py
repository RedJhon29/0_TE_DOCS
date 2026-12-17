"""
ds.py - Sistema de diseno y motor de render del corpus documental Thimpson Express.

Este modulo concentra UNA sola fuente de verdad para la presentacion:
  * Variables de diseno (paleta, tipografia, espaciado, radios).
  * Shell HTML con navegacion, indice lateral, boton de copiado y modo impresion.
  * Primitivas de contenido: secciones, listas, tablas, tarjetas de prompt.

La piel sigue la plantilla financiera de referencia
(`Plantillas_Referencia/loan-master`): lienzo blanco, titulos azul marino
(#030f27), acento azul (#fdbe33) y llamada a la accion naranja (#fdbe33),
tipografia Poppins, tarjetas suaves y kicker sobre cada titulo.

Regla de ingenieria: ningun documento de etapa escribe CSS propio. Si un documento
necesita un componente nuevo, se agrega aqui y se reutiliza en los 37 archivos.
Eso elimina la deriva visual y reduce el costo de mantenimiento.
"""

from html import escape
import re

DOC_VERSION = "2.5.0"
DOC_DATE = "2026-12-17"
PROJECT = "Servicio Express Thimpson"

# ---------------------------------------------------------------------------
# 1. Sistema de diseno
# ---------------------------------------------------------------------------
CSS = """
:root{
  --navy:#030f27; --navy-2:#121518; --blue:#fdbe33; --blue-dark:#e6a800;
  --orange:#fdbe33; --orange-2:#ffe08a; --orange-dark:#e6a800;
  --bg:#ffffff; --surface:#f3f6ff; --panel:#ffffff; --panel-2:#f3f6ff;
  --line:#dddddd; --line-soft:#eeeeee;
  --text:#666666; --muted:#777777; --dim:#999999;
  --ok:#15803d; --ok-bg:#f1fbf5; --warn:#b45309; --warn-bg:#fff9ec;
  --bad:#c02626; --bad-bg:#fef4f4; --info:#fdbe33; --info-bg:#f2f7ff;
  --radius:0px; --radius-sm:0px;
  --font:'Poppins','Rubik','Segoe UI',system-ui,-apple-system,sans-serif;
  --mono:'Cascadia Code','JetBrains Mono','Fira Code',Consolas,'Courier New',monospace;
  --shadow:0 14px 34px rgba(0,10,45,.07);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:96px}
body{margin:0;background:var(--bg);color:var(--text);font-family:var(--font);
  font-size:15.5px;line-height:1.75;-webkit-font-smoothing:antialiased}
a{color:var(--blue);text-decoration:none;transition:color .25s ease}
a:hover{color:var(--orange)}
.skip{position:absolute;left:-9999px;top:0;background:var(--orange);color:#fff;padding:10px 16px;z-index:99}
.skip:focus{left:12px;top:12px}
/* ---------- cabecera ---------- */
.topbar{position:sticky;top:0;z-index:40;background:#fdbe33;border-bottom:none}
.topbar-in{max-width:1300px;margin:0 auto;padding:0 24px;display:flex;gap:22px;align-items:center;flex-wrap:wrap;min-height:78px}
.brand{display:flex;align-items:center;gap:11px;font-weight:700;font-size:17px;letter-spacing:.3px;
  color:#030f27;text-transform:uppercase}
.brand .dot{width:34px;height:34px;border-radius:6px;background:var(--navy);color:#fff;
  display:inline-flex;align-items:center;justify-content:center;font-size:14px;letter-spacing:.5px}
.crumbs{color:var(--dim);font-size:.8rem}
.crumbs a{color:var(--muted)}
.topbar .spacer{flex:1}
.topmenu{display:flex;gap:20px;align-items:center;font-size:.87rem;font-weight:500}
.topmenu a{color:var(--navy);padding:6px 0;border-bottom:2px solid transparent}
.topmenu a:hover{border-bottom-color:var(--orange);color:var(--navy)}
.topbar .v{font-size:.72rem;color:#030f27;font-family:var(--mono);letter-spacing:.02em}
/* ---------- portada ---------- */
header.hero{border-bottom:1px solid var(--line);padding:64px 24px 58px;
  background:
    radial-gradient(900px 320px at 88% -30%,rgba(53,137,241,.12),transparent 70%),
    radial-gradient(700px 280px at 4% 120%,rgba(255,135,45,.10),transparent 70%),
    var(--surface)}
.hero-in{max-width:1300px;margin:0 auto}
.kicker{display:inline-block;font-size:.82rem;letter-spacing:.06em;color:var(--blue);
  font-weight:600;margin-bottom:16px}
h1{margin:0 0 16px;font-size:clamp(1.85rem,3.4vw,2.9rem);line-height:1.24;
  letter-spacing:-.4px;color:var(--navy);font-weight:700}
.lead{color:var(--muted);max-width:88ch;font-size:1.02rem;margin:0 0 24px}
.badges{display:flex;flex-wrap:wrap;gap:9px;margin-top:4px}
.badge{background:#fff;border:1px solid var(--line);color:var(--navy);border-radius:4px;
  padding:5px 13px;font-size:.78rem;font-weight:500;white-space:nowrap}
.badge.ok{background:var(--ok-bg);border-color:#cdebd8;color:var(--ok)}
.badge.warn{background:var(--warn-bg);border-color:#f3e2bf;color:var(--warn)}
.badge.bad{background:var(--bad-bg);border-color:#f3d3d3;color:var(--bad)}
.badge.info{background:var(--info-bg);border-color:#d6e6fd;color:var(--blue-dark)}
/* ---------- estructura ---------- */
.layout{max-width:1300px;margin:0 auto;padding:48px 24px 96px;display:grid;
  grid-template-columns:minmax(0,1fr) 292px;gap:40px;align-items:start}
.layout.solo{grid-template-columns:minmax(0,1fr)}
main{min-width:0}
nav.toc{position:sticky;top:96px;background:#fff;border:1px solid var(--line);
  border-radius:var(--radius);padding:24px 20px;font-size:.86rem;max-height:calc(100vh - 120px);overflow:auto;
  box-shadow:var(--shadow)}
nav.toc h2{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--dim);
  margin:0 0 14px;border:0;padding:0;font-weight:700}
nav.toc ol{margin:0;padding-left:18px;color:var(--muted)}
nav.toc li{margin:7px 0}
nav.toc a{color:var(--navy);display:inline-block;padding:1px 0}
nav.toc a:hover{color:var(--blue)}
/* ---------- secciones ---------- */
section.block{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:34px 36px;margin:0 0 26px;box-shadow:var(--shadow);scroll-margin-top:100px}
section.block.hi{border-color:#cfe0fb;background:linear-gradient(180deg,#fbfdff,#f3f6ff)}
section.block.warn{border-left:4px solid var(--warn)}
section.block.danger{border-left:4px solid var(--bad)}
section.block.ok{border-left:4px solid var(--ok)}
section.block h2{margin:0 0 18px;font-size:1.45rem;color:var(--navy);letter-spacing:-.2px;
  display:flex;gap:12px;align-items:baseline;font-weight:700}
section.block h2 .n{font-family:var(--mono);font-size:.78rem;color:var(--blue);
  background:var(--info-bg);border:1px solid #d6e6fd;border-radius:4px;padding:2px 8px;flex:none}
h3{margin:26px 0 8px;font-size:1.12rem;color:var(--navy);font-weight:600}
h4{margin:18px 0 6px;font-size:.82rem;color:var(--blue-dark);text-transform:uppercase;
  letter-spacing:.1em;font-weight:600}
p{margin:11px 0;color:var(--text)}
small,.small{font-size:.84rem;color:var(--muted)}
ul,ol{padding-left:22px;margin:10px 0}
li{margin:7px 0;color:var(--text)}
li>strong{color:var(--navy)}
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:var(--radius);margin:18px 0}
table{width:100%;border-collapse:collapse;font-size:.9rem;min-width:560px}
th,td{padding:12px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line-soft)}
th{background:#f3f6ff;color:var(--navy);font-size:.74rem;text-transform:uppercase;
  letter-spacing:.08em;position:sticky;top:0;font-weight:600}
tbody tr:nth-child(even){background:#f8f9fa}
tbody tr:hover{background:var(--info-bg)}
td code,li code,p code{white-space:nowrap}
code{font-family:var(--mono);font-size:.86em;background:var(--surface);border:1px solid var(--line);
  border-radius:4px;padding:1px 6px;color:#16406e}
pre{font-family:var(--mono);font-size:.83rem;line-height:1.65;background:#0b1416;
  border:1px solid #12232b;border-radius:var(--radius);padding:18px 20px;overflow:auto;
  white-space:pre-wrap;word-break:break-word;color:#d7e6f5;margin:14px 0}
/* ---------- tarjetas ---------- */
.grid{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));margin:18px 0}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:22px 24px;
  transition:transform .25s ease,box-shadow .25s ease}
.card:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgba(0,10,45,.09)}
.card h4{margin-top:0}
.callout{border-radius:var(--radius);padding:16px 20px;margin:18px 0;border-left:4px solid var(--blue);
  background:var(--info-bg);color:#33506f;font-size:.94rem}
.callout b{color:var(--navy)}
.callout.rule{border-left-color:var(--blue);background:#f3f6ff;color:#33506f}
.callout.ok{border-left-color:var(--ok);background:var(--ok-bg);color:#1c6b41}
.callout.warn{border-left-color:var(--warn);background:var(--warn-bg);color:#8a5a12}
.callout.bad{border-left-color:var(--bad);background:var(--bad-bg);color:#8f2b2b}
.kpi{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));margin:18px 0}
.kpi .box{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px}
.kpi .v{font-family:var(--font);font-size:1.7rem;color:var(--navy);font-weight:700;line-height:1.2}
.kpi .l{font-size:.74rem;color:var(--muted);text-transform:uppercase;letter-spacing:.09em;margin-top:4px}
/* ---------- prompts ---------- */
.prompt{background:#fff;border:1px solid var(--line);border-radius:var(--radius);margin:20px 0;overflow:hidden;
  box-shadow:var(--shadow)}
.prompt .ph{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:12px 16px;
  background:#f3f6ff;border-bottom:1px solid var(--line)}
.prompt .ph .id{font-family:var(--mono);font-size:.74rem;background:var(--navy);color:#fff;
  border-radius:4px;padding:2px 8px}
.prompt .ph .name{font-weight:600;color:var(--navy);font-size:.95rem}
.prompt .ph .when{color:var(--muted);font-size:.78rem}
.prompt .ph .spacer{flex:1}
.prompt .ph button{cursor:pointer;background:#fff;color:var(--navy);border:1px solid var(--line);
  border-radius:4px;padding:5px 12px;font-size:.75rem;font-family:var(--font);font-weight:500;
  transition:background .2s ease,color .2s ease,border-color .2s ease}
.prompt .ph button:hover{background:var(--orange);border-color:var(--orange);color:#fff}
.prompt pre{margin:0;border:0;border-radius:0;background:#0b1416;color:#d9e8f6}
/* ---------- varios ---------- */
.pill{display:inline-block;font-size:.72rem;font-weight:600;letter-spacing:.03em;border-radius:4px;
  padding:2px 9px;border:1px solid var(--line);color:var(--navy);background:var(--surface)}
.pill.p0{background:#eef1f6;color:#33415a}.pill.p1{background:#eaf2fe;color:#1b4f96}
.pill.p2{background:#eafaf0;color:#17693c}.pill.p3{background:#fff4e6;color:#96500c}
.pill.p4{background:#f1ecfd;color:#4c2a9b}.pill.p5{background:#fdeef2;color:#9c2444}
.pill.p6{background:#e9f8fd;color:#12657d}.pill.p7{background:#fdf7e3;color:#8a6100}
.pill.p8{background:#eff1f5;color:#3c4655}.pill.tr{background:#eaf7fd;color:#12657d}
.tag-ok{color:var(--ok)}.tag-warn{color:var(--warn)}.tag-bad{color:var(--bad)}
hr{border:0;border-top:1px solid var(--line-soft);margin:30px 0}
footer.doc{border-top:1px solid var(--line);margin-top:46px;padding-top:22px;color:var(--dim);font-size:.82rem}
.toTop{position:fixed;right:22px;bottom:22px;background:var(--navy);border:1px solid var(--navy);
  color:#fff;border-radius:6px;padding:11px 16px;font-size:.8rem;box-shadow:var(--shadow);z-index:50;
  transition:background .25s ease}
.toTop:hover{background:var(--orange);border-color:var(--orange);color:#fff}
/* ---------- diagramas legibles por maquina (Mermaid) ---------- */
.diagram{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:22px 24px;
  margin:18px 0;overflow:auto;text-align:center}
.diagram svg{max-width:100%;height:auto}
.diagram pre.mermaid{margin:0;background:transparent;border:0;padding:0;text-align:left;
  white-space:pre;color:var(--navy);font-family:var(--mono);font-size:.82rem;line-height:1.7}
.diagram figcaption{font-size:.78rem;color:var(--dim);margin-top:12px;text-align:left}
.diagram-source{margin:12px 0 0}
.diagram-source summary{cursor:pointer;font-size:.76rem;color:var(--muted);letter-spacing:.04em}
.diagram-source pre{margin:8px 0 0;font-size:.78rem}
/* ---------- arbol (mapas mentales) ---------- */
.tree{font-family:var(--mono);font-size:.84rem;line-height:1.85;background:var(--surface);
  border:1px solid var(--line);border-radius:var(--radius);padding:20px;overflow:auto;white-space:pre;
  color:#030f27}
.tree b{color:var(--navy)}
.tree i{color:var(--blue);font-style:normal}
/* ---------- enlaces del indice ---------- */
.linklist{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.linklist a{display:block;background:#fff;border:1px solid var(--line);border-radius:var(--radius);
  padding:14px 18px;color:var(--navy);font-size:.92rem;transition:border-color .25s ease,box-shadow .25s ease}
.linklist a:hover{border-color:var(--blue);box-shadow:var(--shadow);color:var(--navy)}
.linklist .num{font-family:var(--mono);font-size:.76rem;color:var(--blue);margin-right:9px;
  background:var(--info-bg);border:1px solid #d6e6fd;border-radius:4px;padding:1px 6px}
/* ---------- pie ---------- */
footer.doc{color:var(--muted)}
/* ---------- impresion ---------- */
@media print{
  body{background:#fff;color:#111}
  .topbar,nav.toc,.toTop,.prompt .ph button{display:none}
  section.block{break-inside:avoid;border:1px solid #ccc;background:#fff;box-shadow:none}
  header.hero{background:#fff;border-bottom:2px solid #111}
  h1,h2,h3,h4,p,li,td,th{color:#111}
  a{color:#0645ad}
  code,pre{background:#f4f4f4;color:#111;border-color:#ccc}
  .prompt,.prompt pre{background:#f7fff9;color:#111}
}
@media (max-width:1080px){
  .layout{grid-template-columns:minmax(0,1fr)}
  nav.toc{position:static;max-height:none;order:-1}
  .topmenu{display:none}
}
/* Accesibilidad y movimiento */
:focus-visible{outline:2px solid #fdbe33;outline-offset:2px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

JS = """
document.addEventListener('click', function (e) {
  var btn = e.target.closest('[data-copy]');
  if (!btn) return;
  var box = document.getElementById(btn.getAttribute('data-copy'));
  if (!box) return;
  var text = box.innerText;
  var done = function () {
    var old = btn.textContent;
    btn.textContent = 'Copiado';
    setTimeout(function () { btn.textContent = old; }, 1600);
  };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(done, function () { fallback(text, done); });
  } else { fallback(text, done); }
});
function fallback(text, done) {
  var ta = document.createElement('textarea');
  ta.value = text; document.body.appendChild(ta); ta.select();
  try { document.execCommand('copy'); } catch (err) {}
  document.body.removeChild(ta); done();
}
"""


# Cargador de Mermaid: solo se inyecta si la pagina contiene diagramas.
# Sin conexion, el navegador muestra el texto DSL dentro de <pre class="mermaid">,
# que es exactamente lo que necesita un agente para leerlo.
MERMAID_JS = """
<script src="js/mermaid.min.js"></script>
<script src="js/mermaid-init.js"></script>
"""


# ---------------------------------------------------------------------------
# 2. Primitivas de contenido
# ---------------------------------------------------------------------------
def e(value):
    """Escapa texto para insercion segura en HTML."""
    return escape(str(value), quote=False)


def ul(items, cls=""):
    body = "".join(f"<li>{i}</li>" for i in items)
    return f'<ul class="{cls}">{body}</ul>' if cls else f"<ul>{body}</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def mermaid(dsl, caption=None):
    """Diagrama en texto Mermaid: legible por humanos (render) y por agentes (DSL).

    El DSL se guarda tal cual dentro de <pre class="mermaid">. Es la unica
    representacion de mapas mentales, roadmaps y ER del corpus: no hay imagenes
    binarias, SVG ni placeholders. Si el navegador no tiene JS, el texto se lee.
    """
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="diagram">'
            f'<pre class="mermaid">{e(dsl.strip())}</pre>{cap}</figure>')


def table(headers, rows, caption=None):
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = ""
    for row in rows:
        cells = "".join(f"<td>{c}</td>" for c in row)
        body += f"<tr>{cells}</tr>"
    cap = f'<caption class="small" style="text-align:left;padding:8px 12px">{caption}</caption>' if caption else ""
    return (f'<div class="table-wrap"><table>{cap}<thead><tr>{head}</tr></thead>'
            f"<tbody>{body}</tbody></table></div>")


def callout(text, kind="rule", title=None):
    head = f"<b>{title}.</b> " if title else ""
    return f'<div class="callout {kind}">{head}{text}</div>'


def cards(items):
    """items: lista de (titulo, cuerpo_html)."""
    out = '<div class="grid">'
    for title, body in items:
        out += f'<div class="card"><h4>{title}</h4>{body}</div>'
    return out + "</div>"


def kpis(items):
    """items: lista de (valor, etiqueta)."""
    out = '<div class="kpi">'
    for value, label in items:
        out += f'<div class="box"><div class="v">{value}</div><div class="l">{label}</div></div>'
    return out + "</div>"


def section(num, title, body, kind="", anchor=None):
    anchor = anchor or f"s{num}"
    cls = f"block {kind}".strip()
    return (f'<section class="{cls}" id="{anchor}">'
            f'<h2><span class="n">{num}</span>{title}</h2>{body}</section>')


def prompt_card(p):
    """Renderiza un prompt listo para copiar, con metadatos visibles."""
    pid = p["id"]
    text = build_prompt(p)
    return (
        f'<div class="prompt">'
        f'<div class="ph"><span class="id">{pid}</span><span class="name">{p["name"]}</span>'
        f'<span class="when">{p.get("when","")}</span><span class="spacer"></span>'
        f'<button type="button" data-copy="pre-{pid}">Copiar</button></div>'
        f'<pre id="pre-{pid}">{e(text)}</pre></div>'
    )


PROMPT_SECTIONS = [
    ("ROL", "role"),
    ("BASE DE LECTURA OBLIGATORIA", "baseline"),
    ("CONTEXTO PERMANENTE", "context"),
    ("OBJETIVO", "goal"),
    ("ALCANCE Y ARCHIVOS AUTORIZADOS", "files"),
    ("PROHIBIDO", "avoid"),
    ("REGLAS DE FRONTERA", "boundary"),
    ("REGLAS DE EJECUCIÓN", "rules"),
    ("PASOS", "steps"),
    ("VERIFICACIÓN OBLIGATORIA", "verify"),
    ("CRITERIOS DE ACEPTACIÓN", "accept"),
    ("FORMATO DE ENTREGA", "output"),
    ("CONDICIONES DE PARADA", "stop"),
    ("POST-TAREA OBLIGATORIA", "post"),
]


_INLINE_TAGS = re.compile(r"</?(code|strong|em|b|i|br\s*/?)>")


def _plain(text):
    """Quita solo el marcado inline del corpus; preserva <Placeholders> de comandos."""
    from html import unescape
    return unescape(_INLINE_TAGS.sub("", str(text))).strip()


def build_prompt(p):
    """Construye el texto plano del prompt en el orden canonico de R06."""
    parts = []
    for label, key in PROMPT_SECTIONS:
        value = p.get(key)
        if not value:
            continue
        parts.append(f"## {label}")
        if isinstance(value, (list, tuple)):
            for i, item in enumerate(value, 1):
                parts.append(f"{i}. {_plain(item)}" if key in ("steps",) else f"- {_plain(item)}")
        else:
            parts.append(_plain(value))
        parts.append("")
    if p.get("budget"):
        parts.append("## PRESUPUESTO")
        parts.append(_plain(p["budget"]))
        parts.append("")
    parts.append("## CIERRE")
    parts.append("Al terminar: resume en 10 lineas que cambio, que comandos ejecutaste y con que "
                 "resultado, y que quedo fuera de alcance. No declares una tarea terminada sin "
                 "evidencia de verificacion.")
    return "\n".join(parts).strip()


def page(title, subtitle, body, toc=None, hero_badges=(), crumb="", layout_class="",
         footer_note=None):
    toc_html = ""
    if toc:
        items = "".join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor, label in toc)
        toc_html = (f'<nav class="toc" aria-label="Índice del documento"><h2>En este documento</h2>'
                    f"<ol>{items}</ol></nav>")
    badges = "".join(f'<span class="badge {k}">{v}</span>' if k else f'<span class="badge">{v}</span>'
                     for k, v in hero_badges)
    mermaid_loader = MERMAID_JS if 'class="mermaid"' in body else ""
    footer = footer_note or (
        f"{PROJECT} · Corpus documental v{DOC_VERSION} · Documento vivo: se actualiza, no se elimina. "
        f"Última revisión: {DOC_DATE}."
    )
    menu = [("index.html", "Inicio"), ("E01_Base_Datos_PostgreSQL.html", "Datos"),
            ("R01_Matriz_Trazabilidad.html", "Trazabilidad"),
            ("R02_Contratos_API.html", "Contratos"),
            ("R06_Playbook_Prompts.html", "Prompts")]
    menu_html = "".join(f'<a href="{href}">{label}</a>' for href, label in menu)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{e(subtitle)[:180]}">
<meta name="generator" content="Thimpson Docs Engine v{DOC_VERSION}">
<title>{e(title)} · {PROJECT}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="topbar"><div class="topbar-in">
  <a class="brand" href="index.html"><span class="dot">TE</span>Thimpson Express</a>
  <span class="crumbs">{crumb}</span>
  <span class="spacer"></span>
  <nav class="topmenu">{menu_html}</nav>
  <span class="v">v{DOC_VERSION} · {DOC_DATE}</span>
</div></div>
<header class="hero"><div class="hero-in">
  <div class="kicker">Ecosistema logístico · Marketplace · Subastas · SaaS multi-tenant</div>
  <h1>{title}</h1>
  <p class="lead">{subtitle}</p>
  <div class="badges">{badges}</div>
</div></header>
<div class="layout {layout_class}">
<main id="contenido">
{body}
<footer class="doc">{footer}</footer>
</main>
{toc_html}
</div>
<a class="toTop" href="#contenido">↑ Inicio</a>
<script>{JS}</script>
{mermaid_loader}
</body>
</html>
"""
