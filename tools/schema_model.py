"""
schema_model.py - Carga schema/model.yaml y deriva los artefactos del modelo.

Una sola fuente de verdad, tres salidas:
  * diccionario R03 (columnas, tipos, indices, retencion, relaciones)
  * ER de E01 (Mermaid por dominio + entidades + relaciones)
  * docs/openapi.yaml (esquemas de recursos del contrato /api/v1)

Si un documento y este modulo discrepan, gana el modulo: el documento se
regenera. Esa es la diferencia entre "documentacion viva" y "documentacion que
alguna vez fue verdad".
"""
import os

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MODEL_PATH = os.path.join(ROOT, "schema", "model.yaml")

# Dominios para los diagramas ER. Se agrupan por lectura operativa, no por
# esquema: quien lee el ER busca un flujo, no una carpeta.
ER_GROUPS = {
    "Nucleo de identidad y pedidos": [
        "core.usuarios", "orders.pedidos", "orders.paradas_pedido", "orders.direcciones",
        "orders.asignaciones_pedido", "orders.pruebas_pedido", "fleet.turnos_conductor",
        "fleet.ubicaciones_conductor", "dispatch.ofertas_despacho", "support.tiquetes",
    ],
    "Comercio, catalogo y subastas": [
        "business.negocios", "business.miembros_negocio", "catalog.servicios",
        "catalog.productos", "catalog.variantes_producto", "catalog.niveles_stock",
        "catalog.movimientos_inventario", "catalog.promociones",
        "auction.subastas", "auction.lotes_subasta", "auction.pujas_subasta",
        "orders.carritos", "orders.items_carrito", "orders.items_pedido",
    ],
    "Operacion, conversacion y notificaciones": [
        "orders.pedidos", "dispatch.reglas_despacho", "dispatch.candidatos_despacho",
        "dispatch.eventos_despacho", "chat.sesiones_chat", "chat.mensajes_chat",
        "chat.transferencias_chat", "notifications.notificaciones",
        "notifications.preferencias_notificacion", "notifications.tokens_push",
        "core.eventos_salida", "core.registros_auditoria",
    ],
    "Dinero y cumplimiento": [
        "billing.planes", "billing.caracteristicas_plan", "billing.suscripciones",
        "billing.facturas", "billing.lineas_factura", "billing.pagos",
        "billing.comisiones", "business.negocios", "orders.pedidos",
        "core.solicitudes_titular_datos", "core.politicas_retencion",
    ],
}

_cache = {}


def load(path=MODEL_PATH):
    if path in _cache:
        return _cache[path]
    with open(path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    _cache[path] = data
    return data


# ---------------------------------------------------------------------------
# Columnas
# ---------------------------------------------------------------------------
def resolved_columns(table, model=None):
    """Columnas efectivas: base de convenciones + columnas de dominio.

    Las columnas base (id, uuid, tenant_id, timestamps) se aplican aqui y no se
    repiten en el YAML. Una columna de dominio con el mismo nombre reemplaza a
    la base conservando la posicion, para poder anotar (por ejemplo) que
    created_at es clave de particion.
    """
    model = model or load()
    base = model["conventions"]["base_columns"]
    tenant = table.get("tenant", True)
    soft = table.get("soft_delete", False)

    out = []
    for col in base:
        when = col.get("when")
        if when == "tenant" and not tenant:
            continue
        if when == "soft_delete" and not soft:
            continue
        out.append({k: v for k, v in col.items() if k != "when"})

    by_name = {c["name"]: i for i, c in enumerate(out)}
    for col in table.get("columns", []):
        col = dict(col)
        if col["name"] in by_name:
            out[by_name[col["name"]]] = col
        else:
            by_name[col["name"]] = len(out)
            out.append(col)

    ensured = [
        ("created_at", {"name": "created_at", "type": "timestamptz", "null": False,
                        "default": "now()"}),
        ("updated_at", {"name": "updated_at", "type": "timestamptz", "null": False,
                        "default": "now()"}),
        ("deleted_at", {"name": "deleted_at", "type": "timestamptz", "null": True}),
    ]
    for name, col in ensured:
        if name == "deleted_at" and not soft:
            continue
        if name not in by_name:
            out.append(col)
    return out


def tables(model=None):
    model = model or load()
    for table in model["tables"]:
        entry = dict(table)
        entry["columns"] = resolved_columns(table, model)
        yield entry


def get(name, model=None):
    for table in tables(model):
        if table["name"] == name:
            return table
    return None


def foreign_keys(table):
    return {c["name"]: c["fk"] for c in table["columns"] if c.get("fk")}


# ---------------------------------------------------------------------------
# ER
# ---------------------------------------------------------------------------
def _entity_id(name):
    return name.replace(".", "_")


def _safe_type(pg_type):
    """Mermaid erDiagram solo admite identificadores simples como tipo."""
    if pg_type.startswith("enum:"):
        return "enum"
    return (pg_type.replace("(", "_").replace(")", "").replace(",", "_")
            .replace(" ", "_"))


def er_diagram(table_names, model=None):
    """Genera un erDiagram de Mermaid para el subconjunto indicado."""
    model = model or load()
    catalog = {t["name"]: t for t in tables(model)}
    lines = ["erDiagram"]
    for name in table_names:
        table = catalog.get(name)
        if not table:
            continue
        cols = table["columns"]
        keys = [c for c in cols if c.get("key") == "pk" or c.get("fk") or c.get("unique")]
        shown = keys[:6] or cols[:4]
        lines.append(f"  {_entity_id(name)} {{")
        for col in shown:
            marker = "PK" if col.get("key") == "pk" else ("FK" if col.get("fk") else "UK")
            lines.append(f"    {_safe_type(col['type'])} {col['name']} {marker}")
        lines.append("  }")
    for name in table_names:
        table = catalog.get(name)
        if not table:
            continue
        for col, target in foreign_keys(table).items():
            if target in table_names:
                lines.append(
                    f'  {_entity_id(target)} ||--o{{ {_entity_id(name)} : "{col}"')
    return "\n".join(lines)


def er_diagrams(model=None):
    """Devuelve [(titulo, dsl)] para los grupos definidos."""
    model = model or load()
    return [(title, er_diagram(names, model)) for title, names in ER_GROUPS.items()]


def er_entities(model=None, limit=105):
    """Tabla de entidades: nombre, atributos clave y notas."""
    rows = []
    for table in tables(model):
        cols = table["columns"]
        key = [c["name"] for c in cols if c.get("key") == "pk" or c.get("fk")
               or c.get("unique")][:10]
        if not key:
            key = [c["name"] for c in cols][:8]
        rows.append((table["name"], ", ".join(key),
                     f"{table.get('notes', '')} · retención: {table.get('retention', '—')}"))
    return rows[:limit]


def er_relationships(model=None):
    """Todas las FK del modelo con su ON DELETE sugerido."""
    rows = []
    for table in tables(model):
        for col, target in foreign_keys(table).items():
            col_def = next(c for c in table["columns"] if c["name"] == col)
            required = not col_def.get("null", True)
            es_linea = table["name"].split(".")[1].startswith(("items_", "lineas_", "paradas_"))
            on_delete = col_def.get("on_delete") or (
                "CASCADE" if col.endswith("_id") and es_linea else "RESTRICT")
            rows.append((f"{table['name']}.{col} → {target}",
                         "N:1 obligatoria" if required else "N:1 opcional",
                         on_delete))
    return rows


def relations_count(model=None):
    return sum(len(foreign_keys(t)) for t in tables(model))


# ---------------------------------------------------------------------------
# Aplicacion a la etapa E01
# ---------------------------------------------------------------------------
def _flow_mapa(conteo, total, esquemas):
    """Mapa del modelo como flowchart real, no como texto dentro de un nodo."""
    def nodo(esquema, glosa):
        n = conteo.get(esquema, 0)
        return f'  {esquema.upper()}(["{esquema} · {n} tablas<br/>{glosa}"])'

    lineas = ["flowchart TD",
              f'  INQ[["{total} tablas · {esquemas} esquemas<br/>RLS por tenant_id"]]',
              nodo("core", "identidad, auditoria"),
              nodo("business", "negocios y sucursales"),
              nodo("catalog", "servicios, productos y stock"),
              nodo("orders", "pedidos y pagos"),
              nodo("dispatch", "reglas y ofertas"),
              nodo("fleet", "conductores y turnos"),
              nodo("auction", "subastas y pujas"),
              nodo("chat", "conversaciones y WhatsApp"),
              nodo("billing", "planes y facturas"),
              nodo("notifications", "avisos y push"),
              nodo("cms", "paginas y formularios"),
              f'  AUX([{"analytics · support · ops · qa<br/>" + str(conteo.get("analytics", 0) + conteo.get("support", 0) + conteo.get("ops", 0) + conteo.get("qa", 0)) + " tablas de soporte"}])',
              "  INQ --> CORE",
              "  CORE --> BUSINESS --> CATALOG --> ORDERS",
              "  ORDERS --> DISPATCH --> FLEET",
              "  ORDERS --> AUCTION",
              "  CORE --> CHAT",
              "  CORE --> BILLING",
              "  CORE --> NOTIFICATIONS",
              "  CORE --> CMS",
              "  CORE --> AUX"]
    return "\n".join(lineas)


def apply_to_stage(stage, model=None):
    """Inyecta en E01 los artefactos derivados del modelo.

    Devuelve el stage mutado (mismo objeto) para que el render no cambie.
    """
    if stage.get("num") != "01":
        return stage
    model = model or load()
    diagrams = er_diagrams(model)
    total = len(model["tables"])
    esquemas = len(model["schemas"])
    conteo = {}
    for tabla in model["tables"]:
        esquema = tabla["name"].split(".")[0]
        conteo[esquema] = conteo.get(esquema, 0) + 1
    stage["er_flow"] = _flow_mapa(conteo, total, esquemas)
    stage["er_diagram"] = "\n".join([
        f"MAPA DEL MODELO ({total} tablas, {esquemas} esquemas)",
        "",
        "  core ── inquilinos, usuarios, roles, permisos, registros_auditoria, eventos_salida",
        "   ├─ business ── negocios, miembros_negocio, documentos_negocio, horarios_negocio, sucursales",
        "   ├─ catalog ── categorias, servicios, productos, variantes_producto, niveles_stock, movimientos_inventario, promociones",
        "   ├─ orders ── pedidos, paradas_pedido, items_pedido, items_carrito, carritos, pagos, resenas",
        "   ├─ fleet ── ubicaciones_conductor, turnos_conductor, ganancias_conductor, penalizaciones_conductor",
        "   ├─ auction ── subastas, lotes_subasta, pujas_subasta, cierres_subasta, republicaciones_subasta",
        "   ├─ chat ── sesiones_chat, mensajes_chat, intenciones_chat, transferencias_chat, plantillas_wa",
        "   ├─ dispatch ── reglas_despacho, candidatos_despacho, ofertas_despacho, eventos_despacho",
        "   ├─ billing ── planes, caracteristicas_plan, suscripciones, facturas, lineas_factura, pagos, tasas_impuesto",
        "   ├─ notifications ── notificaciones, preferencias_notificacion, tokens_push, entregas_notificacion",
        "   ├─ analytics / support / ops / qa ── agregados, tiquetes, despliegues, pruebas",
        "   └─ geo ── espacios_geograficos, zonas, direcciones",
        "",
        "Toda relacion se cruza por FK con indice; ninguna tabla de negocio",
        "existe sin tenant_id, salvo los catalogos globales (planes, impuestos).",
    ])
    stage["er_mermaid"] = diagrams[0][1]
    stage["er_mermaids"] = diagrams[1:]
    stage["er_entities"] = er_entities(model)
    stage["er_relationships"] = er_relationships(model)
    stage["er_normalization"] = [
        "Tercera forma normal en identidad, pedidos y facturacion: ningun dato repetido entre tablas.",
        "Desnormalizacion deliberada y documentada en <code>analytics.*</code> (agregados) y en <code>orders.items_pedido</code> (precio congelado).",
        "Estados como enum nativo de PostgreSQL: no hay tablas de catalogo de estados ni strings libres.",
        "Dinero siempre en <code>bigint</code> de centavos: nunca <code>float</code> ni <code>numeric</code> para montos.",
        "Historial inmutable por diseño en <code>auction.pujas_subasta</code>, <code>catalog.movimientos_inventario</code>, <code>core.registros_auditoria</code> y <code>dispatch.eventos_despacho</code>.",
    ]
    return stage


# ---------------------------------------------------------------------------
# OpenAPI
# ---------------------------------------------------------------------------
JSON_TYPES = {
    "bigint": ("integer", "int64"), "integer": ("integer", "int32"),
    "smallint": ("integer", "int32"), "boolean": ("boolean", None),
    "numeric": ("number", None), "date": ("string", "date"),
    "time": ("string", "time"), "timestamptz": ("string", "date-time"),
    "uuid": ("string", "uuid"), "jsonb": ("object", None),
}

# Tablas que se publican como recurso de API. El resto son internas.
RESOURCES = [
    "core.usuarios", "business.negocios", "catalog.productos",
    "catalog.variantes_producto", "orders.pedidos", "orders.paradas_pedido",
    "orders.direcciones", "orders.carritos", "orders.items_carrito",
    "orders.items_pedido", "orders.pagos", "orders.resenas",
    "auction.subastas", "auction.lotes_subasta", "auction.pujas_subasta",
    "chat.sesiones_chat", "chat.mensajes_chat", "dispatch.ofertas_despacho",
    "billing.planes", "billing.suscripciones", "billing.facturas",
    "fleet.ubicaciones_conductor", "notifications.notificaciones",
    "cms.paginas_cms", "cms.plantillas_formulario", "cms.envios_formulario",
]


def _json_schema(col):
    pg = col["type"]
    if pg.startswith("enum:"):
        values = (load().get("enums") or {}).get(pg.split(":", 1)[1], [])
        schema = {"type": "string"}
        if values:
            schema["enum"] = values
        return schema
    if pg.endswith("[]"):
        return {"type": "array", "items": _json_schema({"type": pg[:-2]})}
    if pg.startswith("geography"):
        return {"type": "object", "description": "GeoJSON Point (SRID 4326)"}
    kind, fmt = JSON_TYPES.get(pg, ("string", None))
    schema = {"type": kind}
    if fmt:
        schema["format"] = fmt
    if kind == "integer" and "_centavos" in col["name"]:
        schema["description"] = "Monto en centavos de NIO"
    if col.get("default") not in (None, ""):
        schema["default"] = col["default"]
    if col.get("null"):
        schema["nullable"] = True
    return schema


def _schema_name(table_name):
    _, tbl = table_name.split(".", 1)
    singular = tbl[:-3] if tbl.endswith("ies") else (tbl[:-1] if tbl.endswith("s") else tbl)
    return "".join(p.capitalize() for p in singular.split("_"))


def resource_schemas(model=None):
    model = model or load()
    out = {}
    for name in RESOURCES:
        table = get(name, model)
        if not table:
            continue
        props = {c["name"]: _json_schema(c) for c in table["columns"]}
        required = [c["name"] for c in table["columns"]
                    if not c.get("null") and c.get("name") not in ("id",)]
        out[_schema_name(name)] = {
            "type": "object",
            "description": table.get("purpose", ""),
            "x-table": name,
            "required": required,
            "properties": props,
        }
    return out


def _operation(stage_num, method, route, purpose, auth, model):
    op = {
        "tags": [f"E{stage_num}"],
        "summary": purpose or route,
        "operationId": f"e{stage_num}_{method.lower()}_"
                      + (route.strip("/").replace("/", "_").replace("{", "").replace("}", "")
                         .replace("-", "_") or "root"),
        "responses": {
            "200": {"description": "OK",
                    "content": {"application/json": {"schema": {
                        "$ref": "#/components/schemas/SuccessEnvelope"}}}},
            "4XX": {"description": "Error de cliente",
                    "content": {"application/json": {"schema": {
                        "$ref": "#/components/schemas/ErrorEnvelope"}}}},
            "5XX": {"description": "Error de servidor",
                    "content": {"application/json": {"schema": {
                        "$ref": "#/components/schemas/ErrorEnvelope"}}}},
        },
    }
    if "públic" in auth.lower() or "public" in auth.lower():
        op["security"] = []
    else:
        op["security"] = [{"sanctum": []}]
    params = [{"name": p, "in": "path", "required": True, "schema": {"type": "string"}}
              for p in [seg[1:-1] for seg in route.split("/") if seg.startswith("{")]]
    if params:
        op["parameters"] = params
    if method in ("POST", "PATCH", "PUT"):
        op["parameters"] = op.get("parameters", []) + [{
            "name": "Idempotency-Key", "in": "header", "required": method == "POST",
            "schema": {"type": "string", "maxLength": 64},
            "description": "Obligatoria en operaciones que crean dinero, ordenes o pujas."}]
    return op


def build_openapi(stages, version, date):
    """Construye el documento OpenAPI 3.1 a partir de endpoints y modelo."""
    model = load()
    paths = {}
    for stage in stages:
        for row in stage.get("endpoints", []):
            method, route = str(row[0]).upper(), str(row[1])
            if method not in ("GET", "POST", "PUT", "PATCH", "DELETE"):
                continue
            if not route.startswith("/api/"):
                continue
            purpose = str(row[2])
            auth = str(row[3])
            item = paths.setdefault(route, {})
            if method.lower() in item:
                # Misma ruta declarada por dos etapas: se conserva la primera
                # y se agrega la etiqueta de la segunda.
                tag = f"E{stage['num']}"
                if tag not in item[method.lower()]["tags"]:
                    item[method.lower()]["tags"].append(tag)
                continue
            item[method.lower()] = _operation(stage["num"], method, route, purpose, auth, model)

    schemas = resource_schemas(model)
    schemas.update({
        "SuccessEnvelope": {
            "type": "object",
            "required": ["data", "request_id"],
            "properties": {
                "data": {},
                "meta": {"type": "object", "properties": {
                    "cursor": {"type": "string"},
                    "per_page": {"type": "integer", "maximum": 100},
                    "total": {"type": "integer"}}},
                "links": {"type": "object", "properties": {
                    "self": {"type": "string", "format": "uri"},
                    "next": {"type": "string", "format": "uri"},
                    "prev": {"type": "string", "format": "uri"}}},
                "request_id": {"type": "string", "example": "req_01J8Z8Q9K2"},
            },
        },
        "ErrorEnvelope": {
            "type": "object",
            "required": ["error"],
            "properties": {"error": {"type": "object", "required": ["code", "message", "request_id"],
                                     "properties": {
                                         "code": {"type": "string", "enum": [
                                             "UNAUTHENTICATED", "FORBIDDEN", "NOT_FOUND",
                                             "VALIDATION_FAILED", "CONFLICT", "RATE_LIMITED",
                                             "IDEMPOTENCY_REPLAY", "INTERNAL_ERROR"]},
                                         "message": {"type": "string"},
                                         "details": {"type": "object"},
                                         "request_id": {"type": "string"}}}},
        },
    })

    doc = {
        "openapi": "3.1.0",
        "info": {
            "title": "Servicio Express Thimpson · API v1",
            "version": version,
            "description": ("Contrato unico del ecosistema. Generado desde schema/model.yaml y los "
                            "endpoints de las 24 etapas. No editar a mano."),
            "x-generated": date,
        },
        "servers": [
            {"url": "https://api.thimpson.example/api/v1", "description": "Produccion (Ocotal)"},
            {"url": "https://staging-api.thimpson.example/api/v1", "description": "Staging"},
            {"url": "http://localhost:8000/api/v1", "description": "Local"},
        ],
        "tags": [{"name": f"E{s['num']}", "description": s["title"]} for s in stages],
        "components": {
            "securitySchemes": {
                "sanctum": {"type": "http", "scheme": "bearer",
                            "bearerFormat": "Sanctum personal access token"},
            },
            "schemas": dict(sorted(schemas.items())),
        },
        "paths": dict(sorted(paths.items())),
    }
    return doc
