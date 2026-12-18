# Arquitectura del Ecosistema Thimpson Express

> Documento de gobierno · v2.5.0 · 2026-12-17
> Fuente única del modelo de datos: `schema/model.yaml`.

## Propósito
Documentar la arquitectura general del ecosistema Servicio Express Thimpson, definiendo las capas, módulos y convenciones que rigen todo el sistema.

## Naturaleza del ecosistema
- **SaaS multi-tenant** con módulo de marketplace y subastas; no es IaaS ni BaaS.
- **Operación inicial**: Ocotal, Nueva Segovia, Nicaragua.
- **Expansión gradual (ADR-026)**: Ocotal → resto de municipios de Nueva Segovia → Somoto y Madriz → todos los municipios de Madriz → departamentos del centro y el Pacífico → Managua.
- **Tenant = sucursal departamental (ADR-025)**: cada sucursal es un inquilino con su equipo, inventario y operación. Un negocio afiliado pertenece a la sucursal de su municipio, pero su catálogo se ve en todo el país.

## Pila Tecnológica
- **Backend**: Laravel 13.45 + PHP 8.5.12 (parcheado contra php2shell y con parches de seguridad vigentes)
- **Base de Datos**: PostgreSQL 18.3 + PostGIS 3.7.0 (ADR-030) (base `thimpsonexpress`)
- **Caché y Colas**: Redis 7 + Horizon
- **Tiempo Real**: Laravel Reverb (WebSocket)
- **Web Pública**: Blade + Livewire 4 + Alpine.js + Tailwind CSS 4 (SSR, SEO real)
- **Móvil**: React Native + Expo
- **Canales**: WhatsApp Cloud API de Meta
- **Moneda**: NIO en centavos (bigint)
- **Zona Horaria**: almacenamiento UTC, presentación America/Managua
- **Plantillas de referencia**: `C:\SERVIDOR\Apache24\htdocs\Plantillas_Referencia\`
  - Panel administrativo y panel de negocios: `Plantillas_Referencia\AdminLTE\`
  - Web pública: `Plantillas_Referencia\AppWeb_Publica_Servicio_Express_Thimpson_Plantilla_Base_Referencia\`

## Directorios de construcción
| Proyecto | Directorio |
|---|---|
| Corpus documental | `C:\SERVIDOR\Apache24\htdocs\0_TE_DOCS\` |
| Base de datos | `C:\SERVIDOR\Apache24\htdocs\1-ThimpsonExpressDB\` |
| API REST | `C:\SERVIDOR\Apache24\htdocs\2-ThimpsonExpressAPI\` |
| Panel administrativo | `C:\SERVIDOR\Apache24\htdocs\3-ThimpsonExpressPanelAdministrativo\` |
| App Web pública | `C:\SERVIDOR\Apache24\htdocs\4-ThimpsonExpressAppWeb\` |
| App Cliente | `C:\SERVIDOR\Apache24\htdocs\5-ThimpsonExpressAppCliente\` |
| App Conductor | `C:\SERVIDOR\Apache24\htdocs\6-ThimpsonExpressAppConductor\` |
| App Negocios | `C:\SERVIDOR\Apache24\htdocs\7-ThimpsonExpressAppNegocios\` |
| Panel de Negocios | `C:\SERVIDOR\Apache24\htdocs\8-ThimpsonExpressPanelNegocios\` |

## Convenciones Generales
- Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en español de Nicaragua, con notación camelCase (PascalCase para clases).
- Interfaz y documentación también en español de Nicaragua.
- Solo quedan en inglés las columnas base del framework (`id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at`) y los identificadores técnicos sin traducción útil.
- Tablas en plural y `snake_case`; dinero con sufijo `_centavos`; tiempo con sufijo `_at`.
- Conventional Commits. Ramas cortas desde `main`.
- PSR-12 + Laravel Pint + PHPStan nivel 8/9.
- Monolito modular. Multi-tenancy con `tenant_id` + RLS.
- Una sola API (`/api/v1`) para todas las plataformas.

## Módulos Canónicos
Identity, Business, Catalog, Orders, Dispatch, Fleet, Auction, CMS, Chat, Billing, Notifications, Ops.

## Arquitectura Modular (obligatoria, ver R11_Blueprint_Ingenieria_Extensibilidad.html)
- Cada módulo vive en `app/Modules/<Dominio>/` con cuatro capas: `Domain/`, `Application/`, `Infrastructure/`, `Presentation/`.
- Dependencia en una sola dirección: Presentation → Application → Domain ← Infrastructure.
- Prohibido que `Domain` importe Laravel, Eloquent, HTTP, UI o el mapa.
- Un módulo es dueño de sus tablas y su esquema: solo él escribe; los demás leen por contrato o evento.
- Nombres de módulos, features y tablas son idénticos en API, web, móvil y base de datos.

## Extensibilidad y Evolución
- Lo nuevo se agrega por **registro + interfaz** (`config/extensions.php`), nunca con `if`/`switch` de tipo dentro del núcleo.
- Cambios de API, esquema y eventos son **aditivos**. Romper exige `/api/v2`, migración expand/contract en dos despliegues y periodo de coexistencia (mínimo 90 días para API).
- Lo incompleto se despliega **apagado** con feature flag; nunca en rama eterna.
- Si una tarea exige tocar más de 3 módulos o 12 archivos, el diseño está mal: se replantea antes de escribir código.

## Prompts para OpenCode
- Todo prompt lleva 14 bloques: ROL, BASE DE LECTURA, CONTEXTO, OBJETIVO, ALCANCE, PROHIBIDO, FRONTERAS, REGLAS, PASOS, VERIFICACIÓN, ACEPTACIÓN, ENTREGA, PRESUPUESTO, PARADA + POST-TAREA.
- Un prompt sin archivos autorizados y sin verificación no se envía.

## Prohibiciones
- No microservicios sin ADR que demuestre el cuello de botella.
- No SQL crudo sin bindings.
- No secretos en el repositorio ni en logs.
- No datos personales en logs.
- No romper un contrato de API existente (crear `/api/v2`).
- No declarar una tarea terminada sin evidencia de verificación.
- No editar un ADR en silencio: se escribe uno nuevo que lo deroga.

## Memoria
- Actualizar `memory/PROJECT_MEMORY.md` en el mismo commit que el código.
- Bitácora de la etapa en el mismo commit.
- Toda funcionalidad nueva cumple el Definition of Ready y el Definition of Done de `R11` §12.

## Economía de Tokens
- Una etapa por sesión. Contexto por referencia, nunca pegado.
- Prompts con archivos autorizados, pasos, verificación y criterios de aceptación.

## Mapas y Tiempo Real
- Un solo mapa operativo por vista; solo posición de riders, órdenes activas, ofertas y alertas en tiempo real.
- Posición del rider solo se comparte con el cliente mientras la orden está activa.

## Servicios y precios base (Ocotal)
| Servicio | Precio base |
|---|---|
| Mandado | C$ 40 por parada (+ costo de lo enviado) |
| Delivery | C$ 40 por parada (+ costo de lo enviado) |
| Encomienda | C$ 40 por parada (+ costo de lo enviado) |
| Viaje expreso, transporte, acarreo y mudanza | Precio definido manualmente por el CEO en el panel administrativo |

## Contacto público
- Número Claro: +505 8415 9112
- Número Tigo: +505 8593 2295
