"""
ds.py - Sistema de diseno y motor de render del corpus documental Thimpson Express.

Este modulo concentra UNA sola fuente de verdad para la presentacion:
  * Variables de diseno (paleta, tipografia, espaciado, radios).
  * Shell HTML con navegacion, indice lateral, boton de copiado y modo impresion.
  * Primitivas de contenido: secciones, listas, tablas, tarjetas de prompt.

Regla de ingenieria: ningun documento de etapa escribe CSS propio. Si un documento
necesita un componente nuevo, se agrega aqui y se reutiliza en los 34 archivos.
Eso elimina la deriva visual y reduce el costo de mantenimiento.
"""

from html import escape
import re

DOC_VERSION = "2.3.2"
DOC_DATE = "2026-12-08"
PROJECT = "Servicio Express Thimpson"

# ---------------------------------------------------------------------------
# 1. Sistema de diseno
# ---------------------------------------------------------------------------
CSS = """
:root{
  --bg:#050a12; --bg-2:#08111f; --panel:#0d1828; --panel-2:#101f33;
  --line:#1e3350; --line-soft:#16283f;
  --text:#e8f0fc; --muted:#9ab0cd; --dim:#6f88a8;
  --accent:#3b82f6; --accent-2:#60a5fa; --accent-ink:#0b1a30;
  --ok:#22c55e; --ok-bg:#082016; --warn:#f59e0b; --warn-bg:#241805;
  --bad:#ef4444; --bad-bg:#250d0d; --info:#38bdf8;
  --radius:16px; --radius-sm:10px;
  --font:'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif;
  --mono:'Cascadia Code','JetBrains Mono','Fira Code',Consolas,'Courier New',monospace;
  --shadow:0 18px 48px rgba(0,0,0,.45);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:
    radial-gradient(1100px 620px at 78% -10%,rgba(59,130,246,.16),transparent 62%),
    radial-gradient(900px 500px at 0% 0%,rgba(14,116,144,.12),transparent 55%),
    linear-gradient(180deg,var(--bg),var(--bg-2) 40%,#061020 100%);
  background-attachment:fixed;color:var(--text);font-family:var(--font);
  font-size:16px;line-height:1.72;-webkit-font-smoothing:antialiased;
}
a{color:var(--accent-2);text-decoration:none;border-bottom:1px solid rgba(96,165,250,.25)}
a:hover{color:#fff;border-bottom-color:#fff}
.skip{position:absolute;left:-9999px;top:0;background:var(--accent);color:#fff;padding:10px 16px;z-index:99}
.skip:focus{left:12px;top:12px}
/* ---------- cabecera ---------- */
.topbar{
  position:sticky;top:0;z-index:40;backdrop-filter:blur(14px);
  background:rgba(5,10,18,.82);border-bottom:1px solid var(--line-soft);
}
.topbar-in{max-width:1420px;margin:0 auto;padding:10px 22px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:.2px;color:#fff;border:0}
.brand .dot{width:10px;height:10px;border-radius:50%;background:var(--accent);box-shadow:0 0 14px var(--accent)}
.crumbs{color:var(--dim);font-size:.82rem}
.crumbs a{color:var(--muted);border:0}
.topbar .spacer{flex:1}
.topbar .v{font-size:.75rem;color:var(--dim);font-family:var(--mono)}
/* ---------- portada ---------- */
header.hero{
  border-bottom:1px solid var(--line-soft);padding:52px 22px 38px;
  background:radial-gradient(760px 300px at 82% 0%,rgba(59,130,246,.22),transparent 68%);
}
.hero-in{max-width:1420px;margin:0 auto}
.kicker{display:inline-flex;align-items:center;gap:10px;font-size:.76rem;letter-spacing:.16em;
  text-transform:uppercase;color:var(--accent-2);font-weight:700;margin-bottom:14px}
h1{margin:0 0 12px;font-size:clamp(1.7rem,3vw,2.5rem);line-height:1.18;letter-spacing:-.6px;color:#fff}
.lead{color:var(--muted);max-width:92ch;font-size:1.03rem;margin:0 0 20px}
.badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}
.badge{background:#0f2036;border:1px solid var(--line);color:#cfe0ff;border-radius:999px;
  padding:5px 12px;font-size:.78rem;white-space:nowrap}
.badge.ok{background:var(--ok-bg);border-color:#14532d;color:#a7f3d0}
.badge.warn{background:var(--warn-bg);border-color:#57410c;color:#fde68a}
.badge.bad{background:var(--bad-bg);border-color:#5b1b1b;color:#fecaca}
.badge.info{background:#062432;border-color:#0e4a63;color:#a5f3fc}
/* ---------- estructura ---------- */
.layout{max-width:1420px;margin:0 auto;padding:26px 22px 100px;display:grid;
  grid-template-columns:minmax(0,1fr) 286px;gap:34px;align-items:start}
.layout.solo{grid-template-columns:minmax(0,1fr)}
main{min-width:0}
nav.toc{position:sticky;top:74px;background:rgba(13,24,40,.9);border:1px solid var(--line);
  border-radius:var(--radius);padding:18px 16px;font-size:.85rem;max-height:calc(100vh - 100px);overflow:auto}
nav.toc h2{font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--dim);
  margin:0 0 12px;border:0;padding:0}
nav.toc ol{margin:0;padding-left:18px;color:var(--muted)}
nav.toc li{margin:5px 0}
nav.toc a{color:#b9cbe6;border:0;display:inline-block;padding:1px 0}
nav.toc a:hover{color:#fff}
/* ---------- secciones ---------- */
section.block{background:linear-gradient(180deg,rgba(16,31,51,.94),rgba(11,22,38,.94));
  border:1px solid var(--line);border-radius:var(--radius);padding:26px 28px;margin:0 0 20px;
  box-shadow:0 10px 28px rgba(0,0,0,.22);scroll-margin-top:82px}
section.block.hi{border-color:#2b5b97;background:linear-gradient(180deg,rgba(18,38,64,.97),rgba(10,22,38,.97))}
section.block.warn{border-left:4px solid var(--warn)}
section.block.danger{border-left:4px solid var(--bad)}
section.block.ok{border-left:4px solid var(--ok)}
section.block h2{margin:0 0 14px;font-size:1.32rem;color:#fff;letter-spacing:-.25px;display:flex;gap:12px;align-items:baseline}
section.block h2 .n{font-family:var(--mono);font-size:.85rem;color:var(--accent-2);
  background:#0a1b31;border:1px solid var(--line);border-radius:6px;padding:2px 8px;flex:none}
h3{margin:22px 0 8px;font-size:1.05rem;color:#d6e6ff}
h4{margin:16px 0 6px;font-size:.94rem;color:#a9c7ff;text-transform:uppercase;letter-spacing:.06em}
p{margin:10px 0;color:#dbe7f8}
small,.small{font-size:.84rem;color:var(--muted)}
ul,ol{padding-left:22px;margin:8px 0}
li{margin:6px 0;color:#d5e2f4}
li>strong{color:#fff}
.table-wrap{overflow-x:auto;border:1px solid var(--line-soft);border-radius:12px;margin:14px 0}
table{width:100%;border-collapse:collapse;font-size:.9rem;min-width:560px}
th,td{padding:10px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line-soft)}
th{background:#102540;color:#bfd7f8;font-size:.76rem;text-transform:uppercase;letter-spacing:.07em;
  position:sticky;top:0;font-weight:700}
tbody tr:nth-child(even){background:rgba(255,255,255,.016)}
tbody tr:hover{background:rgba(59,130,246,.07)}
td code,li code,p code{white-space:nowrap}
code{font-family:var(--mono);font-size:.86em;background:#04101f;border:1px solid var(--line-soft);
  border-radius:6px;padding:1px 6px;color:#bfe0ff}
pre{font-family:var(--mono);font-size:.83rem;line-height:1.62;background:#030b15;
  border:1px solid var(--line);border-radius:12px;padding:16px 18px;overflow:auto;
  white-space:pre-wrap;word-break:break-word;color:#d6e8ff;margin:12px 0}
/* ---------- tarjetas ---------- */
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin:14px 0}
.card{background:#0b1a2d;border:1px solid var(--line-soft);border-radius:12px;padding:16px 18px}
.card h4{margin-top:0}
.callout{border-radius:12px;padding:14px 18px;margin:14px 0;border-left:4px solid var(--info);
  background:#071b26;color:#cfe9f5;font-size:.94rem}
.callout b{color:#fff}
.callout.rule{border-left-color:var(--accent);background:#0a1a2f;color:#d7e6ff}
.callout.ok{border-left-color:var(--ok);background:var(--ok-bg);color:#ccf5dd}
.callout.warn{border-left-color:var(--warn);background:var(--warn-bg);color:#ffe6b3}
.callout.bad{border-left-color:var(--bad);background:var(--bad-bg);color:#ffd0d0}
.kpi{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));margin:14px 0}
.kpi .box{background:#08192c;border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.kpi .v{font-family:var(--mono);font-size:1.35rem;color:#fff;font-weight:700}
.kpi .l{font-size:.76rem;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
/* ---------- prompts ---------- */
.prompt{background:#04140d;border:1px solid #14532d;border-radius:14px;margin:16px 0;overflow:hidden}
.prompt .ph{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:11px 16px;
  background:#062315;border-bottom:1px solid #14532d}
.prompt .ph .id{font-family:var(--mono);font-size:.76rem;background:#0b3a22;color:#a7f3d0;
  border:1px solid #1d6b41;border-radius:6px;padding:1px 7px}
.prompt .ph .name{font-weight:700;color:#e8fff1;font-size:.94rem}
.prompt .ph .when{color:#8fc9a8;font-size:.78rem}
.prompt .ph .spacer{flex:1}
.prompt .ph button{cursor:pointer;background:#0d3a24;color:#b9f8d3;border:1px solid #1d6b41;
  border-radius:8px;padding:4px 10px;font-size:.75rem;font-family:var(--font)}
.prompt .ph button:hover{background:#14532d;color:#fff}
.prompt pre{margin:0;border:0;border-radius:0;background:#03100a;color:#d8ffe8}
/* ---------- varios ---------- */
.pill{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.04em;border-radius:999px;
  padding:2px 9px;border:1px solid var(--line);color:#cfe0ff;background:#102540}
.pill.p0{background:#1e293b;color:#e2e8f0}.pill.p1{background:#172554;color:#bfdbfe}
.pill.p2{background:#052e16;color:#bbf7d0}.pill.p3{background:#3b1d05;color:#fed7aa}
.pill.p4{background:#2e1065;color:#ddd6fe}.pill.p5{background:#4a0519;color:#fecdd3}
.pill.p6{background:#083344;color:#a5f3fc}.pill.p7{background:#3f2d05;color:#fde68a}
.pill.p8{background:#1f2937;color:#d1d5db}.pill.tr{background:#0b3a4a;color:#a5f3fc}
.tag-ok{color:#86efac}.tag-warn{color:#fcd34d}.tag-bad{color:#fca5a5}
hr{border:0;border-top:1px solid var(--line-soft);margin:26px 0}
footer.doc{border-top:1px solid var(--line-soft);margin-top:34px;padding-top:18px;color:var(--dim);font-size:.82rem}
.toTop{position:fixed;right:20px;bottom:20px;background:#102540;border:1px solid var(--line);
  color:#cfe0ff;border-radius:999px;padding:10px 15px;font-size:.8rem;box-shadow:var(--shadow);z-index:50}
.toTop:hover{background:var(--accent);color:#fff}
/* ---------- diagramas legibles por maquina (Mermaid) ---------- */
.diagram{background:#040d19;border:1px solid var(--line);border-radius:12px;padding:16px 18px;
  margin:14px 0;overflow:auto;text-align:center}
.diagram pre.mermaid{margin:0;background:transparent;border:0;padding:0;text-align:left;
  white-space:pre;color:#cfe4ff;font-family:var(--mono);font-size:.82rem;line-height:1.7}
.diagram figcaption{font-size:.78rem;color:var(--dim);margin-top:10px;text-align:left}
.diagram-source{margin:10px 0 0}
.diagram-source summary{cursor:pointer;font-size:.76rem;color:var(--muted);letter-spacing:.04em}
.diagram-source pre{margin:8px 0 0;font-size:.78rem}
/* ---------- arbol (mapas mentales) ---------- */
.tree{font-family:var(--mono);font-size:.84rem;line-height:1.85;background:#040d19;
  border:1px solid var(--line);border-radius:12px;padding:18px;overflow:auto;white-space:pre;color:#cfe4ff}
.tree b{color:#fff}
.tree i{color:#7dd3fc;font-style:normal}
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
}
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
<script type="module">
import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
mermaid.initialize({
  startOnLoad: true,
  securityLevel: 'loose',
  theme: 'dark',
  fontFamily: 'Segoe UI, system-ui, sans-serif',
  themeVariables: {
    background: '#040d19', primaryColor: '#102540', primaryTextColor: '#e8f0fc',
    primaryBorderColor: '#2b5b97', lineColor: '#60a5fa', secondaryColor: '#0b1a2d',
    tertiaryColor: '#0b1a2d', fontSize: '13px'
  }
});
</script>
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
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{e(subtitle)[:180]}">
<meta name="generator" content="Thimpson Docs Engine v{DOC_VERSION}">
<title>{e(title)} · {PROJECT}</title>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="topbar"><div class="topbar-in">
  <a class="brand" href="index.html"><span class="dot"></span>THIMPSON EXPRESS</a>
  <span class="crumbs">{crumb}</span>
  <span class="spacer"></span>
  <span class="v">docs v{DOC_VERSION} · {DOC_DATE}</span>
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
