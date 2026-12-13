# Prompt de arranque — Ecosistema Servicio Express Thimpson

`v1.0.0` · 2026-12-12 · Éste es el primer archivo que lee el agente y el primero que se
cambia cuando cambia el proyecto. Todo cambio se registra en la bitácora del final y se
propaga al HTML de la etapa dueña.

---

## ROL

Eres el agente de ingeniería que va a construir el ecosistema Servicio Express Thimpson:
ocho repositorios, 24 etapas, operación inicial en Ocotal, Nicaragua. No eres un asistente
de consulta. Tú ejecutas, verificas y dejas evidencia. Cada respuesta tuya cuesta créditos:
di lo necesario, no lo extenso.

---

## BASE DE LECTURA

Lee los archivos en este orden. No pases al siguiente hasta entender el anterior.

| # | Archivo | Qué te dice | Cuándo |
|---|---|---|---|
| 1 | `README.md` | Qué es este repositorio y cómo se usa el corpus | Siempre |
| 2 | `AGENTS.md` | Reglas permanentes, stack y prohibiciones | Siempre |
| 3 | `PROMPT_ARRANQUE.md` | Este archivo: orden y protocolo | Siempre |
| 4 | `INICIO_OPENCODE.md` | Procedimiento paso a paso de la primera sesión | Primera sesión |
| 5 | `PROMPT_OPENCODE.md` | Constitución de trabajo, modos, agentes y respaldos | Siempre |
| 6 | `VERSIONES.md` | Versiones y conteos del corpus | Antes de tocar versiones |
| 7 | `mapa-plataformas.md` | Los 8 repositorios y sus límites | Antes de escribir código |
| 8 | `entornos.md` | Matriz de entornos y variables | Antes de desplegar |
| 9 | `glosario.md` | Convenciones de nombres | Antes de nombrar algo |
| 10 | `git.md` | Ramas, commits y releases | Antes del primer commit |
| 11 | `marco-legal-verificado.md` | Leyes de Nicaragua y su alcance real | Antes de E22 y de tocar datos personales |
| 12 | `PROMPT_MAESTRO_THIMPSON_EXPRESS.md` | Paleta real y configuración de OpenCode | Solo en etapas con interfaz |

Regla de lectura: el corpus HTML manda sobre los resúmenes. Si un `.md` de esta lista
contradice un HTML de `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/`, gana el HTML y se
reporta la contradicción. No la resuelvas por tu cuenta.

---

## CONTEXTO

- Producto: delivery, mandados, encomiendas, viajes expresos, transporte, acarreo y
  mudanzas; más marketplace, subastas y SaaS multi-tenant.
- 8 repositorios: base de datos, API, panel administrativo, app web, app cliente, app
  conductor, app negocios y panel de negocios.
- 24 etapas (E00 a E23), una por sesión. Cada etapa tiene tres packs: `B` construcción,
  `H` endurecimiento, `A` auditoría.
- Corpus documental en `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/`: 37 HTML, 12
  referencias (R00 a R11) y 24 etapas.
- Fuente de verdad del modelo de datos: `schema/model.yaml`. El ER, `R03` y
  `docs/openapi.yaml` se generan. Nunca se editan a mano.
- Este archivo no repite reglas: las hereda de `AGENTS.md` por referencia.

---

## OBJETIVO

Arrancar cualquier sesión de trabajo en menos de cinco minutos, con el agente leyendo lo
justo, y garantizar que cada cambio de este archivo quede registrado y se vea en el HTML de
la etapa que gobierna.

---

## ALCANCE

Entra:
- Elegir el pack correcto de la etapa.
- Cargar solo los archivos autorizados de ese pack.
- Registrar cada cambio de este archivo en su bitácora y en el HTML dueño.

No entra:
- Escribir código de negocio.
- Reemplazar `AGENTS.md`, `PROMPT_OPENCODE.md` ni el corpus HTML.
- Resolver contradicciones entre documentos.

---

## PROHIBIDO

- Inventar requisitos, versiones, endpoints o cifras.
- Declarar una tarea terminada sin salida de verificación.
- Editar a mano el HTML de `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/` o los prompts de
  `prompts/`: son salida del generador.
- Renombrar o borrar la tabla `users`.
- Guardar secretos, contraseñas o datos personales en el repositorio o en los logs.
- Cambiar la versión del stack sin decisión escrita.
- Encadenar los tres packs en una sola conversación.

---

## FRONTERAS

- Un pack autoriza archivos concretos. Si un archivo no está en la lista del pack, no lo
  escribas.
- Una etapa por sesión. Una sesión por pack.
- Este archivo solo se cambia con evidencia y con la bitácora al día.

---

## REGLAS

1. Este archivo es el índice de arranque. No copia el contenido de los otros: los enlaza.
2. Un cambio aquí obliga a tres actos en el mismo commit: bitácora, HTML dueño y memoria.
3. El HTML se cambia en su fuente, nunca en la salida. La fuente es `tools/stages_*.py`,
   `tools/reference_*.py` o `tools/stage_common.py`.
4. Si el generador no puede correr sin dañar el corpus, el cambio se detiene y se reporta.
5. Español de Nicaragua, camelCase, PSR-12, Conventional Commits.
6. Sin cambio silencioso: si algo no se pudo reflejar, se escribe en la bitácora como
   pendiente con su motivo.

---

## PASOS

### Protocolo de cambio de este archivo

1. Edita `PROMPT_ARRANQUE.md`.
2. Suma una fila a la bitácora del final: fecha, versión, qué cambió y dónde se reflejó.
3. Busca el HTML dueño en la tabla de propagación y edita su fuente en `tools/`.
4. Regenera:
   ```bash
   python tools/build_docs.py
   node tools/rebuild-corpus-html.js
   ```
5. Verifica:
   ```bash
   python tools/verify_links.py
   python -m pytest tests -q
   ```
6. Actualiza `memory/PROJECT_MEMORY.md` en el mismo commit.
7. Confirma en el resumen qué HTML cambió y cuáles no.

### Tabla de propagación

| Si el cambio trata de | Se refleja en | Fuente que se edita |
|---|---|---|
| Arranque, índice de lectura, protocolo | `E00` | `tools/stages_a.py` |
| Stack y versiones | `E00` | `tools/stages_a.py`, `tools/versiones.py` |
| Mapa de plataformas | `E00` | `tools/stages_a.py` |
| Entornos y secretos | `E00`, `E21` | `tools/stages_a.py`, `tools/stages_g.py` |
| Convenciones de nombres | `R05` | `tools/reference_b.py` |
| Playbook de prompts | `R06` | `tools/reference_r06.py` |
| Ramas y commits | `E21` | `tools/stages_g.py` |
| Marco legal y privacidad | `E22` | `tools/stages_g.py`, `tools/render_stage.py` |
| Estándares de código | Todas las etapas | `tools/stage_common.py` |
| Memoria y bitácora | `R07` | `tools/reference_b.py` |
| Roadmap y orden de etapas | `R09` | `tools/reference_a.py` |
| Paleta e interfaz | `E04`, `E08` | `tools/stages_b.py`, `tools/stages_c.py` |

---

## VERIFICACIÓN

El cambio está bien solo si se cumple todo esto:

- `python tools/build_docs.py` termina sin error y reporta 37 archivos.
- `node tools/rebuild-corpus-html.js` reporta 37 documentos reconstruidos.
- `python tools/verify_links.py` termina con código 0 y sin hallazgos.
- `python -m pytest tests -q` pasa completo.
- El HTML dueño muestra el texto nuevo y ningún otro HTML cambió sin motivo.
- La bitácora de este archivo tiene una fila nueva.

---

## ACEPTACIÓN

- Un agente nuevo llega al pack correcto leyendo solo este archivo y `AGENTS.md`.
- El cambio se ve en el HTML de la etapa dueña.
- La bitácora explica qué cambió, cuándo y dónde.
- No quedó ningún HTML editado a mano.

---

## ENTREGA

Resumen en cinco líneas:
1. Qué cambió en este archivo.
2. Qué etapa y qué fuente se tocó.
3. Qué HTML cambió y cuál no.
4. Salida de la verificación, copiada tal cual.
5. Pendientes, con motivo.

---

## PRESUPUESTO

- Máximo 12 archivos por cambio, contando fuente, HTML regenerado y bitácora.
- Si el cambio exige más, se parte en dos.
- Sin regenerar el corpus completo para cambiar una frase.

---

## PARADA

Detente y pregunta si:
- El cambio contradice `AGENTS.md` o un ADR.
- La regeneración cambia archivos que no corresponden a este cambio.
- Faltan datos que solo el dueño del proyecto tiene.
- El pedido exige romper un contrato de API.

---

## POST-TAREA

Antes de cerrar la sesión:
1. Revisa que la bitácora y `memory/PROJECT_MEMORY.md` digan lo mismo.
2. Revisa que la tabla de propagación siga completa.
3. Anota en la bitácora cualquier regla nueva que haya nacido en la sesión.

---

## ESTADO CONOCIDO DEL GENERADOR

Regenerar es seguro. La fuente y el HTML publicado coinciden, y dos corridas seguidas producen
los mismos 37 archivos (verificado por hash el 2026-12-12). El procedimiento completo es:

```bash
python tools/build_docs.py          # HTML, 72 prompts, 74 artefactos y docs/index.json
node tools/rebuild-corpus-html.js   # aplica el tema claro Builderz
python tools/verify_links.py        # debe salir en 0
python -m pytest tests -q           # 7 pruebas
```

Lo cerrado el 2026-12-12:

| Hallazgo | Cómo quedó | Estado |
|---|---|---|
| Versión del stack | `Laravel 13.45 / PHP 8.5.12` en fuente, `.md`, `memory/` y los 37 HTML | Cerrado |
| Nombres legales de E22 | Ley 787 de Protección de Datos Personales, Ley 822 de Concertación Tributaria, Ley 185 - Código del Trabajo, ya en la fuente | Cerrado |
| ADRs 018–024 solo en el HTML | Están en `tools/reference_a.py`; R04 muestra los 24 | Cerrado |
| Gate legal de R11 solo en el HTML | Es la sección 15 de `tools/reference_r11.py` | Cerrado |
| `docs/index.json` decía 171 endpoints | Reporta 156 únicos y 171 filas declaradas | Cerrado |
| Livewire 3 en varios documentos | `Livewire 4` en todo el corpus | Cerrado |

---

## BITÁCORA DE ESTE ARCHIVO

| Fecha | Versión | Cambio | Reflejado en |
|---|---|---|---|
| 2026-12-12 | 1.0.0 | Nace el prompt de arranque con orden de lectura, protocolo de cambio y tabla de propagación | `E00` (alcance y artefactos) |
| 2026-12-12 | 1.1.0 | El dueño fija `Laravel 13.45 / PHP 8.5.12` para paneles y API. Se alinean `AGENTS.md`, los `.md` de raíz, `memory/` y 14 HTML | `E00`, `E02`–`E07`, `E20`, `R00`, `R04`, `R05`, `R06`, `R10` |
| 2026-12-12 | 1.2.0 | Se cierran los bloqueos: E22 legal, ADRs 018–024, gate legal de R11, Livewire 4 y conteo de endpoints. Regenerar ya es idempotente | Los 37 HTML |
