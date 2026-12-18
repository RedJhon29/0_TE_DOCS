# Glosario operativo — Thimpson Express

> Documento de gobierno · E00 · v2.5.0 · 2026-12-17 (alineado a R05 y ADR-028)

## Propósito
Definir términos de negocio/técnicos y su mapeo canónico para evitar ambigüedad entre código, BD, API y UI.

## Términos de negocio

| Término | Definición | Mapeo canónico (código/BD) |
|---|---|---|
| Sucursal | Unidad operativa por cabecera departamental; es el inquilino/tenant. | `core.inquilinos` (tenant), `tenant_id` |
| Tenant | Aislamiento lógico de datos por sucursal. | `tenant_id` + RLS (ADR-002/025) |
| Usuario | Persona con cuenta (cliente, admin, conductor, negocio, etc.). | `core.usuarios` |
| Colaborador | Usuario interno de operación/administración. | `core.usuarios` + rol en `core.asignaciones_rol` |
| Conductor (rider) | Quien realiza entregas/viajes. | `fleet.conductores` (perfil) + `core.usuarios` |
| Socio conductor | Conductor independiente asociado a la plataforma. | `fleet.conductores` con tipo socio (dominio) |
| Negocio afiliado | Comercio afiliado a una sucursal; catálogo visible nacionalmente. | `negocios` (módulo Business) |
| Servicio | Tipo de servicio ofrecido (mandado, delivery, encomienda, viaje, etc.). | `catalog.servicios` |
| Solicitud de servicio / pedido | Solicitud creada por un cliente; puede asociar un servicio. | `orders.pedidos` (+ `servicio_id` opcional) |
| Parada | Punto de recogida/entrega dentro de un pedido. | `orders.paradas_pedido` |
| Oferta de despacho | Oferta de una orden a un conductor. | `orders.ofertas_despacho` |
| Cotización manual | Precio definido por CEO para viaje expreso/transporte/acarreo/mudanza. | flujo en `orders`/`billing` según contrato |

## Convenciones de nombres (resumen)
- Código/BD/variables/funciones/clases en **español de Nicaragua**, `camelCase` (clases `PascalCase`).
- Tablas en plural `snake_case`; columnas en `snake_case`.
- En inglés solo columnas base: `id`, `uuid`, `tenant_id`, `created_at`, `updated_at`, `deleted_at` y técnicos (`slug`, `sku`, `geom`, `token`, `wa_id`).
- Dinero: `{concepto}_centavos` (`bigint`). Tiempo: sufijo `_at` (`timestamptz`, UTC).
- Estados: enum nativo PG en `snake_case`.

## Términos técnicos
- **RLS (Row Level Security):** políticas de aislamiento por fila en PostgreSQL.
- **PostGIS:** extensión geoespacial (ubicaciones/ruteo).
- **Idempotency-Key:** clave para evitar duplicados en operaciones sensibles.
- **Outbox:** patrón para publicar eventos de forma confiable.
- **Feature flag:** interruptor para desplegar apagado.
- **Expand/contract:** migración aditiva en dos pasos para no romper compatibilidad.
- **ADR:** registro de decisión arquitectónica (inmutable; se deroga con otro ADR).
- **DoR/DoD:** Definition of Ready / Definition of Done (R11 §12).

## Fuentes
- `AGENTS.md` (reglas permanentes) · `R05_Glosario_Convenciones.html` · `schema/model.yaml` · ADR-025/026/028.
