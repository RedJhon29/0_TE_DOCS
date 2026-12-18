# ADR-002 — Multi-tenancy con `tenant_id` + RLS

- **Estado:** Aceptada
- **Fecha:** 2026-12-17
- **Etapa:** E00
- **Decisores:** Arquitectura / CEO (Thompson Express)

## Contexto
La plataforma opera como SaaS multi-sucursal/negocio. Cada sucursal departamental es un inquilino (ADR-025) y los negocios afiliados pertenecen a una sucursal. Se debe garantizar aislamiento de datos, trazabilidad y cumplimiento (Ley 787).

## Decisión
Usar **multi-tenancy por columna `tenant_id`** en tablas de negocio y **Row Level Security (RLS)** en PostgreSQL como defensa en profundidad. La API establece el contexto de tenant por request autenticado; ninguna consulta de negocio se ejecuta sin tenant válido.

## Alternativas consideradas
1. **Base de datos por tenant:** rechazado por costo operativo, migraciones complejas y reporting global difícil en fase inicial.
2. **Esquema por tenant:** rechazado por complejidad de migraciones y conexión dinámica.
3. **Solo filtro en aplicación:** rechazado por riesgo de fuga por error humano (se mantiene como capa adicional, no como única defensa).

## Consecuencias
- **Positivas:** aislamiento fuerte (BD + app), operación simple, escalable para expansión por sucursales.
- **Negativas:** toda tabla de negocio debe incluir `tenant_id` e índices/políticas; disciplina obligatoria en consultas.
- **Mitigación:** migraciones con `tenant_id`, políticas RLS, pruebas de aislamiento entre tenants, auditoría.

## Cumplimiento
- Toda tabla de dominio incluye `tenant_id` (excepto catálogos globales justificados).
- Pruebas deben demostrar que un tenant no lee/escribe datos de otro.
- Posición de conductor solo visible mientras la orden esté activa (AGENTS.md).
