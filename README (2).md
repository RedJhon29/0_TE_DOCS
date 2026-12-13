# Servicio Express Thimpson — Corpus documental

Documentación oficial del ecosistema **Servicio Express Thimpson**: una plataforma
logística multi-tenant con marketplace, subastas, delivery, mandados, encomiendas,
viajes exprés, transporte, acarreo y mudanza. La operación inicial es en Ocotal,
Nueva Segovia, Nicaragua.

Este repositorio contiene **solo documentación y herramientas de generación**.
Todavía no hay código de aplicación: el desarrollo arranca con la etapa E00.

- Versión del corpus: **v2.3.2**
- Moneda: NIO en centavos (bigint)
- Zona horaria: almacenamiento UTC, presentación `America/Managua`

## Qué contiene

| Ruta | Contenido |
|---|---|
| `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/` | Corpus completo en HTML: 24 etapas (E00–E23), 12 documentos de referencia (R00–R11) e índice. |
| `prompts/` | 72 prompts listos para OpenCode (24 etapas × 3 packs: construcción, endurecimiento, auditoría). |
| `adr/` | Registro de decisiones de arquitectura (ADR-001 a ADR-031). |
| `schema/model.yaml` | Fuente única del modelo de datos (107 tablas). |
| `docs/` | `openapi.yaml`, `index.json` y documentos de gobierno. |
| `memory/` | Memoria durable del proyecto: estado, decisiones, lecciones y preguntas abiertas. |
| `tools/` | Generador del corpus, sistema de diseño y verificador. |
| `tests/` | Pruebas del verificador. |
| `reportes/` | Reportes de auditoría del corpus. |
| `AGENTS.md` | Reglas permanentes para agentes de código. |
| `PROMPT_ARRANQUE.md` | Prompt de arranque: orden de lectura, protocolo de cambio y bitácora. |

## Cómo usar el corpus

1. Lee `PROMPT_ARRANQUE.md`: es la puerta de entrada y fija el orden de lectura.
2. Lee `AGENTS.md` para las reglas permanentes.
3. Abre `ARCHIVOS_BASE_HTML_PARA_THIMPSON_EXPRESS/index.html` en el navegador.
4. Lee `R00_Mapa_Mental_Ecosistema.html` para la vista de conjunto.
5. Lee `R11_Blueprint_Ingenieria_Extensibilidad.html` para la base técnica.
6. Lee `R06_Playbook_Prompts.html` antes de pedirle trabajo a OpenCode.
7. Lee `memory/PROJECT_MEMORY.md` para el estado actual.

Los diagramas son texto Mermaid o ASCII. No hay imágenes ni placeholders.

## Cómo verificar

```bash
python tools/verify_links.py
python -m pytest tests/test_verify_links.py
```

El verificador revisa estructura, contratos de API, modelo de datos, trazabilidad,
prompts e índices. Sale con código 1 si encuentra un hallazgo.

## Cómo regenerar

El corpus se genera desde `tools/`:

```bash
python tools/build_docs.py
```

Después de generar, aplica el tema claro publicado:

```bash
node tools/rebuild-corpus-html.js
```

`build_docs.py` todavía escribe el tema oscuro anterior; el tema claro lo aplica ese
script sobre los HTML ya generados. Dos corridas seguidas dan el mismo resultado.
El stack es `Laravel 13.45 / PHP 8.5.12` y todo el corpus coincide con esa versión.
- Los nombres de módulos, features y tablas deben ser iguales en API, web, móvil y
  base de datos.

## Requisitos

- Python 3.11 o superior, con `pyyaml` y `pytest`.
- Node.js 18 o superior, solo para `tools/rebuild-corpus-html.js`.

## Reglas del proyecto

Las reglas permanentes (stack, convenciones de nombres en español de Nicaragua,
prohibiciones y Definition of Done) están en `AGENTS.md`.

## Nota sobre respaldos

Los originales históricos (documento maestro `.docx`, boceto de base de datos
`.vsdx` y la versión 1 del corpus en `.zip`) no forman parte de este repositorio.
Se conservan fuera de él, en la carpeta hermana `../_archivo_THIMPSON_EXPRESS/`,
porque el corpus HTML y `schema/model.yaml` son la fuente vigente.
