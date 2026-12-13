# Mapa de Plataformas del Ecosistema Thimpson Express

## Descripción General
Vista general de los 8 repositorios que conforman el ecosistema Servicio Express Thimpson, sus plataformas asociadas y funciones principales.

## Plataformas y Repositorios

| # | Plataforma | Repositorio | Usuario Principal | Función |
|---|------------|-------------|-------------------|---------|
| P1 | Base de Datos | 1-ThimpsonExpressDB | Motor interno | Fuente única de verdad relacional |
| P2 | API REST + Gateway | 2-ThimpsonExpressAPI | Todas las plataformas | Contratos, reglas y seguridad |
| P3 | Panel Administrativo | 3-ThimpsonExpressPanelAdministrativo | Cuerpo administrativo / CEO | Control total del ecosistema |
| P4 | App Web Pública | 4-ThimpsonExpressAppWeb | Público, negocios, postores | Servicios, marketplace, subastas, CMS |
| P5 | App Cliente | 5-ThimpsonExpressAppCliente | Cliente final | Misma oferta que la web, en móvil |
| P6 | App Conductor | 6-ThimpsonExpressAppConductor | Riders y socios conductores | Carga de trabajo y ganancias |
| P7 | App Negocios | 7-ThimpsonExpressAppNegocios | Negocios afiliados | Gestión móvil del negocio |
| P8 | Panel de Negocios | 8-ThimpsonExpressPanelNegocios | Negocios afiliados | Catálogo, stock y plan |

## Flujos entre Plataformas
- **Solicitud**: Cliente (P4/P5) → API (P2) → Base de Datos (P1)
- **Despacho**: Panel Admin (P3) → API (P2) → Base de Datos (P1) → Conductores (P6)
- **Negocios**: Panel Negocios (P8) → API (P2) → Base de Datos (P1)
- **Web Pública**: P4 → API (P2) → Base de Datos (P1)

## Convención de API
- Una sola API (`/api/v1`) para todas las plataformas.
- Endpoints versionados y con contrato estable.
- RLS (Row Level Security) por `tenant_id` en todas las tablas.

## Estándar de Datos
- Tablas en español snake_case (nuevas).
- Dinero: `{concepto}_centavos` bigint.
- Estados: enum nativo PG snake_case.
- Fechas: timestamptz (UTC en almacenamiento).
- Geo: `geom geography(Point,4326)` + GiST.
- Auditoría: `creado_por`, `updated_by` (uuid).