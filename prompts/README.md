# Prompts ejecutables · Servicio Express Thimpson

Paquete de **72 prompts** (24 etapas × 3 packs) listos para pegar en OpenCode.
Generado desde el corpus documental v2.5.0 (2026-12-17). No editar a mano:
se regenera con `python tools/build_docs.py`.

## Como se usa

1. **Una sesion por pack.** Construccion → endurecimiento → auditoria, en ese orden y en
   conversaciones distintas. Encadenarlos degrada la precision y multiplica el costo.
2. **Contexto por referencia, no por pegado.** Abre el pack, usa el front-matter para saber
   que archivos autoriza y pide esos archivos con `@ruta/archivo`. Nunca pegues el documento
   HTML completo.
3. **Copia desde `## ROL`.** El front-matter es metadata para ti y para el agente; el cuerpo
   del prompt empieza en `## ROL`.
4. **Exige evidencia.** El prompt ya termina en `## CIERRE` con el formato de resumen y la
   prohibicion de declarar terminado sin verificacion.
5. **Si el agente se desvia, se detiene.** Cierra la sesion y relanza con el alcance mas
   estrecho, no con diez mensajes correctivos.

## Orden de los packs

| Letra | Tipo | Cuando se usa | Que produce |
|---|---|---|---|
| `B` | Construccion | Al iniciar la etapa | Codigo de la etapa con su plan de tareas |
| `H` | Endurecimiento | Inmediatamente despues, en sesion nueva | Pruebas, metricas y evidencia |
| `A` | Auditoria | Antes de cerrar la etapa o un release | Veredicto APTO / NO APTO con hallazgos |

## Indice de packs

| Etapa | Titulo | Repositorio | Packs |
|---|---|---|---|
| `E00` | Gobierno, arquitectura y decisiones del ecosistema | `1 al 8 (todos)` | [P-00-B](E00/P-00-B.md), [P-00-H](E00/P-00-H.md), [P-00-A](E00/P-00-A.md) |
| `E01` | Base de datos PostgreSQL, multi-tenancy y modelo relacional | `1-ThimpsonExpressDB` | [P-01-B](E01/P-01-B.md), [P-01-H](E01/P-01-H.md), [P-01-A](E01/P-01-A.md) |
| `E02` | API REST core: dominio, capas y contratos | `2-ThimpsonExpressAPI` | [P-02-B](E02/P-02-B.md), [P-02-H](E02/P-02-H.md), [P-02-A](E02/P-02-A.md) |
| `E03` | API Gateway, autenticación y seguridad perimetral | `2-ThimpsonExpressAPI` | [P-03-B](E03/P-03-B.md), [P-03-H](E03/P-03-H.md), [P-03-A](E03/P-03-A.md) |
| `E04` | Panel administrativo Laravel: construcción desde cero y núcleo operativo | `3-ThimpsonExpressPanelAdministrativo` | [P-04-B](E04/P-04-B.md), [P-04-H](E04/P-04-H.md), [P-04-A](E04/P-04-A.md) |
| `E05` | Panel administrativo: módulos operativos, despacho y agente de IA | `3-ThimpsonExpressPanelAdministrativo` | [P-05-B](E05/P-05-B.md), [P-05-H](E05/P-05-H.md), [P-05-A](E05/P-05-A.md) |
| `E06` | Panel de negocios Laravel: núcleo multi-tenant | `8-ThimpsonExpressPanelNegocios` | [P-06-B](E06/P-06-B.md), [P-06-H](E06/P-06-H.md), [P-06-A](E06/P-06-A.md) |
| `E07` | Panel de negocios: inventario avanzado, promociones y reportes | `8-ThimpsonExpressPanelNegocios` | [P-07-B](E07/P-07-B.md), [P-07-H](E07/P-07-H.md), [P-07-A](E07/P-07-A.md) |
| `E08` | App Web Pública: base, SEO, accesibilidad y suscripción | `4-ThimpsonExpressAppWeb` | [P-08-B](E08/P-08-B.md), [P-08-H](E08/P-08-H.md), [P-08-A](E08/P-08-A.md) |
| `E09` | App Web Pública: marketplace y checkout con delivery obligatorio | `4-ThimpsonExpressAppWeb` | [P-09-B](E09/P-09-B.md), [P-09-H](E09/P-09-H.md), [P-09-A](E09/P-09-A.md) |
| `E10` | App Web Pública: subastas, pujas y republicación | `4-ThimpsonExpressAppWeb` | [P-10-B](E10/P-10-B.md), [P-10-H](E10/P-10-H.md), [P-10-A](E10/P-10-A.md) |
| `E11` | App Web Pública: CMS programable y formularios inteligentes | `4-ThimpsonExpressAppWeb` | [P-11-B](E11/P-11-B.md), [P-11-H](E11/P-11-H.md), [P-11-A](E11/P-11-A.md) |
| `E12` | App Cliente React Native: paridad móvil y experiencia de pedido | `5-ThimpsonExpressAppCliente` | [P-12-B](E12/P-12-B.md), [P-12-H](E12/P-12-H.md), [P-12-A](E12/P-12-A.md) |
| `E13` | App Conductor React Native: carga de trabajo y ganancias | `6-ThimpsonExpressAppConductor` | [P-13-B](E13/P-13-B.md), [P-13-H](E13/P-13-H.md), [P-13-A](E13/P-13-A.md) |
| `E14` | App Negocios React Native: gestión móvil del negocio | `7-ThimpsonExpressAppNegocios` | [P-14-B](E14/P-14-B.md), [P-14-H](E14/P-14-H.md), [P-14-A](E14/P-14-A.md) |
| `E15` | Chatbot web con IA: captación y creación de solicitudes | `2-ThimpsonExpressAPI + 4-ThimpsonExpressAppWeb` | [P-15-B](E15/P-15-B.md), [P-15-H](E15/P-15-H.md), [P-15-A](E15/P-15-A.md) |
| `E16` | Chatbot WhatsApp Cloud API: mismo cerebro, otro canal | `2-ThimpsonExpressAPI` | [P-16-B](E16/P-16-B.md), [P-16-H](E16/P-16-H.md), [P-16-A](E16/P-16-A.md) |
| `E17` | Motor de asignación logística: geografía, capacidad y equidad | `2-ThimpsonExpressAPI` | [P-17-B](E17/P-17-B.md), [P-17-H](E17/P-17-H.md), [P-17-A](E17/P-17-A.md) |
| `E18` | Tiempo real, colas y notificaciones | `2-ThimpsonExpressAPI` | [P-18-B](E18/P-18-B.md), [P-18-H](E18/P-18-H.md), [P-18-A](E18/P-18-A.md) |
| `E19` | Planes, suscripciones y facturación | `2-ThimpsonExpressAPI + 8-ThimpsonExpressPanelNegocios` | [P-19-B](E19/P-19-B.md), [P-19-H](E19/P-19-H.md), [P-19-A](E19/P-19-A.md) |
| `E20` | QA, testing y pruebas de estrés | `Todos los repos` | [P-20-B](E20/P-20-B.md), [P-20-H](E20/P-20-H.md), [P-20-A](E20/P-20-A.md) |
| `E21` | CI/CD, DevOps y observabilidad | `Todos los repos` | [P-21-B](E21/P-21-B.md), [P-21-H](E21/P-21-H.md), [P-21-A](E21/P-21-A.md) |
| `E22` | Seguridad, privacidad y cumplimiento | `Todos los repos` | [P-22-B](E22/P-22-B.md), [P-22-H](E22/P-22-H.md), [P-22-A](E22/P-22-A.md) |
| `E23` | Operación, piloto y lanzamiento en Ocotal | `Todos los repos` | [P-23-B](E23/P-23-B.md), [P-23-H](E23/P-23-H.md), [P-23-A](E23/P-23-A.md) |

## Que hay en el front-matter

| Campo | Para que sirve |
|---|---|
| `etapa`, `repositorio`, `plataforma` | Ubicar el trabajo sin abrir el HTML |
| `depende_de`, `habilita_a` | Saber que debe existir antes y que se desbloquea |
| `archivos_autorizados` | Limite duro de escritura del agente |
| `criterios` | IDs `AC-xx.yy` que el prompt exige demostrar |
| `tareas` | IDs `T-xx.yy` del plan de ejecucion |
| `verificacion` | Comandos y resultados esperados |
| `presupuesto` | Techo de archivos y lineas netas |

## Verificacion

```bash
python tools/build_docs.py     # regenera HTML, prompts y docs/index.json
python tools/verify_links.py   # estructura + consistencia cruzada
```
