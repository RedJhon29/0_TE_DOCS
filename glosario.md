# Glosario de Convenciones y Terminología - Thimpson Express

## Convenciones de Nombres

### Spanish Notation (Obligatorio)
- **Variables, funciones, métodos, clases**: camelCase en español de Nicaragua
  - Ejemplo: `precioCents`, `usuarioActivo`, `calcularDescuento()`
- **Clases**: PascalCase en español
  - Ejemplo: `PedidoRepository`, `ClienteService`
- **Interfaz y documentación**: también en español de Nicaragua

### Excepción (base del framework)
- Todas las tablas y columnas del modelo están en **español snake_case**; las tablas en plural.
- Solo quedan en inglés las columnas base: `id`, `uuid`, `tenant_id`, `created_at`,
  `updated_at`, `deleted_at`, más identificadores técnicos sin traducción útil:
  `slug`, `sku`, `ip`, `url`, `geom`, `token`, `version`, `commit_sha`, `guard_name`,
  `tokenable_id`, `tokenable_type`, `socket_id`, `runbook_id`, `wa_id`,
  `wa_message_id`, `p95_ms`, `stock`, `suite`, `ruc`.
- Dinero: sufijo `_centavos` (bigint). Tiempo: sufijo `_at`.
- La tabla `users` publicada no se renombra: se migra de forma aditiva con `usuario_heredado_id`.

## Términos del Ecosistema

| Término | Definición |
|---------|------------|
| **Monolito Modular** | Arquitectura de un solo proyecto con módulos independientes, cada uno dueño de sus datos |
| **Multi-tenancy** | Aislamiento de datos por cliente usando `tenant_id` + RLS en PostgreSQL |
| **RLS** | Row Level Security - Políticas de seguridad a nivel de fila en la base de datos |
| **Livewire** | Laravel package para renderizado en servidor sin escribir JS puro |
| **Tailwind CSS** | Framework utilitario para diseño, versión 4 en este proyecto |
| **Scaffolding** | Esqueleto inicial generado para un nuevo repositorio o funcionalidad |
| **Feature Flag** | Bandera que permite desplegar código apagado y activarlo cuando esté listo |
| **Expand/Contract** | Patrón de migración: expand (agregar) y luego contract (romper de forma controlada) |
| **DoR** | Definition of Ready - Criterios que deben cumplirse antes de iniciar una tarea |
| **DoD** | Definition of Done - Criterios que deben cumplirse para considerar una tarea finalizada |
| **Mermaid** | Lenguaje de diagramas que se usa en la documentación del corpus |
| **ADR** | Architecture Decision Record - Registro de decisiones arquitectónicas |

## Convenciones de Base de Datos

| Concepto | Convención |
|----------|------------|
| **Dinero** | `{concepto}_centavos` bigint (ejemplo: `precio_centavos`) |
| **Estados** | enum nativo PG snake_case (ejemplo: `order_status: [draft, quoted, pending, ...]`) |
| **Fechas** | `created_at`, `updated_at`, `deleted_at` timestamptz |
| **Geo** | `geom geography(Point,4326)` + índice GiST |
| **Auditoría** | `creado_por`, `updated_by` (uuid FK a tabla de users) |
| **Índices** | `idx_{tabla}_{columnas}`; únicos `uq_{tabla}_{columnas}` |

## Convenciones de API

| Concepto | Convención |
|----------|------------|
| **Versionado** | `/api/v1/` para todas las plataformas |
| **Autenticación** | Sanctum con tokens personales por cliente |
| **Rate Limiting** | Por ruta y por tenant |
| **Respuestas** | JSON estructurado con `status`, `data`, `errors` |
| **Errores** | HTTP status codes coherentes (400, 401, 403, 404, 409, 422, 500) |

## Signos y Símbolos

| Símbolo | Significado |
|---------|-------------|
| `→` | Indica flujo o dirección |
| `⇡` | Indica migración hacia arriba (expand) |
| `⇣` | Indica migración hacia abajo (contract) |
| `✓` | Verificado / Aprobado |
| `✗` | No verificado / Rechazado |
| `⚠` | Alerta / Precaución |
| `✕` | Error / Bloqueante |
| `±` | Opción alternativa |
| `≘` | Equivalente por definición |

## Lista de Abreviaturas

| Abreviatura | Significado Completo |
|-------------|----------------------|
| PK | Primary Key |
| FK | Foreign Key |
| FK | Foreign Key |
| SQL | Structured Query Language |
| ORM | Object-Relational Mapper |
| API | Application Programming Interface |
| JWT | JSON Web Token |
| RLS | Row Level Security |
| UI | User Interface |
| UX | User Experience |
| SEO | Search Engine Optimization |
| SEO | Search Engine Optimization |
| CI | Continuous Integration |
| CD | Continuous Deployment |
| DoR | Definition of Ready |
| DoD | Definition of Done |
| PR | Pull Request |
| TDD | Test-Driven Development |
| BDD | Behavior-Driven Development |
| CRM | Customer Relationship Management |
| ERP | Enterprise Resource Planning |
| WMS | Warehouse Management System |
| SDK | Software Development Kit |
| SDK | Software Development Kit |
| CLI | Command-Line Interface |
| CLI | Command-Line Interface |

## Notas Importantes

1. **Spanish First**: Cuando haya duda, usar español de Nicaragua antes que inglés.
2. **Compatibilidad**: el modelo ya está en español; solo la tabla `users` publicada se conserva y se migra de forma aditiva.
3. **Consistencia**: Nombres idénticos en API, web, móvil y base de datos.
4. **Sin Silencio**: Cambios arquitectónicos deben documentarse en ADR nuevos, nunca editando en silencio.