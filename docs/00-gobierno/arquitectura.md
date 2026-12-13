# Arquitectura del Ecosistema Thimpson Express

## Propósito
Documentar la arquitectura general del ecosistema Servicio Express Thimpson, definiendo las capas, módulos y convenciones que rigen todo el sistema.

## Pila Tecnológica
- **Backend**: Laravel 13.45 + PHP 8.5.12
- **Base de Datos**: PostgreSQL 16 + PostGIS
- **Caché y Colas**: Redis 7 + Horizon
- **Tiempo Real**: Laravel Reverb (WebSocket)
- **Web Pública**: Blade + Livewire 4 + Alpine.js + Tailwind CSS 4
- **Móvil**: React Native + Expo
- **Canales**: WhatsApp Cloud API de Meta
- **Moneda**: NIO en centavos (bigint)
- **Zona Horaria**: Almacenamiento UTC, presentación America/Managua

## Convenciones Generales
- Código, base de datos, tablas, columnas, variables, funciones, métodos y clases en español de Nicaragua, con notación camelCase (PascalCase para clases).
- Interfaz y documentación también en español de Nicaragua.
- Excepción: nombres ya publicados en `schema/model.yaml` y en el corpus v2.3.1 permanecen en inglés hasta migración aditiva (expand/contract).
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