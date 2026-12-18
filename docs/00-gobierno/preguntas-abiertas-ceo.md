# Preguntas abiertas al CEO — E00 (Gobierno y arquitectura)

> Documento de gobierno · E00 · 2026-12-17 · Máximo 10, ordenadas por impacto.

| # | Pregunta | Impacto | Supuesto conservador (si no hay respuesta) |
|---:|---|---|---|
| 1 | ¿Se permite **pago contra entrega sin límite** de monto o se define un tope/validación para pedidos de alto valor? | Alto (riesgo de fraude/pérdida en E09/E19) | Se permite solo con tope configurable por sucursal y verificación de identidad para montos altos. |
| 2 | ¿Las **subastas permiten puja automática (proxy bid)** en v1 o solo puja manual? | Alto (alcance E10, reglas y anti-abuso) | Solo puja manual en v1; proxy bid queda para fase posterior (feature flag). |
| 3 | ¿Qué **pasarela de pago** local se usará en Nicaragua (BAC, Banpro, etc.) y quién provee credenciales/sandbox? | Alto (bloquea integración E19; hoy pago en efectivo operativo) | Se mantiene efectivo/transferencia conciliada manualmente hasta ADR y contrato de pasarela. |
| 4 | ¿Cuál es la **política de comisiones** por tipo de servicio (mandado/delivery/encomienda/viaje/transporte/acarreo/mudanza) y el % de depreciación por tipo de vehículo? | Alto (billing, liquidación, ganancias conductor) | Comisión base configurable por servicio en panel; depreciación 10% por defecto, revisión trimestral (según memoria). |
| 5 | ¿El **radio/área de operación** por sucursal (Ocotal y siguientes) y la regla de asignación por cercanía/capacidad son los definidos (3.5 km / 3 órdenes) o cambian? | Alto (dispatch E17, cobertura) | Se mantiene 3.5 km y máximo 3 órdenes activas por conductor como valor inicial configurable. |
| 6 | ¿Qué **documentación/KYC** mínima se exige a conductores y socios conductores (licencia, seguro, antecedentes, placa) antes de activarlos? | Alto (legal/operación E13/E23) | Licencia vigente + documento identidad + datos del vehículo; activación manual por admin. |
| 7 | ¿Cuál es la **política de cancelación y reembolso** (cliente/negocio/conductor) y quién asume el costo del delivery fallido? | Medio-alto (E09/E19/soporte) | Cancelación antes de asignación sin costo; después, costo logístico según responsable definido por operación. |
| 8 | ¿Quién es el **responsable de datos personales** (Ley 787) y el contacto formal para solicitudes ARCO/brechas? | Medio-alto (cumplimiento E22) | CEO como responsable provisional hasta designación formal documentada. |
| 9 | ¿Se permitirá operar con **datos reales** en staging o solo datos sintéticos/anonimizados? | Medio (seguridad/privacidad) | Solo datos sintéticos en staging; datos reales únicamente en producción. |
| 10 | ¿Cuáles son los **canales y horarios oficiales de soporte** (además de los números Claro/Tigo publicados) y el SLA de respuesta? | Medio (operación E23) | Soporte por WhatsApp/teléfono en horario de operación de la sucursal; SLA inicial 24 h hábiles. |

## Nota
Estas preguntas no bloquean la E00. Se registran aquí y deben reflejarse en `memory/OPEN_QUESTIONS.md` cuando corresponda.
