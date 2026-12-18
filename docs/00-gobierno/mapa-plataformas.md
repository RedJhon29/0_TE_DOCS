# Mapa de plataformas — Thimpson Express

> Documento de gobierno · E00 · v2.5.0 · 2026-12-17

## Propósito
Definir las 8 plataformas del ecosistema, su repositorio, usuario principal, responsabilidad y contratos de entrada/salida. Una plataforma no lee ni escribe datos de otra por fuera de la API.

## Mapa oficial

| # | Plataforma | Repositorio (ruta local) | Usuario principal | Responsabilidad | Entrada (contrato) | Salida (contrato) |
|---|---|---|---|---|---|---|
| P1 | Base de datos | `C:\SERVIDOR\Apache24\htdocs\1-ThimpsonExpressDB\` | Motor interno / backend | Fuente única de verdad relacional; esquemas, migraciones, RLS, PostGIS. | Migraciones/SQL versionados (solo por proceso controlado). | Datos consistentes a P2; nunca acceso directo desde P3–P8. |
| P2 | API REST + Gateway | `C:\SERVIDOR\Apache24\htdocs\2-ThimpsonExpressAPI\` | Todas las plataformas | Contratos `/api/v1`, reglas de negocio, auth, seguridad perimetral, orquestación. | Requests autenticados de P3–P8 (JSON/HTTPS, Sanctum/JWT según contrato). | Responses JSON versionadas; eventos/jobs; lecturas/escrituras a P1. |
| P3 | Panel Administrativo | `C:\SERVIDOR\Apache24\htdocs\3-ThimpsonExpressPanelAdministrativo\` | Cuerpo administrativo / CEO | Control total del ecosistema: operación, despacho, geolocalización, catálogos, configuración. | UI interna; consume `/api/v1` (P2). | Comandos/consultas a P2; notificaciones operativas. |
| P4 | App Web Pública | `C:\SERVIDOR\Apache24\htdocs\4-ThimpsonExpressAppWeb\` | Público, clientes, negocios, postores | Servicios, marketplace, subastas, CMS, solicitud y seguimiento; chat web. | Navegador público; consume `/api/v1` (P2). | Solicitudes/pagos/consultas a P2; contenido SSR/SEO. |
| P5 | App Cliente | `C:\SERVIDOR\Apache24\htdocs\5-ThimpsonExpressAppCliente\` | Cliente final | Paridad móvil de servicios, pedidos, seguimiento y notificaciones. | App móvil; consume `/api/v1` (P2). | Solicitudes/seguimiento a P2. |
| P6 | App Conductor | `C:\SERVIDOR\Apache24\htdocs\6-ThimpsonExpressAppConductor\` | Riders y socios conductores | Carga de trabajo, aceptación, navegación, evidencia, ganancias. | App móvil; consume `/api/v1` (P2); GPS del dispositivo. | Estado de orden, ubicación en tiempo real (solo orden activa), evidencias a P2. |
| P7 | App Negocios | `C:\SERVIDOR\Apache24\htdocs\7-ThimpsonExpressAppNegocios\` | Negocios afiliados | Gestión móvil del negocio: catálogo, stock, pedidos, plan. | App móvil; consume `/api/v1` (P2). | Gestión de catálogo/pedidos a P2. |
| P8 | Panel de Negocios | `C:\SERVIDOR\Apache24\htdocs\8-ThimpsonExpressPanelNegocios\` | Negocios afiliados | Backoffice web del negocio: catálogo, stock, promociones, reportes, plan. | UI web; consume `/api/v1` (P2). | Gestión de catálogo/operación a P2. |

## Reglas de frontera
- **Única puerta de datos:** P3–P8 solo hablan con P1 a través de P2 (`/api/v1`). Prohibido acceso directo a BD desde clientes.
- **Dueño de datos:** cada módulo (R11) es dueño de sus tablas; otros módulos leen por contrato/evento.
- **Multi-tenancy:** todo dato de negocio lleva `tenant_id` (sucursal departamental, ADR-025) y RLS en P1.
- **Tiempo real:** posición de conductor solo durante orden activa; un solo mapa operativo por vista (AGENTS.md).
- **Canales externos:** WhatsApp Cloud API y mapas entran por adaptadores en P2; credenciales solo en entorno.

## Dependencias de arranque
P1 → P2 → (P3/P4/P8) → (P5/P6/P7) → canales/automatización. Ninguna plataforma se considera lista sin contrato API y verificación.
