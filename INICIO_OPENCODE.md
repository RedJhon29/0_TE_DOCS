# Guía de inicio para OpenCode — Thimpson Express

> Documento operativo para el agente/entorno OpenCode en otra computadora.
> Origen: corpus `G:\Mi unidad\0_THIMPSON_EXPRESS_DOCUMENTACION\` (v2.3.2).
> Objetivo: iniciar el desarrollo real con **E00 (gobierno) + un slice vertical ejecutable** que valide el stack completo, sin recrear repositorios ni romper lo existente.

---

## 1. Resumen ejecutivo

El corpus documental (24 etapas, 12 referencias, 107 tablas, 156 endpoints, 72 prompts) está **consistente internamente** y pasa el verificador (`tools/verify_links.py` → 0 hallazgos). Sin embargo, **no hay código ejecutable**: no existe repositorio Laravel, migración, CI ni entorno. Por lo tanto, el primer paso real **no** es "implementar 23 etapas", sino:

1. Ejecutar **E00** (gobierno, ADRs, entornos, linters).
2. Levantar el **repositorio API (Laravel 13.45)** con PostgreSQL 16 + PostGIS y Redis.
3. Construir un **slice vertical mínimo** end-to-end: auth Sanctum + `usuarios` + un endpoint de órdenes (mock) + prueba PHPUnit + prueba E2E + CI.
4. Validar multi-tenancy (RLS) con una prueba de aislamiento.
5. Revisar visualmente el corpus y corregir lo que falle.
6. Obtener firma del CEO sobre R01/R02/R03 (al menos E00–E03).

---

## 2. Reglas permanentes (ACTUALIZADAS — v2.3.2)

### 2.1 Stack decidido (no negociable sin ADR)
- Backend: Laravel 13.45, PHP 8.5.12 (parcheado contra php2shell y con actualizaciones de seguridad vigentes), PostgreSQL 16 + PostGIS, Redis 7, Laravel Reverb, Horizon.
- PHP debe estar parcheado contra php2shell; Laravel debe ser compatible con esa versión de PHP; el resto del stack debe estar actualizado y compatible. OpenCode debe orquestar los agentes, skills y plugins ya instalados en la otra PC de forma inteligente y eficiente.
- Web pública: Blade + Livewire 4 + Alpine + Tailwind (SSR, SEO real).
- Móvil: React Native + Expo.
- Canales: WhatsApp Cloud API de Meta.
- Moneda: NIO en centavos (bigint).
- Zona horaria: almacenamiento UTC, presentación America/Managua.

### 2.2 Convención de idioma (CAMBIO v2.3.2)
- **Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en español de Nicaragua**, con notación **camelCase** (PascalCase para clases).
- La interfaz y la documentación también en español de Nicaragua.
- **Idioma de la base:** tablas, columnas de dominio, enums y valores en español. Solo quedan en inglés las columnas base (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`). Dinero con sufijo `_centavos`.
- Ejemplo: `riders` → `conductores`; `orders` → `pedidos`; `users` → `usuarios`.

### 2.3 Prohibiciones
- No microservicios sin ADR que demuestre el cuello de botella.
- No SQL crudo sin bindings.
- No secretos en el repositorio ni en logs.
- No datos personales en logs.
- No romper un contrato de API existente (crear `/api/v2`).
- No declarar una tarea terminada sin evidencia de verificación.
- No editar un ADR en silencio: se escribe uno nuevo que lo deroga.
- No recrear repositorios ni directorios que ya existen.

### 2.4 Multi-tenancy y datos
- Monolito modular. Multi-tenancy con `tenant_id` + RLS.
- Una sola API (`/api/v1`) para todas las plataformas.
- No renombrar/eliminar la tabla `users` existente; migración aditiva con `usuario_heredado_id`.
- Seguir la convención de nombres de tablas/campos (R05/R03).

### 2.5 Mapas y tiempo real
- Un solo mapa operativo por vista; solo posición de riders/conductores, órdenes activas, ofertas y alertas en tiempo real.
- Posición del conductor solo se comparte con el cliente mientras la orden está activa.

---

## 3. Base de datos existente (NO reemplazar)

- **URL:** `postgresql://postgres@127.0.0.1:5432/thimpsonexpress?sslmode=disable`
- Contiene al menos la tabla `usuarios` (y posiblemente otras). **Validar y complementar**, no reemplazar.
- Acciones requeridas:
  1. Conectarse y listar tablas/esquemas existentes (`\dt`, `information_schema`).
  2. Verificar columnas, tipos y constraints de `usuarios`.
  3. Crear migración Laravel aditiva que registre la tabla existente (`usuario_heredado_id`) y agregue columnas faltantes sin romper datos.
  4. No ejecutar `DROP` ni `TRUNCATE` sobre tablas existentes.

---

## 4. Directorios existentes (NO recrear — validar y complementar)

| Directorio | Rol | Acción |
|---|---|---|
| `C:\SERVIDOR\Apache24\htdocs\0_TE_DOCS\` | Corpus documental (este repo) | Fuente de verdad; no recrear. |
| `C:\SERVIDOR\Apache24\htdocs\1-ThimpsonExpressDB\` | Base de datos | Migraciones, seeds, RLS. Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\2-ThimpsonExpressAPI\` | API REST + Gateway | Contratos `/api/v1`. Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\3-ThimpsonExpressPanelAdministrativo\` | Panel admin (repo clonado) | Validar estructura, dependencias, colores, UI. Mantener interfaz existente. |
| `C:\SERVIDOR\Apache24\htdocs\4-ThimpsonExpressAppWeb\` | App web pública (repo clonado) | Validar estructura, dependencias, colores, UI. Mantener interfaz existente. |
| `C:\SERVIDOR\Apache24\htdocs\5-ThimpsonExpressAppCliente\` | App cliente (React Native) | Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\6-ThimpsonExpressAppConductor\` | App conductor (React Native) | Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\7-ThimpsonExpressAppNegocios\` | App negocios (React Native) | Validar y complementar. |
| `C:\SERVIDOR\Apache24\htdocs\8-ThimpsonExpressPanelNegocios\` | Panel de negocios (NUEVO, Laravel) | Construir con plantilla `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\AdminLTE\`. |
| `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\` | Plantillas de referencia (NO es repo) | Fuente de estilos, estructuras, paletas, tipografías. AdminLTE en `Plantillas_Referencia\AdminLTE\`. |

### 4.1 Restricciones de UI/UX (OBLIGATORIAS)
- Mantener el aspecto profesional existente en panel administrativo y app web.
- **Esquinas cuadradas (no redondeadas)** en componentes, tarjetas, botones y modales.
- Conservar los **colores ya definidos** en esos directorios (no redefinir paleta).
- Excelente UI/UX: jerarquía visual clara, espaciado consistente, accesibilidad básica (contraste, foco visible).
- Panel de negocios: plantilla AdminLTE de `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\AdminLTE\` como base, adaptada a la paleta y a esquinas cuadradas.

---

## 5. Procedimiento para OpenCode — Paso a paso

### Fase 0 — Preparación (sin código)
1. Leer `AGENTS.md`, `memory/PROJECT_MEMORY.md`, `memory/DECISIONS_LOG.md`, `memory/OPEN_QUESTIONS.md`.
2. Leer el prompt `prompts/E00/P-00-B.md` (desde `## ROL`).
3. Verificar que `tools/verify_links.py` pasa (0 hallazgos) en el corpus local.
4. Confirmar acceso a la BD: `psql "postgresql://postgres@127.0.0.1:5432/thimpsonexpress?sslmode=disable" -c "\dt"`.

### Fase 1 — E00 (gobierno)
Archivos autorizados (máximo 8 nuevos, sin código de negocio):
- `docs/00-gobierno/arquitectura.md`
- `docs/00-gobierno/mapa-plataformas.md`
- `docs/00-gobierno/entornos.md`
- `docs/00-gobierno/git.md`
- `docs/00-gobierno/glosario.md`
- `docs/00-gobierno/adr/` (ADR-001 monolito modular, ADR-002 multi-tenancy)
- `.editorconfig`
- `phpstan.neon`
- `.github/pull_request_template.md`

Verificación obligatoria:
- Todos los archivos creados existen y son legibles.
- `phpstan analyse --level=8` sin errores en el esqueleto.
- La matriz de entornos cubre el 100% de las variables usadas en `.env.example`.

### Fase 2 — Repositorio API (Laravel 13.45)
1. Crear el repo API (si no existe) con `composer create-project laravel/laravel` en la ruta autorizada.
2. Configurar `.env` con la BD existente (`DB_HOST=127.0.0.1`, `DB_DATABASE=thimpsonexpress`, etc.).
3. Levantar PostgreSQL 16 + PostGIS y Redis 7 (Docker o local).
4. Crear migración aditiva para `usuarios` (legacy) y las tablas core mínimas en **español**.
5. Configurar PHPStan nivel 8, Laravel Pint, y un workflow de CI.

### Fase 3 — Slice vertical mínimo
1. Auth Sanctum (login/logout/token).
2. Endpoint `/api/v1/pedidos` (mock, con Idempotency-Key).
3. Prueba PHPUnit para el endpoint y para RLS (aislamiento entre tenants).
4. Prueba E2E (Playwright) del flujo básico.
5. CI en GitHub Actions: lint + tests + phpstan.

### Fase 4 — Validación y cierre
1. Revisión visual del corpus (navegador) y corrección de diagramas Mermaid rotos.
2. Actualizar `memory/PROJECT_MEMORY.md` y bitácora de etapa.
3. Si el alcance cambió, actualizar `R01_Matriz_Trazabilidad.html` (regenerar corpus).

---

## 6. Convención de nombres (tablas y código en español)

| Inglés (legacy) | Español (nuevo) | Notas |
|---|---|---|
| users / usuarios | usuarios | Tabla existente, no renombrar |
| riders | conductores | Nueva tabla en español |
| orders | pedidos | Nueva tabla en español |
| products | productos | Nueva tabla en español |
| businesses | negocios | Nueva tabla en español |
| carts | carritos | Nueva tabla en español |
| payments | pagos | Nueva tabla en español |
| invoices | facturas | Nueva tabla en español |
| subscriptions | suscripciones | Nueva tabla en español |

Regla: **toda tabla/columna/variable/función/método/clase nueva en español**, camelCase. Clases en PascalCase. Tablas en snake_case plural.

---

## 7. Verificación mínima antes de declarar "listo"

```bash
# Corpus documental
PYTHONIOENCODING=utf-8 python tools/verify_links.py   # debe dar 0 hallazgos
python -m unittest tests.test_verify_links -v          # debe dar OK (7/7)

# Código (cuando exista)
phpstan analyse --level=8
vendor/bin/pint --test
php artisan test
```

---

## 8. Condiciones de parada

- Detente y reporta si un archivo requerido no existe, no compila o su contrato contradice el documento.
- Detente si el cambio exige tocar más de 3 módulos o más de 12 archivos: el diseño está mal, propón el plan y espera.
- Detente si una prueba falla por una causa fuera del alcance: no la comentes ni la saltes, reporta el fallo.
- No inventes requisitos: registra la duda como pregunta abierta y aplica el supuesto más conservador.
- No recrees repositorios ni directorios existentes.

---

## 9. Checklist final para OpenCode

- [ ] E00 completado con evidencia (archivos + phpstan).
- [ ] BD existente validada y complementada (sin DROP/TRUNCATE).
- [ ] Repositorio API Laravel 13.45 levantado con CI.
- [ ] Slice vertical ejecutable (auth + pedido + prueba + E2E).
- [ ] RLS validado con prueba de aislamiento.
- [ ] Directorios existentes validados sin recrearlos.
- [ ] UI mantiene colores, esquinas cuadradas, aspecto profesional.
- [ ] Panel de negocios base AdminLTE 3.2.0.
- [ ] `memory/PROJECT_MEMORY.md` y bitácora actualizados.
- [ ] Verificador del corpus sigue pasando (0 hallazgos).

---

## 10. Nota de honestidad

El corpus es un **plano**, no el **edificio**. "0 hallazgos" en `verify_links.py` prueba consistencia estructural, no calidad semántica ni implementabilidad. El verdadero inicio del proyecto se mide cuando el slice vertical ejecutable pasa en CI. Hasta entonces, toda etapa de código es prematura.
