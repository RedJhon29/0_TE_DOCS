# ADR-001 — Monolito modular

- **Estado:** Aceptada
- **Fecha:** 2026-12-17
- **Etapa:** E00
- **Decisores:** Arquitectura / CEO (Thompson Express)

## Contexto
El ecosistema inicia en Ocotal con un equipo pequeño, 8 plataformas y fuerte necesidad de coherencia transaccional (pedidos, pagos, despacho, comisiones). Se requiere velocidad de entrega, bajo costo operativo y límites claros entre dominios.

## Decisión
Adoptar **monolito modular** en Laravel (API y backoffices) con módulos de dominio explícitos (`Identity, Business, Catalog, Orders, Dispatch, Fleet, Auction, CMS, Chat, Billing, Notifications, Ops`), cada uno con capas `Domain/Application/Infrastructure/Presentation` (R11). Una sola base PostgreSQL con esquemas por dominio.

## Alternativas consideradas
1. **Microservicios desde el inicio:** rechazado por complejidad operativa, costos, latencia de red y consistencia distribuida innecesaria para el volumen inicial.
2. **Monolito sin módulos (big ball of mud):** rechazado por alto acoplamiento y deuda técnica.

## Consecuencias
- **Positivas:** despliegue simple, transacciones locales, menor costo, refactors internos seguros, límites de módulo verificables.
- **Negativas:** escala horizontal inicial por proceso; requiere disciplina de fronteras.
- **Mitigación:** contratos internos, eventos de dominio, colas (Redis/Horizon), y extracción a servicio solo con ADR que demuestre cuello de botella (AGENTS.md).

## Cumplimiento
- Prohibido importar infraestructura en `Domain`.
- Un módulo solo escribe sus tablas; integración por API/servicio/evento.
