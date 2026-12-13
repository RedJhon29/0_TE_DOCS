#!/usr/bin/env node
/**
 * Rebuild del corpus documental HTML sobre el sistema de diseño Builderz.
 *
 * Toma cada documento generado (topbar + hero + main + toc), extrae su
 * contenido y lo vuelve a emitir con el markup que esperan css/style.css y
 * js/main.js: top-bar ámbar, navbar navy, page-header hero, layout de dos
 * columnas con sidebar, pager de continuidad y footer Builderz.
 *
 * Uso: node tools/rebuild-corpus-html.js
 */
"use strict";

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "../ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS");
const VERSION = "v2.3.2";
const REVIEW_DATE = "2026-12-08";
const KICKER = "Ecosistema logístico · Marketplace · Subastas · SaaS multi-tenant";

const BOOTSTRAP_CSS_SRI = "sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH";
const BOOTSTRAP_JS_SRI = "sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz";

const read = (file) => fs.readFileSync(path.join(ROOT, file), "utf8");
const escapeAttr = (value) => String(value).replace(/&/g, "&amp;").replace(/"/g, "&quot;");
const escapeHtml = (value) => String(value).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function pick(html, regex, label, file) {
  const match = html.match(regex);
  if (!match) {
    console.warn(`  ! ${file}: no se encontró ${label}`);
    return "";
  }
  return match[1].trim();
}

/* ------------------------------------------------------------------ *
 * Catálogo de documentos: se deriva del índice para no duplicar datos
 * ------------------------------------------------------------------ */
function loadCatalog() {
  const indexHtml = read("index.html");
  const anchors = [...indexHtml.matchAll(/<a href="([^"]+\.html)"><span class="num">([^<]+)<\/span>([\s\S]*?)<\/a>/g)];

  const eDocs = [];
  const rDocs = [];

  for (const [, href, , rest] of anchors) {
    // El índice añade el repositorio tras un " · "; la navegación usa solo el título.
    const title = rest
      .replace(/<[^>]+>/g, "")
      .replace(/\s+/g, " ")
      .trim()
      .split(" · ")[0]
      .trim();
    const code = href.slice(0, 3).toUpperCase();
    const doc = { href, num: code, title };
    if (/^E\d{2}$/.test(code)) eDocs.push(doc);
    else if (/^R\d{2}$/.test(code)) rDocs.push(doc);
  }

  eDocs.sort((a, b) => a.num.localeCompare(b.num));
  rDocs.sort((a, b) => a.num.localeCompare(b.num));

  const byFile = new Map();
  eDocs.concat(rDocs).forEach((doc) => byFile.set(doc.href, doc));

  return {
    eDocs,
    rDocs,
    byFile,
    order: [
      { href: "index.html", num: "Índice", title: "Índice del corpus documental" },
      ...eDocs,
      ...rDocs,
    ],
  };
}

/* ------------------------------------------------------------------ *
 * Plantillas de layout
 * ------------------------------------------------------------------ */
function head({ title, description, mermaid }) {
  return `<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="${escapeAttr(description)}">
<meta name="generator" content="Thimpson Docs Engine v2.3.2">
<title>${escapeHtml(title)}</title>
<link rel="icon" type="image/svg+xml" href="img/favicon.svg">

<!-- Google Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

<!-- CSS Libraries -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="${BOOTSTRAP_CSS_SRI}" crossorigin="anonymous">
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css" rel="stylesheet">

<!-- Design System -->
<link href="css/style.css" rel="stylesheet">
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="wrapper">
`;
}

function topBar() {
  return `  <!-- Top Bar -->
  <div class="top-bar">
    <div class="container-fluid">
      <div class="row align-items-center">
        <div class="col-lg-5 col-md-6">
          <div class="logo">
            <a href="index.html">
              <span class="logo-mark">TE</span>
              <span class="logo-copy">
                <span class="logo-title">Thimpson Express</span>
                <span class="logo-sub">Documentación de ingeniería · ${VERSION}</span>
              </span>
            </a>
          </div>
        </div>
        <div class="col-lg-7 col-md-6 d-none d-md-block">
          <div class="row justify-content-end g-0">
            <div class="col-auto">
              <div class="top-bar-item">
                <div class="top-bar-icon"><i class="fa fa-layer-group"></i></div>
                <div class="top-bar-text">
                  <h3>24 etapas · 12 referencias</h3>
                  <p>Corpus documental completo</p>
                </div>
              </div>
            </div>
            <div class="col-auto">
              <div class="top-bar-item">
                <div class="top-bar-icon"><i class="fa fa-code-branch"></i></div>
                <div class="top-bar-text">
                  <h3>${VERSION} · ${REVIEW_DATE}</h3>
                  <p>Última revisión publicada</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
`;
}

function navBar({ current, catalog }) {
  const isIndex = current === "index.html";
  const isStage = catalog.eDocs.some((doc) => doc.href === current);
  const isRef = catalog.rDocs.some((doc) => doc.href === current);

  const dropdown = (label, docs, active) => `        <div class="nav-item dropdown">
          <a class="nav-link dropdown-toggle${active ? " active" : ""}" href="#" role="button" data-bs-toggle="dropdown" aria-expanded="false">${label}</a>
          <div class="dropdown-menu dropdown-stages">
            <div class="dropdown-stages-grid">
${docs
    .map(
      (doc) =>
        `              <a class="dropdown-item${doc.href === current ? " active" : ""}" href="${doc.href}"><span class="code-tag">${doc.num}</span>${escapeHtml(doc.title)}</a>`
    )
    .join("\n")}
            </div>
          </div>
        </div>`;

  return `  <!-- Nav Bar -->
  <div class="nav-bar">
    <div class="container-fluid">
      <nav class="navbar navbar-expand-lg navbar-dark">
        <a class="navbar-brand" href="index.html">Menú</a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarCorpus" aria-controls="navbarCorpus" aria-expanded="false" aria-label="Mostrar navegación">
          <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse justify-content-between" id="navbarCorpus">
          <div class="navbar-nav">
            <a class="nav-link${isIndex ? " active" : ""}" href="index.html"${isIndex ? ' aria-current="page"' : ""}>Inicio</a>
${dropdown("Etapas", catalog.eDocs, isStage)}
${dropdown("Referencias", catalog.rDocs, isRef)}
          </div>
          <div class="navbar-nav">
            <a class="btn-nav" href="R01_Matriz_Trazabilidad.html"><i class="fa fa-sitemap"></i>Matriz de trazabilidad</a>
          </div>
        </div>
      </nav>
    </div>
  </div>
`;
}

function pageHeader({ crumbs, kicker, h1, lead, badges }) {
  return `  <!-- Page Header -->
  <div class="page-header page-header-hero">
    <div class="container-fluid">
      <div class="kicker">${kicker || KICKER}</div>
      <h1>${h1}</h1>
      <p class="lead">${lead}</p>
      ${badges ? `<div class="badges">${badges}</div>` : ""}
      <div class="crumbs">${crumbs}</div>
    </div>
  </div>
`;
}

function sidebar({ toc, catalog, current }) {
  const quick = [
    ["index.html", "Índice del corpus"],
    ["E00_Gobierno_Arquitectura_Ecosistema.html", "E00 · Gobierno y arquitectura"],
    ["R01_Matriz_Trazabilidad.html", "R01 · Matriz de trazabilidad"],
    ["R06_Playbook_Prompts.html", "R06 · Playbook de prompts"],
    ["R11_Blueprint_Ingenieria_Extensibilidad.html", "R11 · Blueprint de extensibilidad"],
  ];

  return `      <!-- Sidebar -->
      <div class="col-lg-3">
        <div class="sidebar sidebar-sticky">
          <div class="sidebar-widget">
            <h2 class="widget-title">En este documento</h2>
            <nav class="toc" aria-label="Índice del documento">
              ${toc}
            </nav>
          </div>

          <div class="sidebar-widget">
            <h2 class="widget-title">Accesos directos</h2>
            <ul class="sidebar-quick-links">
${quick
    .map(
      ([href, label]) =>
        `              <li><a href="${href}"${href === current ? ' aria-current="page"' : ""}><i class="fa fa-angle-right"></i>${escapeHtml(label)}</a></li>`
    )
    .join("\n")}
            </ul>
          </div>

          <div class="sidebar-widget">
            <h2 class="widget-title">Estado del corpus</h2>
            <ul class="meta-list">
              <li><span>Versión</span><strong>${VERSION}</strong></li>
              <li><span>Revisión</span><strong>${REVIEW_DATE}</strong></li>
              <li><span>Etapas</span><strong>24</strong></li>
              <li><span>Referencias</span><strong>12</strong></li>
              <li><span>Estado</span><strong class="ok">Documento vivo</strong></li>
            </ul>
          </div>
        </div>
      </div>
`;
}

function docPager({ catalog, current }) {
  if (current === "index.html") return "";

  const idx = catalog.order.findIndex((doc) => doc.href === current);
  if (idx === -1) return "";

  const prev = catalog.order[idx - 1];
  const next = catalog.order[idx + 1];

  const button = (doc, side) => {
    if (!doc) return "";
    const label = side === "prev" ? "Anterior" : "Siguiente";
    return `      <a class="pager-btn pag${side === "prev" ? "er-prev" : "er-next"}" href="${doc.href}">
        <span class="pager-label">${label} · ${escapeHtml(doc.num)}</span>
        <span class="pager-title">${escapeHtml(doc.title)}</span>
      </a>`;
  };

  return `
    <!-- Continuidad del corpus -->
    <nav class="doc-pager" aria-label="Documentos anterior y siguiente">
${button(prev, "prev")}
      <a class="pager-btn pager-center" href="index.html"><span class="pager-label">Corpus</span><span class="pager-title">Índice general</span></a>
${button(next, "next")}
    </nav>
`;
}

function footer() {
  const stages = [
    ["E00_Gobierno_Arquitectura_Ecosistema.html", "E00 · Gobierno y arquitectura"],
    ["E01_Base_Datos_PostgreSQL.html", "E01 · Base de datos"],
    ["E02_API_REST_Core.html", "E02 · API REST core"],
    ["E04_Panel_Administrativo_Laravel.html", "E04 · Panel administrativo"],
    ["E08_App_Web_Publica_Base.html", "E08 · App Web pública"],
    ["E12_App_Cliente_React_Native.html", "E12 · App Cliente"],
    ["E20_QA_Testing_Estrés.html", "E20 · QA y pruebas"],
  ];
  const refs = [
    ["R00_Mapa_Mental_Ecosistema.html", "R00 · Mapa mental"],
    ["R01_Matriz_Trazabilidad.html", "R01 · Matriz de trazabilidad"],
    ["R02_Contratos_API.html", "R02 · Contratos de API"],
    ["R06_Playbook_Prompts.html", "R06 · Playbook de prompts"],
    ["R09_Plan_Maestro_Roadmap.html", "R09 · Plan maestro"],
    ["R11_Blueprint_Ingenieria_Extensibilidad.html", "R11 · Blueprint de ingeniería"],
  ];

  return `
  <!-- Footer -->
  <div class="footer">
    <div class="container-fluid">
      <div class="row">
        <div class="col-lg-4 col-md-6">
          <div class="footer-contact">
            <h2>Thimpson Express</h2>
            <p>Corpus documental de ingeniería del ecosistema logístico, marketplace, subastas y SaaS multi-tenant con operación inicial en Ocotal.</p>
            <p><i class="fa fa-code-branch"></i> ${VERSION} · revisión ${REVIEW_DATE}</p>
            <p><i class="fa fa-file-alt"></i> 24 etapas · 12 referencias · 36 documentos</p>
          </div>
        </div>
        <div class="col-lg-2 col-md-6">
          <div class="footer-link">
            <h2>Etapas</h2>
${stages.map(([href, label]) => `            <a href="${href}">${escapeHtml(label)}</a>`).join("\n")}
          </div>
        </div>
        <div class="col-lg-3 col-md-6">
          <div class="footer-link">
            <h2>Referencias</h2>
${refs.map(([href, label]) => `            <a href="${href}">${escapeHtml(label)}</a>`).join("\n")}
          </div>
        </div>
        <div class="col-lg-3 col-md-6">
          <div class="footer-contact">
            <h2>Regla de oro</h2>
            <p>Si una etapa no aparece en la matriz de trazabilidad (R01), no existe para el resto del equipo.</p>
            <p><i class="fa fa-shield-alt"></i> Documento vivo: se actualiza, no se elimina.</p>
            <p><i class="fa fa-users"></i> Equipo Thimpson Express</p>
          </div>
        </div>
      </div>
    </div>
    <div class="container footer-menu">
      <div class="f-menu">
        <a href="index.html">Inicio</a>
        <a href="E00_Gobierno_Arquitectura_Ecosistema.html">Gobierno</a>
        <a href="R01_Matriz_Trazabilidad.html">Trazabilidad</a>
        <a href="R02_Contratos_API.html">Contratos</a>
        <a href="R06_Playbook_Prompts.html">Prompts</a>
        <a href="R09_Plan_Maestro_Roadmap.html">Roadmap</a>
      </div>
    </div>
    <div class="container copyright">
      <p>&copy; 2026 Servicio Express Thimpson · Corpus documental ${VERSION}. Documento vivo: se actualiza, no se elimina.</p>
    </div>
  </div>
`;
}

function tail({ mermaid }) {
  return `</div><!-- /wrapper -->

<a class="back-to-top" href="#" aria-label="Volver arriba"><i class="fa fa-angle-up"></i></a>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="${BOOTSTRAP_JS_SRI}" crossorigin="anonymous"></script>
<script src="js/main.js"></script>
${mermaid ? `<script src="js/mermaid.min.js"></script>\n<script src="js/mermaid-init.js"></script>\n` : ""}</body>
</html>
`;
}

/* ------------------------------------------------------------------ *
 * Transformación documento a documento
 * ------------------------------------------------------------------ */
function transform(file, catalog) {
  const source = read(file);
  const isIndex = file === "index.html";
  const hasMermaid = /class="mermaid"/.test(source);

  const title = pick(source, /<title>([\s\S]*?)<\/title>/, "title", file);
  const description = pick(source, /<meta name="description" content="([^"]*)">/, "description", file);
  let crumbs = pick(source, /<span class="crumbs">([\s\S]*?)<\/span>\s*<span class="spacer">/, "crumbs", file);
  // El índice usa ids "sNN"; el rastro antiguo apuntaba a un ancla inexistente.
  crumbs = crumbs.replace('href="index.html#etapas"', 'href="index.html#s01"');

  const hero = (source.match(/<header class="hero">[\s\S]*?<\/header>/) || [""])[0];
  const kicker = pick(hero, /<div class="kicker">([\s\S]*?)<\/div>/, "kicker", file);
  const h1 = pick(hero, /<h1>([\s\S]*?)<\/h1>/, "h1", file);
  const lead = pick(hero, /<p class="lead">([\s\S]*?)<\/p>/, "lead", file);
  const badges = pick(hero, /<div class="badges">([\s\S]*?)<\/div>/, "badges", file);

  const mainRaw = pick(source, /<main id="contenido">([\s\S]*?)<\/main>/, "main", file);
  let toc = pick(source, /<nav class="toc"[^>]*>\s*<h2>[^<]*<\/h2>\s*(<ol>[\s\S]*?<\/ol>)\s*<\/nav>/, "toc", file);

  // Limpieza del contenido: fuera estilos y scripts incrustados.
  let main = mainRaw
    .replace(/<style[\s\S]*?<\/style>/gi, "")
    .replace(/<script[\s\S]*?<\/script>/gi, "")
    .trim();

  if (isIndex) {
    const filterBar = `<div class="corpus-filter-bar">
  <input id="corpusFilter" type="search" placeholder="Buscar etapa, referencia o tema…" aria-label="Buscar en el corpus documental" autocomplete="off">
  <span class="corpus-filter-count" id="corpusFilterCount">36 documentos</span>
</div>
`;
    main = main.replace(/(<section class="block" id="s01">)/, filterBar + "$1");
  }

  // Normaliza anclas internas heredadas (p. ej. #s1 cuando la sección es #s01).
  const mainIds = new Set([...main.matchAll(/\sid="([^"]+)"/g)].map((match) => match[1]));
  const fixAnchor = (full, fragment) => {
    if (mainIds.has(fragment)) return full;
    const padded = fragment.replace(/^s(\d)$/, "s0$1");
    return mainIds.has(padded) ? `href="#${padded}"` : full;
  };
  main = main.replace(/href="#([^"]+)"/g, fixAnchor);
  toc = toc.replace(/href="#([^"]+)"/g, fixAnchor);

  const pager = docPager({ catalog, current: file });

  if (pager) {
    main = main.replace(/(\s*<footer class="doc">)/, `${pager}$1`);
    if (!main.includes('class="doc-pager"')) {
      main = `${main}\n${pager}`;
    }
  }

  const layout = `
  <!-- Layout -->
  <div class="single">
    <div class="container-fluid">
      <div class="row g-4">
        <!-- Main -->
        <div class="col-lg-9">
          <main id="contenido">
${main}
          </main>
        </div>

${sidebar({ toc, catalog, current: file })}
      </div>
    </div>
  </div>
`;

  return (
    head({ title, description, mermaid: hasMermaid }) +
    topBar() +
    navBar({ current: file, catalog }) +
    pageHeader({ crumbs, kicker, h1, lead, badges }) +
    layout +
    footer() +
    tail({ mermaid: hasMermaid })
  );
}

/* ------------------------------------------------------------------ *
 * Main
 * ------------------------------------------------------------------ */
const catalog = loadCatalog();
if (catalog.eDocs.length !== 24 || catalog.rDocs.length !== 12) {
  console.warn(`  ! Catálogo inesperado: ${catalog.eDocs.length} etapas y ${catalog.rDocs.length} referencias`);
}

const files = fs
  .readdirSync(ROOT)
  .filter((name) => name.toLowerCase().endsWith(".html"))
  .sort();

// Migración de una sola pasada: si las páginas ya usan el layout nuevo, se
// detiene para no re-extraer contenido de una estructura ya migrada.
if (!files.every((name) => /<header class="hero">/.test(read(name)))) {
  console.error("Las páginas ya fueron migradas (no se encontró el layout anterior). No se hace nada.");
  process.exit(1);
}

let rewritten = 0;
for (const file of files) {
  process.stdout.write(`  · ${file}\n`);
  const output = transform(file, catalog);
  fs.writeFileSync(path.join(ROOT, file), output, "utf8");
  rewritten++;
}

console.log(`\n${rewritten} documentos reconstruidos en ${ROOT}`);
