# Preguntas abiertas — Thimpson Express

| # | Pregunta | Impacto | Dirigida a | Estado |
|---|---|---|---|---|
| 1 | ¿Se permite pago contra entrega sin límite de monto? | Alto (riesgo de fraude) | CEO | Abierta |
| 2 | ¿Las subastas permiten puja automática (proxy bid) en v1? | Medio (complejidad) | CEO | Abierta |
| 3 | ¿Qué pasarela de pago local se usará? | Alto (bloquea E19) | CEO | Abierta |
| 4 | ¿Se cobra comisión por venta en marketplace desde el día uno? | Alto (modelo de negocio) | CEO | Abierta |
| 5 | ¿Cuál es el radio máximo de asignación en zonas rurales? | Medio | Operaciones | Abierta |
| 6 | ¿Los negocios pueden vender servicios (no solo productos) en el marketplace? | Medio | CEO | Abierta |

## Preguntas abiertas (documento maestro 2026-12-17)
- El documento maestro pide construir el panel administrativo **desde cero** (plataforma 1) y también dice que «ya está iniciado y solo hay que migrarlo a Laravel». El corpus adopta la versión más reciente: construir desde cero con Laravel + AdminLTE. Confirmar con el CEO.
- El documento maestro ubica el panel de negocios en `7-ThimpsonExpressAppNegocios\`, pero ese repo es la app móvil de negocios; el panel web tiene el repo `8-ThimpsonExpressPanelNegocios\`. El corpus usa el repo 8. Confirmar con el CEO.
- ¿La sucursal departamental (tenant) tendrá inventario y ganancias propias, o solo agrupa pedidos y riders? (afecta ADR-025)

## Preguntas abiertas (esteroides 2026-12-06)
- ¿Cuántos riders/socios conductores se esperan en el piloto de Ocotal? (afecta clusters del mapa)
- ¿Se permite puja automática (proxy bid) en subastas v1?
- ¿El pago contra entrega tendrá límite de monto?
- ¿Los socios conductores (no empleados) usan la misma app con rol distinto o app separada?
