# Registro de decisiones — Thimpson Express

| Fecha | Decisión | Autor | ADR | Motivo |
|---|---|---|---|---|
| 2026-12-05 | Monolito modular | Arquitecto | ADR-001 | Complejidad operativa prematura evitada |
| 2026-12-05 | Multi-tenancy con tenant_id + RLS | Arquitecto | ADR-002 | Aislamiento real con una sola base |
| 2026-12-05 | Una sola API para todas las plataformas | Arquitecto | ADR-003 | Un contrato, un lugar para las reglas |
| 2026-12-05 | Laravel 13.45 + PHP 8.5.12 | Arquitecto | ADR-004 | Experiencia del equipo y madurez |
| 2026-12-05 | PostgreSQL 16 + PostGIS | Arquitecto | ADR-005 | Integridad y geoespacial (versión derogada por ADR-030) |
| 2026-12-18 | PostgreSQL 18.3 + PostGIS 3.7.0 | Dueño | ADR-030 | Alinear el corpus con el stack ejecutado en E01 |
| 2026-12-05 | React Native + Expo | Arquitecto | ADR-006 | Un código, builds con EAS |
| 2026-12-05 | WhatsApp Cloud API de Meta | Arquitecto | ADR-007 | Canal oficial, sin intermediario |
| 2026-12-05 | Laravel Reverb | Arquitecto | ADR-008 | Control total, costo fijo |
| 2026-12-05 | Horizon + Redis | Arquitecto | ADR-009 | Integración nativa |
| 2026-12-05 | Moneda en centavos (bigint) | Arquitecto | ADR-010 | Cero errores de redondeo |
| 2026-12-05 | SSR para la web pública | Arquitecto | ADR-011 | SEO real |
| 2026-12-05 | Subastas sin anti-sniping en v1 | Arquitecto | ADR-012 | Validar con datos del piloto |
| 2026-12-06 | PHP 8.5.12 + Laravel 13.45 sintaxis moderna | Arquitecto | ADR-013 | Código tipado y seguro |
| 2026-12-06 | Un solo mapa operativo, actividades en vivo acotadas | Arquitecto | ADR-014 | Costo y batería controlados |
| 2026-12-06 | Asignación por IA con restricciones duras | Arquitecto | ADR-015 | Seguridad operativa no negociable |
| 2026-12-06 | Compatibilidad aditiva con tabla users existente | Arquitecto | ADR-016 | No romper base en producción |
| 2026-12-06 | Web pública SSR (Blade/Livewire) por SEO | Arquitecto | ADR-017 | Gama media/baja en Nicaragua |
| 2026-12-08 | Arquitectura de 4 capas por módulo (Domain/Application/Infrastructure/Presentation) | Arquitecto | ADR-018 | Permite crecer por adición y cambiar infraestructura sin tocar reglas |
| 2026-12-08 | Extensibilidad por registro + interfaz, sin switch en el núcleo | Arquitecto | ADR-019 | Nuevos tipos, canales y pasarelas sin reescribir el dominio |
| 2026-12-08 | Evolución aditiva: expand/contract, eventos versionados y feature flags | Arquitecto | ADR-020 | Cero rupturas silenciosas después de la v1 |
| 2026-12-08 | Diagramas del corpus en Mermaid/ASCII, sin imágenes | Arquitecto | ADR-021 | Legibles y verificables por agentes; se versionan en git |
| 2026-12-08 | Modelo de datos centralizado en schema/model.yaml como fuente unica | Arquitecto | ADR-022 | Elimina contradicciones entre R03, ER de E01 y OpenAPI; todo se regenera |
| 2026-12-08 | Auditoria critica: modelo como fuente de verdad, config para registros, verificador blindado | Arquitecto | ADR-023 | Evita promesas de tablas inexistentes y detecta regresiones estructurales |
| 2026-12-08 | Convención de idioma: código, BD, tablas, variables, funciones, métodos y clases en español (camelCase); interfaz y docs en español | Arquitecto | ADR-024 | Alinea el código con el dominio nicaragüense y con el equipo; migración aditiva de nombres ingleses existentes |
| 2026-12-13 | Estructura oficial de la base en español: 291 columnas de dominio traducidas, enums y valores en español, dinero con sufijo `_centavos` | Arquitecto | ADR-024 | Cierra la migración aditiva de ADR-024; solo quedan en inglés las columnas base y los identificadores técnicos |
| 2026-12-17 | Tenant = sucursal departamental; negocio afiliado con visibilidad nacional del catálogo | CEO + Arquitecto | ADR-025 | Sucursales por cabecera departamental y ventas a todo el país |
| 2026-12-17 | Expansión geográfica gradual: Ocotal → Nueva Segovia → Somoto/Madriz → Madriz → centro y Pacífico → Managua | CEO + Arquitecto | ADR-026 | Crecer por fases sin multiplicar la operación antes de validar el piloto |
