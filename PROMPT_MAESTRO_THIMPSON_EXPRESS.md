# PROMPT MAESTRO — ECOSISTEMA THIMPSON EXPRESS

> **Qué es este archivo.** Es a la vez **reporte técnico** y **prompt operativo** para OpenCode.
> Se pasa completo (o por secciones) como contexto cuando se reconstruya el ecosistema desde cero.
> Fuente de verdad: los repos `3-ThimpsonExpressPanelAdministrativo` y `4-ThimpsonExpressAppWeb`
> (paletas reales extraídas de `Publico/Recursos/css/`) y `~/.config/opencode/` (configuración real).
> Fecha de extracción: **2026-12-10**. Autor del ecosistema: **ING. DENIS MANUEL LÓPEZ MOLINA**.
> Lugar: Ocotal, Nueva Segovia, Nicaragua. Idioma obligatorio de trabajo: **español (es-419)**.

---

# PARTE I — PALETA DE COLORES REAL DEL ECOSISTEMA

Los dos repos **no usan Tailwind ni un design system externo**: usan **Bootstrap 5.3.3 + un archivo
CSS propio con tokens `--*` en `:root`**. Toda la UI deriva de esos tokens; el resto de la hoja son
reglas que consumen `var(--token)`. Consecuencia práctica: **cambiar un token repinta todo**.

| Repo | Archivo de verdad | Tema | Líneas |
|---|---|---|---|
| 3 · Panel Administrativo | `Publico/Recursos/css/admin.css` | **Oscuro (negro puro + ámbar)** | 1415 |
| 4 · App Web pública | `Publico/Recursos/css/custom.css` | **Claro (blanco + ámbar + bandas negras)** | 572 |

Ambos comparten **la misma marca cromática**: ámbar `#FBB03B` como acento único, tipografías
Space Grotesk / Inter / JetBrains Mono, **radio 0 (esquinas rectas) forzado con `!important`** y
lenguaje de movimiento con `cubic-bezier(0.16, 1, 0.3, 1)`.

## 1.1 Repo 3 — Panel Administrativo (tema oscuro)

### Tokens exactos

| Token | Valor | Rol |
|---|---|---|
| `--background` | `#000000` | Fondo global (negro puro, no gris) |
| `--surface-1` | `#0B0C0D` | Sidebar, topbar, footer, inputs en reposo |
| `--surface-2` | `#131517` | Tarjetas KPI, tablas, modales, contenedores |
| `--surface-3` | `#1A1D1F` | Iconos, botones-icono, inputs de DataTables, avatares neutros |
| `--border` | `rgba(255, 255, 255, 0.08)` | Borde estándar (≈ `#141414` sobre negro) |
| `--border-visible` | `#1A1D1F` | Borde sólido cuando el translúcido no alcanza |
| `--primary` | `#FBB03B` | Acento de marca: enlaces, botón primario, ítem activo, foco |
| `--primary-hover` | `#E5A035` | Hover del acento (≈ 8 % más oscuro) |
| `--primary-foreground` | `#000000` | Texto sobre ámbar (negro, nunca blanco) |
| `--secondary` | `#E5E5E5` | Texto secundario de alto contraste |
| `--muted` / `--muted-foreground` | `#A3A3A3` | Etiquetas, metadatos, placeholders, `th` |
| `--foreground` | `#FFFFFF` | Texto principal |
| `--destructive` | `#E53935` | Error, eliminar, logout, estado urgente |
| `--success` | `#22C55E` | Éxito, estado activo, entregado |
| `--info` | `#1976D2` | Informativo, recogido, abierto |
| `--whatsapp` | `#25D366` | Marca WhatsApp (solo fondos/botones flotantes) |

### Colores fuera de tokens (hardcodeados, hay que conocerlos)

| Valor | Uso |
|---|---|
| `#404040` / `#525252` | Pulgar del scrollbar / su hover |
| `rgba(251,176,59,0.6)` | Anillo de foco (`*:focus-visible`), 3 px |
| `rgba(251,176,59,0.3)` | Borde de tarjeta en hover, anillo de input en foco |
| `rgba(251,176,59,0.2)` / `0.15` | Fondos de estados activos / sombra de tarjeta "popular" |
| `rgba(255,255,255,0.05)` | Hover de ítem de sidebar, botón fantasma, botón secundario |
| `rgba(255,255,255,0.03)` | Hover de fila de tabla |
| `rgba(255,255,255,0.1)` | Badge inactivo/cerrado/bajo |
| `rgba(255,255,255,0.15)` | Borde de botón secundario en hover |
| `rgba(229,57,53,0.1)` / `0.12` | Fondo de logout en hover |
| `rgba(0,0,0,0.25)` | Sombra de tarjeta KPI en hover (`0 8px 24px`) |
| `rgba(0,0,0,0.5)` | Sombra del popup de SweetAlert |
| `#FFFFFF` | Texto sobre badges destructivo/info/success y sobre el spinner |

### Pares de contraste verificados (WCAG 2.2)

| Par | Ratio | Veredicto |
|---|---|---|
| `#FFFFFF` sobre `#000000` | 21.0:1 | AAA |
| `#A3A3A3` sobre `#000000` | 8.3:1 | AAA (texto pequeño OK) |
| `#A3A3A3` sobre `#131517` | ≈ 7.2:1 | AAA |
| `#FBB03B` sobre `#000000` | 11.4:1 | AAA — el ámbar **sí** sirve como texto en oscuro |
| `#000000` sobre `#FBB03B` | 11.4:1 | AAA — por eso `--primary-foreground` es negro |
| `#FFFFFF` sobre `#E53935` | 4.23:1 | AA en texto grande/UI; **no** para texto de 11 px |
| `#FFFFFF` sobre `#1976D2` | 4.62:1 | AA |
| `#FFFFFF` sobre `#22C55E` | **2.21:1** | ❌ **Falla**. El badge "activo/entregado" con texto blanco no cumple AA |
| `#FFFFFF` sobre `#25D366` | ≈ 1.9:1 | ❌ Falla (color de marca, solo icono o texto negro) |

**Deuda de contraste detectada y que NO se debe replicar al reconstruir:**
`--success` y `--whatsapp` necesitan texto **negro** (`#000000` sobre `#22C55E` = 9.5:1) o un verde
más profundo para texto blanco (`#15803D` = 5.02:1). Igual criterio para `--destructive`: usar
`#C62828` cuando el texto blanco sea de 11–13 px.

### Tipografía

```css
--font-display: 'Space Grotesk', sans-serif;  /* títulos h1–h6, marca, precios, modales */
--font-sans:    'Inter', sans-serif;          /* cuerpo, botones, navegación, formularios */
--font-mono:    'JetBrains Mono', monospace;  /* métricas KPI, etiquetas uppercase, código */
```

Escala real observada (px): `h1–h6` 600; `body` 16 / 1.5; `sidebar-link` 14/500;
`sidebar-section-title` 11/600 uppercase `letter-spacing .1em`; `topbar` alto 72;
`breadcrumb` 14; `stat-value` 28 mono 700; `stat-label` 11 mono uppercase `.05em`;
`table` 15 (celda 15, `thead` 15/600 uppercase); `form-label` 11 mono uppercase;
`modal-title` 18 display 600; `footer` 12.5; `badge` 11/600 uppercase; `btn` 14/500.

Pesos cargados por Google Fonts: Space Grotesk 400/500/600/700 · Inter 300/400/500/600/700 ·
JetBrains Mono 400/500/600. Se cargan por **CDN con fallback local** (`gestorPlugins.js`,
`data-pasos="cdn,local,cdn"` → `Publico/Recursos/fonts/google-fonts.css` y `woff2/`).

### Geometría

- `--radius: 0px` **con reset global `!important`** → todo cuadrado. Excepciones deliberadas:
  avatares y spinners al `50 %`, botones de SweetAlert a `6px`, tooltips de Bootstrap.
- Sidebar `280px` expandido / `76px` colapsado; botón de colapso 28 px (44 px en modo riel);
  breakpoint de colapso `min-width: 992px`; off-canvas por debajo de `991.98px`.
- Espaciado base 4 px: padding de contenido 24 (16 en móvil), KPI 20/24, tabla 14/16.

### Movimiento

`transition-fast: 0.15s ease-out` · `transition-smooth: 0.2s cubic-bezier(0.16,1,0.3,1)` ·
sidebar 0.3 s con la misma curva · keyframes `pulse` (opacidad 2 s), `fadeIn` .25 s,
`slideUp` .35 s, `scaleIn` .3 s, `giroRueda` 1 s · **respeta `prefers-reduced-motion`**.

## 1.2 Repo 4 — App Web pública (tema claro)

### Tokens exactos

| Token | Valor | Rol |
|---|---|---|
| `--background` | `#FAFAFA` | Fondo general |
| `--surface` | `#FFFFFF` | Tarjetas, chat, planes |
| `--border` | `rgba(0,0,0,0.12)` | Borde estándar (≈ `#E0E0E0` sobre blanco) |
| `--primary` | `#FBB03B` | Acento de marca, barra superior, botón primario |
| `--primary-hover` | `#E5A035` | Hover del acento |
| `--primary-foreground` | `#000000` | Texto sobre ámbar |
| `--dark-band` | `#000000` | Navbar, hero, footer, botón "volver arriba" |
| `--teal-band` | `#0B1F22` | Banda verde-petróleo: enlaces, chat, paginación activa |
| `--foreground` | `#111111` | Texto principal |
| `--muted-foreground` | `#555555` | Texto secundario (cumple AA) |
| `--muted` | `#A3A3A3` | Placeholders y metadatos (**no** para texto largo) |
| `--destructive` | `#E53935` | Error |
| `--success` | `#22C55E` | Éxito, paso completado |
| `--whatsapp` | `#25D366` | Botón flotante de WhatsApp |
| `--tigo` | `#00377B` | Marca Tigo (teléfono de contacto) |

### Colores fuera de tokens

| Valor | Uso |
|---|---|
| `#F3F4F6` / `#9CA3AF` / `#6B7280` | Scrollbar track / thumb / thumb hover |
| `#D1D5DB` | Estrella vacía del rating |
| `#DCFCE7` + `#166534` | Badge de rating alto (verde suave / verde profundo) |
| `#FEF9C3` + `#854D0E` | Badge de rating medio (ámbar suave / marrón) |
| `#FEE2E2` + `#991B1B` | Badge de rating bajo (rojo suave / rojo profundo) |
| `#E5E7EB` / `#6B7280` | Paso inactivo del `step-progress` y su línea |
| `rgba(251,176,59,0.5)` | Anillo de foco |
| `rgba(251,176,59,0.3)` | Sombra del botón primario en hover |
| `rgba(251,176,59,0.2)` | Halo del paso activo |
| `rgba(251,176,59,0.08)` | Burbuja decorativa del hero |
| `rgba(255,255,255,0.8 / .7 / .5 / .3 / .2 / .1 / .05)` | Texto y bordes sobre banda negra |
| `rgba(0,0,0,0.08 / .15 / .2)` | Sombras de tarjeta, navbar, botones flotantes |

### Pares de contraste

| Par | Ratio | Veredicto |
|---|---|---|
| `#111111` sobre `#FAFAFA` | 18.0:1 | AAA |
| `#555555` sobre `#FAFAFA` | 7.4:1 | AAA |
| `#A3A3A3` sobre `#FAFAFA` | **2.4:1** | ❌ solo placeholders, nunca cuerpo |
| `#0B1F22` (enlaces) sobre `#FAFAFA` | ≈ 14:1 | AAA |
| `#FFFFFF` sobre `#000000` | 21:1 | AAA |
| `#FBB03B` sobre `#FAFAFA` | **1.84:1** | ❌ el ámbar **no** sirve como texto en claro |
| `#000000` sobre `#FBB03B` | 11.4:1 | AAA |

**Regla de oro del tema claro:** `#FBB03B` es **color de relleno y de acento gráfico**, jamás color
de texto sobre fondo claro. Para texto/enlace ámbar sobre claro usar `#8C5A00` (5.9:1).

### Tipografía y geometría

Mismo trío tipográfico. `body` 16 / 1.6; `hero h1` 42 → 28 en móvil, 700, `line-height 1.1`;
`section-header h2` 28 → 22; `.eyebrow` 11 mono uppercase `.08em`; `navbar link` 14/500;
`plan .price` 36 mono 700; `footer-bottom` 12. Radio 0 global; sombras suaves
(`0 8px 24px rgba(0,0,0,.08)`); `top-bar` de 6 px de alto en mono 12; hero con burbuja de 500 px
al 8 % de opacidad.

## 1.3 Sistema unificado (lo que se debe reconstruir)

| Capa | Oscuro (repo 3) | Claro (repo 4) | Regla |
|---|---|---|---|
| Marca | `#FBB03B` | `#FBB03B` | Único acento; nunca se sustituye |
| Texto sobre marca | `#000000` | `#000000` | Siempre negro |
| Fondo | `#000000` | `#FAFAFA` | El tema cambia, la marca no |
| Superficie | `#0B0C0D`→`#1A1D1F` (4 niveles) | `#FFFFFF` (1 nivel) | Oscuro profundiza, claro aplana |
| Borde | blanco al 8 % | negro al 12 % | Translúcido, nunca gris sólido |
| Semánticos | success `#22C55E`, destructive `#E53935`, info `#1976D2` | idem sin `info` | Unificar añadiendo `--info: #0EA5E9` y `--info-bg` |
| WhatsApp | `#25D366` | `#25D366` | Solo marca; texto negro |
| Radio | 0 | 0 | Se mantiene 0 en todo |
| Fuentes | Grotesk / Inter / Mono | idem | Cargar con fallback local |

**Tokens que faltan y el prompt debe crear al reconstruir** (huecos reales detectados):
`--info-bg`, `--success-bg`, `--destructive-bg`, `--focus-ring`, `--shadow-1/2/3`,
`--space-1..8`, `--font-size-1..8`, `--z-sidebar/topbar/modal/overlay`. Hoy están hardcodeados;
centralizarlos evita el 40 % de valores repetidos que hay en ambas hojas.

---

# PARTE II — CONFIGURACIÓN DE OPENCODE (recordatorio operativo)

Ruta raíz: `C:\Users\DELL\.config\opencode\`. Todo lo siguiente está **instalado y activo**.
Después de tocar agentes, skills o `opencode.jsonc` hay que correr:

```
pwsh ~/.config/opencode/scripts/validate-opencode-config.ps1     # debe dar exit 0
opencode --standalone debug config
```

## 2.1 Modelo y proveedor

- Modelo por defecto: **`opencode/big-pickle`**.
- Proveedor local declarado en forma v2 (`providers`): `opencode` = "OpenCode Zen",
  paquete `aisdk:@ai-sdk/openai-compatible`, `baseURL https://opencode.ai/zen/v1`,
  `apiKey {env:OPENCODE_ZEN_API_KEY}`.
- Modelos declarados: `zen-default` (131 072 ctx / 8 192 out), `zen-advanced` (204 800 / 16 384),
  `zen-fast` (32 768 / 4 096).
- La clave v1 `provider` está **deprecada**: el guardián la rechaza.

## 2.2 Modos disponibles (más de plan y build)

En OpenCode cada **agente primario es un modo seleccionable**. Esta máquina tiene **47 agentes**:
46 en modo `primary` + `asuntos-legales` en modo `all` (primario y subagente). Es decir:
**`plan` + `build` (built-in) + 46 modos propios**, más `subagent` para trabajo paralelo.

- `build.md` **sobrescribe** el build nativo: ejecuta objetivos completos con estándares de élite.
- `plan` sigue siendo el modo de sólo lectura/planificación y **no** debe usarse para escribir.

Catálogo completo (nombre → dominio):

| Modo / agente | Para qué |
|---|---|
| `build` | Construcción completa de objetivos con estándares de élite |
| `plan` (built-in) | Diseño y planificación sin tocar archivos |
| `coordinador-agentes` | Arma equipo (1 líder + hasta 3 de apoyo), fusiona aportes, aplica puertas de calidad |
| `supervisor-senior` | Maestro que revisa cada petición/etapa y corrige el rumbo |
| `anfitrion-sesiones` | Continuidad entre sesiones, logística entre agentes |
| `detectar-agente` (skill) | Enrutado inicial: elige agente y skills desde la primera idea |
| `asuntos-legales` | Revisión legal NI/EE.UU. de datos, cookies, terceros, pagos, UGC, IA |
| `analisis-sistemas` | UML, casos de uso, arquitectura, requerimientos |
| `documentador_sistemas` | Documentación Word/PDF/PPT, líneas de tiempo, mapas |
| `aprendizajecontinuo` | Actualización e investigación de buenas prácticas |
| `arm-fundamentos` | Redes, SO, hardware, virtualización |
| `administracion-empresas` · `contabilidad` · `crm` | Dominio de negocio y finanzas |
| `ui` · `ux` · `material-design` · `responsive-design` · `css3-modernizaciones` · `html5-modernizaciones` · `bootstrap` | Diseño e interfaz |
| `web` · `javascript` · `php` · `laravel` · `symfony` · `mvc` · `sql` | Backend y frontend web |
| `python` · `java` · `java-spring` · `csharp` · `dotnet` · `dotnet-core` · `aspnet` · `kotlin` · `swift` · `angular` | Lenguajes y frameworks |
| `mobile` · `seguridad-movil` · `desktop` · `videojuego` · `multimedia-edicion` | Plataformas |
| `seguridad-web` · `saas-baaS-iaas` | Seguridad y nube |
| `wordpress` · `drupal` · `joomla` · `moodle` | CMS/LMS |

Reglas de uso (vienen del `AGENTS.md` global):
1. Si el usuario nombra un agente, **se usa ese**. Si no, se sigue la skill `detectar-agente`.
2. Tareas grandes o de varios dominios → `coordinador-agentes`; nunca improvisar con un agente
   "cercano": si falta el dominio, se **propone crear el agente** con plantilla v2.
3. Unidades independientes → paralelizar con `subagent`.
4. Antes de implementar algo con datos, cookies, terceros, pagos, UGC o IA → `asuntos-legales`.

## 2.3 Skills instaladas (16)

| Skill | Función |
|---|---|
| `estilo-codigo` | **Obligatoria**: banner de comentarios, identificadores en español, plantillas |
| `detectar-agente` | Enrutado inteligente agente+skills y entrevista si falta contexto |
| `supervision-senior` | Revisión senior continua de cada etapa |
| `traza-objetivo` | Documenta CÓMO se escribió el software al cerrar cada objetivo |
| `generar_documentacion` | Word/PDF/PPT, líneas de tiempo, mapas mentales, sitemaps |
| `servidor-htdocs` | Navegación y operación de `C:\SERVIDOR\Apache24`, prioridad `htdocs` |
| `archivos-abiertos-vscode` | Detecta pestañas/archivo activo de VS Code desde la terminal |
| `asuntos-legales` | Checklist legal NI/EE.UU. |
| `aprendizajecontinuo` | Investigación y actualización de prácticas |
| `buscador-modelos` | Busca e integra modelos gratuitos en opencode |
| `patrones-gof` | 23 patrones de diseño con criterio de elección |
| `php-laravel-symfony` | Backend PHP (Laravel 12+, Symfony 7.x) |
| `dotnet-aspnet-winui` | ASP.NET Core 9+, WinUI 3, MVVM |
| `bootstrap` | Bootstrap v5/v6 sobre tokens sin romper el design system |
| `vision` (`vision-reader`) | Lee PDF/imagen/PPT y captura pantalla (Florence-2 + Tesseract) |
| `ui-ux-pro-max` (global de agente) | Design intelligence: estilos, paletas, tipografías, GSAP |

**Cómo se invocan:** automáticamente por el plugin `enrutador-skills` cuando el prompt coincide con
su dominio; o explícitamente cuando el usuario nombra la skill. Toda skill se lee **fresca** de
`~/.config/opencode/skills/<id>/SKILL.md`.

## 2.4 Plugins (autocargados, NO declarar en `plugins`)

| Plugin | Qué hace |
|---|---|
| `enrutador-skills.ts` (313 líneas) | Activa la skill correcta según regex del prompt; deja log en `enrutador-skills/log.txt` |
| `fallback-modelos.ts` (335) | Al agotarse la cuota (429/409) enfría el modelo y **continúa la misma sesión** con un modelo de reserva; estado en `fallback-modelos/estado.json` |
| `garante-calidad.ts` (263) | Inyecta en cada request la regla de **verificar con comandos reales** (typecheck, lint, tests, build) y registra ediciones/comandos |
| `graphify.js` (53) | Si existe `graphify-out/graph.json`, avisa al modelo que consulte el grafo antes de leer archivos crudos |

## 2.5 Comandos, permisos y MCP

- Comandos: `commands/mobile.md`, `commands/revision-legal.md`.
- **Permisos** (v2, lista ordenada: gana la **última** regla que coincide):
  - `shell *` → **ask**; `npm *`, `npx *`, `cargo *`, `expo *`, `git status/diff/log *` → allow;
    `python|python3 *opencode-vision-skill/tools/*` → allow.
  - `edit`, `read`, `glob`, `grep` sobre `*` → **allow**.
  - `external_directory *` → **ask**, pero `C:/SERVIDOR/Apache24/*` → **allow** (regla del servidor).
  - Acciones válidas v2: `shell`, `edit`, `read`, `glob`, `grep`, `subagent`, `skill`,
    `webfetch`, `websearch`, `external_directory`. **No existen `bash` ni `list`.**
- **MCP** (`mcp.servers`, se apagan con `disabled: true`, variables en `environment`):
  `playwright` activo (chromium headless); `github`, `postgres`, `filesystem`, `brave-search`
  **desactivados**.
- Reglas anti-regresión de frontmatter: `color` en hex de 6 dígitos **entre comillas**;
  `steps` solo número; frontmatter **todo v2 o todo v1** (mezclar descarta campos en silencio).

## 2.6 Estándares de ingeniería (los inyecta `AGENTS.md` global)

- **Idioma:** todo en español es-419 (voseo): respuestas, código, comentarios, documentación.
- **Mentalidad:** pensar antes de escribir; cuestionar la petición; anticipar deuda técnica.
- **Antes de programar:** sin especificación clara **no se escribe código**; diseñar arquitectura y
  límites de módulos (deep modules) antes de la implementación; pensar casos límite.
- **Durante:** código simple y legible > "inteligente"; respetar convenciones del proyecto;
  **no añadir código no pedido**; evitar deuda técnica deliberada.
- **Al cerrar:** autocuestionar el trabajo, buscar bugs y casos sin cubrir, **verificar de verdad**
  (compila/tests/build) y ser honesto con riesgos. Nunca afirmar que funciona sin comprobarlo.
- **Continuidad:** al iniciar sesión leer `handoffs/INDEX.md` + handoff más reciente *In Progress*;
  al cerrar, escribir el handoff. Los handoffs son la memoria persistente.
- **Estilo obligatorio** (skill `estilo-codigo`): banner en español
  `ENCABEZADO → DETALLES → CUERPO DEL CÓDIGO → FIN`, **máximo 6 líneas de DETALLES** que nunca
  parafraseen el código (qué hace / vinculado a / si se altera / fecha / autor), `/** */` en PHP,
  `/* */` en cabeceras, identificadores en español aunque sean largos, **no renombrar** nada
  existente. Guardián: `scripts/validar-estilo.ps1 -Ruta <proyecto> -SoloNuevos`.
- **Servidor:** lectura/escritura/navegación sobre `C:\SERVIDOR\Apache24` con prioridad en `htdocs`; cambios en
  `apache/conf`, `php/php.ini` o `mysql/` **solo si se piden**; smoke test
  `curl -s -o /dev/null -w '%{http_code}' http://localhost:8080/<proyecto>/<ruta>`.

## 2.7 Principios SOLID y buenas prácticas exigidas

1. **S** — una clase/módulo = una razón para cambiar (controlador, modelo, vista y validador
   separados; nada de lógica SQL en la vista).
2. **O** — extensiones por configuración/composición (nuevos estados, planes o métodos de pago sin
   tocar el núcleo).
3. **L** — toda implementación de una interfaz cumple su contrato (repositorios intercambiables).
4. **I** — interfaces pequeñas y específicas (`PedidoRepository`, no `Repository` con 20 métodos).
5. **D** — depender de abstracciones: controladores → contratos → PDO/Modelo concreto inyectado.
6. **DRY con criterio:** duplicar dos veces es aceptable; abstraer antes de conocer el patrón, no.
7. **KISS/YAGNI**, nombres explícitos en español, funciones de una sola responsabilidad,
   sin números mágicos (constantes o tokens), errores explícitos (nunca `@` que silencie).
8. **Seguridad por defecto:** PDO con *prepared statements* siempre, escape de salida
   (`htmlspecialchars`) en toda vista, CSRF en formularios, sesión regenerada al autenticar,
   contraseñas con `hash_contrasena` (Argon2id/bcrypt), `declare(strict_types=1)` en PHP nuevo.
9. **Accesibilidad:** HTML semántico, `label` asociado, foco visible, contraste ≥ 4.5:1,
   `prefers-reduced-motion`, navegación por teclado.
10. **Verificación:** cada entrega termina con un comando real ejecutado y su resultado pegado.

---

# PARTE III — PROMPT MAESTRO PARA RECONSTRUIR DESDE CERO

> Pegar tal cual. Las líneas entre `---` delimitan el prompt.

---

Actuás como **equipo senior del ecosistema Thimpson Express** bajo OpenCode.

**Contexto del producto.** Thimpson Express es un ecosistema logístico y de comercio en Ocotal,
Nueva Segovia, Nicaragua: delivery, marketplace, subastas, suscripciones SaaS multi-tenant,
chatbot web y de WhatsApp, paneles administrativos y apps móviles. El corpus documental
(`0_THIMPSON_EXPRESS_DOCUMENTACION`) y sus 39 archivos HTML **son la base y la fuente de verdad**:
si un HTML cambia, los prompts que lo describen **deben actualizarse en el mismo commit**.

**Regla de idioma.** Todo en español es-419: código, comentarios, documentación, mensajes de UI,
commits y respuestas. Identificadores en español.

**Alcance de esta ejecución.** Reconstruir desde cero, en orden, los repositorios del ecosistema,
respetando la paleta, la tipografía y la configuración de OpenCode descritas arriba.

### Secuencia obligatoria de reconstrucción

1. **`1-ThimpsonExpressDB`** — esquema PostgreSQL 16 (`thimpsonexpress`, UTF8): tablas, PK/FK,
   índices, `CHECK`, `updated_at` por trigger, semilla mínima. Nada de mayúsculas ni acentos en
   nombres técnicos.
2. **`2-ThimpsonExpressAPI`** — API REST core + gateway: contratos versionados (`/api/v1`),
   autenticación JWT, códigos de estado correctos, validación de entrada, paginación y errores
   normalizados `{codigo, mensaje, detalles}`.
3. **`3-ThimpsonExpressPanelAdministrativo`** — panel PHP 8 + PostgreSQL + Bootstrap 5.3.3,
   **tema oscuro con los tokens de la Parte I.1**, sidebar colapsable de 280/76 px, layout
   `encabezadoAdmin` → `barraLateralAdmin` → vista → `pieAdmin`, carga de recursos por CDN con
   fallback local (`gestorPlugins.js`).
4. **`4-ThimpsonExpressAppWeb`** — sitio público, **tema claro con los tokens de la Parte I.2**:
   barra superior ámbar, navbar negra, hero negro, secciones blancas, CTA ámbar, footer negro,
   botones flotantes de WhatsApp/chat/volver arriba.
5. **`5-ThimpsonExpressAppCliente`**, **`6-ThimpsonExpressAppConductor`**,
   **`7-ThimpsonExpressAppNegocios`** — React Native + Expo, misma marca, navegación por roles.
6. **`8-ThimpsonExpressPanelNegocios`** — panel de negocios, mismo sistema visual que el 3.

Para cada repo: `README.md` con alcance y arranque, `.env.example`, `.gitignore`, estructura de
carpetas coherente con los demás repos y **un solo lugar** donde viven los tokens de diseño.

### Reglas de diseño que NO se negocian

- Ámbar `#FBB03B` como único acento; hover `#E5A035`; texto sobre ámbar **siempre negro**.
- **Radio 0** en todo (excepciones: avatares/spinners 50 %, botones de SweetAlert 6 px).
- Tipografías Space Grotesk (display) / Inter (sans) / JetBrains Mono (mono), con fallback local.
- Un token por decisión: nada de hex sueltos en vistas ni en componentes.
- Contraste mínimo 4.5:1; `#FBB03B` **nunca** como texto sobre fondo claro; `#22C55E` y `#25D366`
  llevan texto negro o variante oscura `#15803D` si el texto es blanco.
- Estados semánticos con badge: pendiente/urgente (rojo), en tránsito (ámbar), entregado/activo
  (verde), informativo (azul), inactivo (blanco 10 %).
- Foco visible con anillo ámbar al 50–60 %; respetar `prefers-reduced-motion`.

### Reglas de código

Aplicá **SOLID**, KISS, YAGNI y DRY con criterio; separá modelo, vista y controlador; PDO con
prepared statements; escape de salida; CSRF; sesión regenerada; `hash_contrasena`; validación en
servidor además de cliente. Escribí código simple y legible, sin dependencias nuevas que no estén
justificadas, y **sin código que no se haya pedido**.

Toda función y cabecera lleva el banner de `estilo-codigo` (`ENCABEZADO / DETALLES / CUERPO / FIN`,
máx. 6 líneas de DETALLES, en español, con fecha y autor). Antes de cerrar:
`pwsh ~/.config/opencode/scripts/validar-estilo.ps1 -Ruta <proyecto> -SoloNuevos`.

### Uso de las capacidades de OpenCode

- Elegí el **modo/agente** correcto antes de escribir: `build` para construir,
  `plan` para diseñar, `coordinador-agentes` para trabajo multi-dominio,
  `supervisor-senior` como revisión, `asuntos-legales` antes de tocar datos/pagos/UGC/IA,
  `anfitrion-sesiones` para continuidad.
- Usá las **skills** por dominio: `estilo-codigo` (siempre), `php-laravel-symfony`,
  `bootstrap`, `patrones-gof`, `servidor-htdocs`, `generar_documentacion`, `traza-objetivo`.
- Confiá en los **plugins**: el enrutador activa la skill correcta, el fallback mantiene la sesión
  si se agota la cuota y el garante-calidad exige verificación real.
- Permisos: shell pregunta salvo `npm/npx/cargo/expo/git status|diff|log`; `C:/SERVIDOR/Apache24/*` está
  permitido. No debilites esas reglas.
- Al terminar cada etapa: **handoff** en `~/.config/opencode/handoffs/` con hecho, pendiente y
  gotchas; sin handoff se considera olvidado.

### Verificación obligatoria por entrega

1. Sintaxis: `php -l` sobre cada archivo tocado (o el equivalente del stack).
2. Estilo: `validar-estilo.ps1 -SoloNuevos` en exit 0.
3. Config: `validate-opencode-config.ps1` en exit 0 si se tocó config.
4. Humo web: `curl -s -o /dev/null -w '%{http_code}' http://localhost:8080/<repo>/<ruta>` = 200.
5. Contraste de los pares nuevos contra la tabla de la Parte I.
6. Reportá el resultado **real**; si algo falla, decilo y arreglá la causa, no el síntoma.

### Documentación

Cada archivo del corpus lleva: propósito, contrato, reglas verificables, criterios de aceptación y
prompt asociado. Si cambiás un HTML, actualizá **en el mismo commit** el prompt que lo describe
(`PROMPT_OPENCODE.md`, `prompts/`, `R06_Playbook_Prompts.html`) y avisá qué quedó desincronizado.

---

# PARTE IV — PALETA DEL CORPUS DOCUMENTAL (para mantener coherencia)

Los 37 HTML de `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS` comparten **un único bloque `<style>`
idéntico** (10 737 caracteres). Ese bloque era **tema oscuro azul**; se migró a **tema claro
editorial** con tipografía más grande.

| Token | Antes (oscuro) | Ahora (claro) |
|---|---|---|
| `--bg` | `#050a12` | `#f7f8fa` |
| `--bg-2` | `#08111f` | `#eef1f6` |
| `--panel` | `#0d1828` | `#ffffff` |
| `--panel-2` | `#101f33` | `#f4f7fb` |
| `--line` | `#1e3350` | `#d7dfea` |
| `--line-soft` | `#16283f` | `#e6ebf3` |
| `--text` | `#e8f0fc` | `#16202e` |
| `--muted` | `#9ab0cd` | `#4a5a70` |
| `--dim` | `#6f88a8` | `#6b7a90` |
| `--accent` | `#3b82f6` | `#1d4ed8` |
| `--accent-2` | `#60a5fa` | `#1e40af` |
| `--ok` / `--ok-bg` | `#22c55e` / `#082016` | `#15803d` / `#e8f7ee` |
| `--warn` / `--warn-bg` | `#f59e0b` / `#241805` | `#92400e` / `#fef3c7` |
| `--bad` / `--bad-bg` | `#ef4444` / `#250d0d` | `#b91c1c` / `#fee2e2` |
| `--info` | `#38bdf8` | `#0369a1` |
| `--shadow` | `0 18px 48px rgba(0,0,0,.45)` | `0 12px 32px rgba(16,32,58,.10)` |
| Base tipográfica | 16 px | **18 px** |

Reglas del corpus:

1. Cada página abre con un enlace visible **«← Volver al índice»** además del breadcrumb.
2. El tema es claro; **prohibido** reintroducir fondos `#05…`/`#0d…` o texto blanco.
3. El código va en mono sobre `#f1f5f9`; las tablas alternan con `#f8fafc`.
4. `index.html` es la puerta de entrada; toda página debe poder volver a él en un clic.
5. Cambiar un HTML **obliga** a actualizar su prompt asociado (ver Parte III, sección Documentación).
