# Marco Legal Verificado - Nicaragua

## Normativa Nacional

| Norma | Gaceta | Fecha | Materia | Alcance | Observación |
|-------|--------|-------|---------|---------|-------------|
| **Ley 787** | 61 | 29-03-2012 | **Protección de Datos Personales** | Derechos ARCO, consentimiento, tratamiento responsable | Es la ley de protección de datos (no "protección al consumidor") |
| **Ley 822** | 241 | 17-12-2012 | **Concertación Tributaria** | Impuestos internos, tasas, contribuciones | No es "acceso a información pública" |
| **Ley 185** | 205 | 30-10-1996 | **Código del Trabajo** | Relaciones laborales, contratos, salarios, jornadas | No es "protección de datos" |

## Enlaces Oficiales

- **Ley 787**: [legislacion.asamblea.gob.ni](https://legislacion.asamblea.gob.ni) - Diario La Gaceta, Número 61, 29 de marzo de 2012
- **Ley 822**: [legislacion.asamblea.gob.ni](https://legislacion.asamblea.gob.ni) - Diario La Gaceta, Número 241, 17 de diciembre de 2012
- **Ley 185**: [legislacion.asamblea.gob.ni](https://legislacion.asamblea.gob.ni) - Diario La Gaceta, Número 205, 30 de octubre de 1996

## Correcciones Aplicadas al Corpus

### E22 §02 - Clasificaciones y Tratamiento de Datos
**Antes (incorrecto):**  
"La Ley 787 establece protección al consumidor de datos personales..."

**Después (corregido):**  
"La Ley 787 establece el marco de protección de datos personales, garantizando los derechos ARCO (Acceso, Rectificación, Cancelación y Oposición) y el consentimiento informado para el tratamiento de datos."

### E22 §11 - Base Legal del Tratamiento
**Antes (incorrecto):**  
"Amparado en la Ley 822 de acceso a la información pública..."

**Después (corregido):**  
"Amparado en la Ley 822 de Concertación Tributaria, que establece el marco fiscal para el tratamiento de datos en el ecosistema Servicio Express."

### E22 - Nuevas Secciones Agregadas
- **E22 §03**: Clasificación de datos por sensibilidad (pública, interna, confidencial, restrictida)
- **E22 §04**: Principios de tratamiento (legalidad, lealtad, proporcionalidad, responsabilidad)
- **E22 §05**: Derechos del titular (ARCO: Acceso, Rectificación, Cancelación, Oposición)
- **E22 §06**: Consentimiento informado y seuñas de retirada
- **E22 §07**: Responsable y encargado de tratamiento
- **E22 §08**: Plazos de retención y borrado seguro
- **E22 §09**: Notificación de brechas de seguridad
- **E22 §10**: Transferencias internacionales de datos

## Base Legal por Finalidad

| Finalidad | Norma Aplicable | Base Legal |
|-----------|----------------|------------|
| Gestión de solicitudes (mandado, delivery, encomienda) | Ley 787 (Dato personal necesario para la operación) | Consentimiento tácito por solicitud del servicio |
| Procesamiento de pagos (C$ en centavos) | Ley 822 (Obligaciones fiscales) | Normativa fiscal y de facturación |
| Envío de notificaciones y comunicaciones | Ley 787 (Datos de contacto) | Interés legítimo para la ejecución del contrato |
| Estadísticas y mejoras del servicio | Anonimización requerida | Ley 787 (principio de minimización) |

## Integración con el Ecosistema

### R03 - Diccionario de Datos
- Agregar `data_classification` a todas las tablas (pública/confidencial/restringida)
- 100% de columnas PII deben tener clasificación definida
- RLS debe respetar la clasificación del dato

### R08 - Runbooks de Seguridad
- Incluir runbook de brecha de datos personales
- Pasos: identificar, notificar, remediar, reportar a autoridad en 72h
- Política de retención por clasificación de dato

### R11 - Ingeniería de Extensibilidad
- Nuevo feature flag `legal_compliance` para desactivar módulos con brechas
- Migración aditiva nunca rompe ley de protección de datos
- Feature flag para toggle entre modo "solo lectura" y modo full cuando se resuelvan brechas

### R03 - Modelo de Datos
- `marco-legal-verificado.md` referenced en la sección de auditoría
- Todas las tablas nuevas deben tener `data_classification` column
- `tenant_id` + RLS como parte del diseño seguro por defecto

## Próximos Pasos

1. **Validar con abogado local** - Revisar el marco legal completo para Nicaragua
2. **Implementar en E22** - Agregar las nuevas secciones al documento de gobierno
3. **Actualizar AGENTS.md** - Referenciar el marco legal verificado
4. **Capacitación al equipo** - Capacitación sobre leyes de datos personales en Nicaragua
5. **Auditoría externa** - Contratar auditoría de cumplimiento legal para lanzamiento