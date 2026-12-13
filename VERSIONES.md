# VERSIONES.md - Thimpson Express v2.3.2

## Metadatos del proyecto

| Campo | Valor | Fuente |
|-------|-------|--------|
| **Nombre** | Thimpson Express | Documento institucional |
| **Versión** | 2.3.2 | `docs/index.json` |
| **Fecha** | 2026-12-09 | Fecha de auditoría |
| **Stack tecnológico** | Laravel 13.45 + PHP 8.5.12 + Tailwind 4 + Bootstrap 5.3.3 | `tools/versiones.py` |
| **Base de datos** | PostgreSQL 16 + PostGIS (versión 3.3.10 soportada) | `tools/corpus_meta.py` |
| **Extensiones** | postgis, pg_trgm, pgcrypto, uuid-ossp | Verificado en Neon |
| **PostgreSQL local** | Corre como `postgres` superusuario con `rolbypassrls=t` | Auditoria interna |

## Versiones por tecnología

| Tecnología | Versión | Soporte hasta | EOL | Fuente |
|------------|---------|---------------|-----|--------|
| Laravel | 13.45 | 2028-03-17 | — | laravel.com/docs/release |
| PHP | 8.5.12 | 2029-12-31 | 2029-12-31 | php.net/supported-versions |
| Tailwind CSS | 4 | 2029-10-01 | — | tailwindcss.com/docs/version-notice |
| Bootstrap | 5.3.3 | 2027-06-01 | — | getbootstrap.com/docs/5.3 |
| Livewire | 4.4.11 | compatible con Laravel 13 | — | n/a |

## Conteos del corpus

| Conteo | Valor | Referencia |
|--------|-------|------------|
| Etapas (E00-E23) | 24 | `tools/corpus_meta.py` |
| Referencias (R00-R11) | 12 | `tools/corpus_meta.py` |
| Prompts (P-00-P-23) | 72 | `tools/corpus_meta.py` |
| Tablas (schema/model.yaml) | 107 | `schema/model.yaml` |
| Esquemas (model.yaml) | 15 | `schema/model.yaml` |
| ADRs (R04_HTML) | 24 | `R04_ADR_Decisiones.html` |
| Endpoints verificados | 156 | `tools/verify_links.py` |
| Endpoints index.json | 156 | `docs/index.json` (consistente) |

## Puntos de verificación (checkpoints)

| # | Verificación | Estado | Comando |
|---|-------------|--------|---------|
| 1 | `verify_links.py` exit 0 | ✓ | `python tools/verify_links.py` |
| 2 | `test_verify_links.py` 7/7 | ✓ | `python -m pytest tests/test_verify_links.py` |
| 3 | `phpstan --level=8` sin errores | Pendiente | — |
| 4 | `composer audit` sin vulnerabilidades | Pendiente | — |
| 5 | Conteo tablas: 107 (model.yaml vs PROJECT_MEMORY.md) | ✓ | `schema/model.yaml` |
| 6 | Conteo endpoints: 156 (index.json vs verify_links) | ✓ | `docs/index.json` |

## Historial de cambios

| Fecha | Cambio | Commit |
|-------|--------|--------|
| 2026-12-09 | Creación inicial v2.3.2 como línea base | `db7d654` |
| 2026-12-09 | Actualización stack a Laravel 13/PHP 8.5.12 | `eabee28` |
| 2026-12-09 | Creación corpus_meta.py y actualización verify_links.py | `7b0b716` |
| 2026-12-09 | Corrección conteos: 107 tablas, 156 endpoints, 24 ADRs | `7b0b716` |
| 2026-12-12 | Stack único confirmado: Laravel 13.45 / PHP 8.5.12. Livewire 4 en todo el corpus | Sin commit |
| 2026-12-12 | E22 con las leyes correctas, ADRs 018–024 en la fuente, gate legal en R11 §15, regeneración idempotente | Sin commit |

---

*Este archivo es la fuente machine-readable para todas las versiones del proyecto.  
*Validar en: `docs/index.json`, `AGENTS.md`, `INICIO_OPENCODE.md`, `PROMPT_OPENCODE.md`, `R04_HTML`, `tools/versiones.py`