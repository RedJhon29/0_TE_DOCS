"""
columnas_es.py - Diccionario oficial de columnas en espanol de Nicaragua.

Regla del proyecto (AGENTS.md):
  * Se conservan en ingles SOLO las columnas base del framework:
    id, uuid, tenant_id, created_at, updated_at, deleted_at.
  * Se conservan los identificadores tecnicos sin traduccion util:
    slug, sku, ip, url, geom, token, version, commit_sha, guard_name,
    tokenable_id, tokenable_type, socket_id, runbook_id, wa_id, wa_message_id,
    p95_ms, stock, suite, ruc, p95_ms.
  * El sufijo de dinero pasa de `_cents` a `_centavos` (bigint de NIO).
  * Los sufijos de tiempo conservan `_at` para no romper la simetria con las
    columnas base (created_at, updated_at, deleted_at).

`COLUMNAS` es la unica lista. `ENUMS` y `VALORES` traducen los tipos enumerados
(estados del dominio) y sus valores.

Uso (una sola vez, expand/contract):
    python tools/columnas_es.py
"""

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = os.path.join(ROOT, "schema", "model.yaml")

# Columnas base: nunca se traducen.
BASE = {"id", "uuid", "tenant_id", "created_at", "updated_at", "deleted_at"}

COLUMNAS = {
    "abilities": "habilidades",
    "accepted_at": "aceptado_at",
    "accuracy_m": "precision_m",
    "action": "accion",
    "active": "activo",
    "active_orders": "pedidos_activos",
    "actor_type": "actor_tipo",
    "address_id": "direccion_id",
    "after_json": "json_despues",
    "agent_id": "agente_id",
    "aggregate_id": "agregado_id",
    "aggregate_type": "agregado_tipo",
    "amount_cents": "monto_centavos",
    "app_version": "version_app",
    "appealed_at": "apelado_at",
    "approved_at": "aprobado_at",
    "assigned_to": "asignado_a",
    "attempt": "intento",
    "attempts": "intentos",
    "attendees": "asistentes",
    "attributes": "atributos",
    "auction_id": "subasta_id",
    "audience": "audiencia",
    "author_id": "autor_id",
    "available_at": "disponible_at",
    "avg_delivery_min": "promedio_entrega_min",
    "base_cents": "base_centavos",
    "battery_pct": "bateria_pct",
    "before_json": "json_antes",
    "bidder_id": "postor_id",
    "block_id": "bloque_id",
    "blocked_by": "bloqueado_por",
    "branch_id": "sucursal_id",
    "brand": "marca",
    "business_id": "negocio_id",
    "cancellation_reason": "motivo_cancelacion",
    "cancelled_at": "cancelado_at",
    "captured_at": "capturado_at",
    "cart_id": "carrito_id",
    "category": "categoria",
    "category_id": "categoria_id",
    "channel": "canal",
    "closed_at": "cerrado_at",
    "closes_at": "cierra_at",
    "code": "codigo",
    "code_hash": "hash_codigo",
    "column_name": "columna",
    "columns": "columnas",
    "comment": "comentario",
    "commission_cents": "comision_centavos",
    "completed_at": "completado_at",
    "concurrent_users": "usuarios_concurrentes",
    "condition": "condicion",
    "confidence": "confianza",
    "connection": "conexion",
    "consumed_at": "consumido_at",
    "content": "contenido",
    "created_by": "creado_por",
    "currency": "moneda",
    "current_period_end": "fin_periodo_actual",
    "current_period_start": "inicio_periodo_actual",
    "customer_id": "cliente_id",
    "data_type": "tipo_dato",
    "day": "dia",
    "delivered_at": "entregado_at",
    "deployed_at": "desplegado_at",
    "description": "descripcion",
    "destination_address_id": "direccion_destino_id",
    "detected_at": "detectado_at",
    "dimensions": "dimensiones",
    "discount_cents": "descuento_centavos",
    "distance_m": "distancia_m",
    "due_at": "vence_at",
    "duration_ms": "duracion_ms",
    "duration_s": "duracion_s",
    "email": "correo",
    "email_verified_at": "correo_verificado_at",
    "enabled": "habilitado",
    "ended_at": "terminado_at",
    "ends_at": "termina_at",
    "entity_id": "entidad_id",
    "entity_type": "entidad_tipo",
    "environment": "entorno",
    "error_rate": "tasa_error",
    "event": "evento",
    "event_type": "tipo_evento",
    "events": "eventos",
    "exception": "excepcion",
    "expires_at": "expira_at",
    "external_id": "id_externo",
    "external_reference": "referencia_externa",
    "failed_at": "fallido_at",
    "failure_count": "conteo_fallos",
    "feature": "caracteristica",
    "features": "caracteristicas",
    "fee_cents": "tarifa_centavos",
    "field_id": "campo_id",
    "file_hash": "hash_archivo",
    "file_path": "ruta_archivo",
    "filters": "filtros",
    "from_status": "estado_anterior",
    "granted": "otorgado",
    "gross_cents": "bruto_centavos",
    "heading_deg": "rumbo_deg",
    "held_at": "retenido_at",
    "identifier": "identificador",
    "images": "imagenes",
    "intent": "intencion",
    "interval": "intervalo",
    "invalidated_at": "invalidado_at",
    "invited_at": "invitado_at",
    "invoice_id": "factura_id",
    "ip_hash": "hash_ip",
    "is_primary": "es_principal",
    "issued_at": "emitido_at",
    "item": "elemento",
    "jurisdiction": "jurisdiccion",
    "justification": "justificacion",
    "key": "clave",
    "kind": "clase",
    "label": "etiqueta",
    "language": "idioma",
    "last4": "ultimos4",
    "last_login_at": "ultimo_acceso_at",
    "last_seen_at": "visto_por_ultima_vez_at",
    "last_tested_at": "probado_at",
    "last_used_at": "usado_por_ultima_vez_at",
    "lat": "latitud",
    "latency_ms": "latencia_ms",
    "legacy_user_id": "usuario_heredado_id",
    "legal_name": "razon_social",
    "lessons": "lecciones",
    "level": "nivel",
    "limit_value": "valor_limite",
    "line1": "linea1",
    "lng": "longitud",
    "locale": "idioma_local",
    "location": "ubicacion",
    "logistics_order_id": "pedido_logistico_id",
    "logo_path": "ruta_logo",
    "lot_id": "lote_id",
    "material_path": "ruta_material",
    "max_active_orders": "max_pedidos_activos",
    "max_distance_m": "distancia_max_m",
    "max_redemptions": "canjes_maximos",
    "meta_description": "meta_descripcion",
    "metric": "metrica",
    "min_increment_cents": "incremento_minimo_centavos",
    "min_quantity": "cantidad_minima",
    "moderator_id": "moderador_id",
    "module": "modulo",
    "municipality_id": "municipio_id",
    "name": "nombre",
    "new_base_cents": "nueva_base_centavos",
    "notes": "notas",
    "notification_id": "notificacion_id",
    "number": "numero",
    "offered_at": "ofrecido_at",
    "opened_by": "abierto_por",
    "opens_at": "abre_at",
    "opted_in": "acepta_mensajes",
    "order_id": "pedido_id",
    "orders_count": "conteo_pedidos",
    "origin_address_id": "direccion_origen_id",
    "original_base_cents": "base_original_centavos",
    "owner": "propietario",
    "page_id": "pagina_id",
    "paid_at": "pagado_at",
    "parent_id": "padre_id",
    "passengers": "pasajeros",
    "password_hash": "hash_contrasena",
    "payload": "carga_util",
    "percent": "porcentaje",
    "phone_e164": "telefono",
    "phone_verified_at": "telefono_verificado_at",
    "photos": "fotos",
    "picked_up_at": "recogido_at",
    "placed_at": "realizado_at",
    "platform": "plataforma",
    "policy_version": "version_politica",
    "position": "posicion",
    "price_cents": "precio_centavos",
    "priority": "prioridad",
    "processed_at": "procesado_at",
    "product_id": "producto_id",
    "promotion_id": "promocion_id",
    "provider": "proveedor",
    "provider_token": "token_proveedor",
    "published_at": "publicado_at",
    "purpose": "proposito",
    "push_token": "token_push",
    "quantity": "cantidad",
    "queue": "cola",
    "rate": "tasa",
    "rating": "calificacion",
    "rating_avg": "promedio_calificacion",
    "read_at": "leido_at",
    "reason": "motivo",
    "recorded_at": "registrado_at",
    "reference": "referencia",
    "regression_test": "prueba_regresion",
    "rejection_reason": "motivo_rechazo",
    "release": "liberacion",
    "request_created": "solicitud_creada",
    "request_hash": "hash_solicitud",
    "request_id": "id_solicitud",
    "requested_at": "solicitado_at",
    "required": "obligatorio",
    "resolution": "resolucion",
    "resolved": "resuelto",
    "resolved_at": "resuelto_at",
    "resource": "recurso",
    "responded_at": "respondido_at",
    "response_body": "cuerpo_respuesta",
    "response_code": "codigo_respuesta",
    "result": "resultado",
    "retention_days": "dias_retencion",
    "reviewed_by": "revisado_por",
    "revoked_at": "revocado_at",
    "rider_id": "conductor_id",
    "riders_active": "conductores_activos",
    "role": "rol",
    "root_cause": "causa_raiz",
    "rules": "reglas",
    "scenario": "escenario",
    "scheduled_at": "programado_at",
    "score": "puntaje",
    "search_vector": "vector_busqueda",
    "secret_hash": "hash_secreto",
    "seller_id": "vendedor_id",
    "sequence": "secuencia",
    "series": "serie",
    "service_selected": "servicio_seleccionado",
    "service_type": "tipo_servicio",
    "session_id": "sesion_id",
    "session_token": "token_sesion",
    "settings": "configuracion",
    "settled_at": "liquidado_at",
    "settlement_status": "estado_liquidacion",
    "severity": "severidad",
    "shared": "compartido",
    "size_bytes": "tamano_bytes",
    "sla_due_at": "vence_sla_at",
    "sort_order": "orden",
    "source": "origen",
    "speed_mps": "velocidad_mps",
    "stage": "etapa",
    "started_at": "iniciado_at",
    "starts_at": "inicia_at",
    "starts_geom": "geom_origen",
    "status": "estado",
    "subject_id": "sujeto_id",
    "submission_id": "envio_id",
    "subtotal_cents": "subtotal_centavos",
    "successful": "exitoso",
    "table_name": "tabla",
    "taken_at": "tomado_at",
    "tax_cents": "impuesto_centavos",
    "template_id": "plantilla_id",
    "template_name": "nombre_plantilla",
    "theme": "tema_visual",
    "threshold_met": "umbral_alcanzado",
    "timezone": "zona_horaria",
    "tip_cents": "propina_centavos",
    "title": "titulo",
    "to_status": "estado_nuevo",
    "token_hash": "hash_token",
    "tokens_in": "tokens_entrada",
    "tokens_out": "tokens_salida",
    "tool_used": "herramienta_usada",
    "topic": "tema",
    "total_cents": "total_centavos",
    "trade_name": "nombre_comercial",
    "type": "tipo",
    "unit_price_cents": "precio_unitario_centavos",
    "user_agent": "agente_usuario",
    "user_id": "usuario_id",
    "valid_from": "vigente_desde",
    "valid_to": "vigente_hasta",
    "value": "valor",
    "value_cents": "valor_centavos",
    "variant_id": "variante_id",
    "vehicle_type": "tipo_vehiculo",
    "verified_at": "verificado_at",
    "weekday": "dia_semana",
    "weights": "pesos",
    "winner_id": "ganador_id",
    "winning_bid_id": "puja_ganadora_id",
    "withdraw_reason": "motivo_retiro",
    "withdrawn_at": "retirado_at",
    "zone": "zona",
}

ENUMS = {
    "tenant_status": "estado_inquilino",
    "user_status": "estado_usuario",
    "business_status": "estado_negocio",
    "order_status": "estado_pedido",
    "service_type": "tipo_servicio",
    "vehicle_type": "tipo_vehiculo",
    "payment_status": "estado_pago",
    "invoice_status": "estado_factura",
    "auction_status": "estado_subasta",
    "bid_status": "estado_puja",
    "dispatch_offer_status": "estado_oferta_despacho",
    "notification_status": "estado_notificacion",
    "subscription_status": "estado_suscripcion",
    "content_status": "estado_contenido",
    "document_status": "estado_documento",
    "shift_status": "estado_turno",
    "incident_severity": "severidad_incidente",
    "data_classification": "clasificacion_dato",
    "request_type": "tipo_solicitud",
    "request_status": "estado_solicitud",
}

VALORES = {
    "active": "activo", "suspended": "suspendido", "closed": "cerrado",
    "pending": "pendiente", "blocked": "bloqueado", "deleted": "eliminado",
    "draft": "borrador", "submitted": "enviado", "in_review": "en_revision",
    "approved": "aprobado", "rejected": "rechazado", "quoted": "cotizado",
    "assigned": "asignado", "accepted": "aceptado", "picked_up": "recogido",
    "in_transit": "en_transito", "delivered": "entregado", "cancelled": "cancelado",
    "failed": "fallido", "refunded": "reembolsado", "delivery": "entrega",
    "authorized": "autorizado", "captured": "capturado", "chargeback": "contracargo",
    "issued": "emitida", "paid": "pagada", "void": "anulada", "overdue": "vencida",
    "scheduled": "programada", "settled": "liquidada", "winning": "ganadora",
    "outbid": "superada", "withdrawn": "retirada", "offered": "ofrecida",
    "expired": "expirada", "queued": "en_cola", "sent": "enviada",
    "read": "leida", "trialing": "en_prueba", "past_due": "vencida_suscripcion",
    "published": "publicado", "archived": "archivado", "open": "abierto",
    "auto_closed": "cerrado_auto", "public": "publico", "internal": "interno",
    "confidential": "confidencial", "sensitive": "sensible", "restricted": "restringido",
    "access": "acceso", "rectification": "rectificacion", "erasure": "supresion",
    "objection": "oposicion", "portability": "portabilidad", "received": "recibida",
    "in_progress": "en_proceso", "resolved": "resuelta",
}

# Claves peligrosas: su traduccion solo se aplica dentro de model.yaml o dentro
# de textos entre comillas que empiezan por "Columnas:". En codigo Python
# romperian dicts y llamadas del generador.
PELIGROSAS = {
    "name", "type", "key", "value", "code", "status", "title", "notes", "order_id",
    "columns", "table_name", "column_name", "comment", "result", "action", "event",
    "content", "error", "level", "label", "role", "reference", "version", "module",
    "owner", "position", "priority", "sequence", "sort_order", "source", "stage",
    "attempt", "attempts", "day", "features", "feature", "rules", "request_id",
    "subject_id", "item", "items", "number", "percent", "rate", "score", "shared",
    "settings", "severity", "successful", "required", "resolved", "granted",
    "enabled", "active", "kind", "clave", "section",
}


def _map_columns_inline(text):
    """Traduce `{name: columna, ...}` de model.yaml sin tocar nombres de tabla."""
    def repl(match):
        col = match.group(1)
        return "{name: " + COLUMNAS.get(col, col)
    return re.sub(r"\{name: ([a-z_0-9]+)(?=[,}])", repl, text)


def _map_enums(text):
    for old, new in ENUMS.items():
        text = re.sub(rf"^  {old}:", f"  {new}:", text, flags=re.M)
        text = text.replace(f"enum:{old}", f"enum:{new}")
    return text


def _map_enum_values(text):
    """Solo dentro del bloque `enums:` del YAML."""
    start = text.index("\nenums:")
    end = text.index("\ntables:")
    block = text[start:end]
    for old, new in VALORES.items():
        block = re.sub(rf"(?<=[\[,] ){old}(?=[,\]])", new, block)
        block = re.sub(rf"(?<=[\[,]){old}(?=[,\]])", new, block)
    return text[:start] + block + text[end:]


def migrar_modelo(path=MODEL):
    with open(path, encoding="utf-8", newline="") as fh:
        text = fh.read()

    # 1. columnas dentro de dicts inline
    text = _map_columns_inline(text)
    # 2. enums (nombre y valores)
    text = _map_enums(text)
    text = _map_enum_values(text)
    # 3. valores por defecto de un enum (default: active -> default: activo)
    text = re.sub(r"(default: )([a-z_]+)(?=[,}\n])",
                  lambda m: m.group(1) + VALORES.get(m.group(2), m.group(2)), text)
    # 4. textos de notas: solo claves no peligrosas y con limite de palabra
    def repl_note(match):
        word = match.group(0)
        if word in PELIGROSAS:
            return word
        return COLUMNAS.get(word, word)
    safe = {k: v for k, v in COLUMNAS.items() if k not in PELIGROSAS}
    pattern = re.compile(r"\b(" + "|".join(sorted(map(re.escape, safe), key=len, reverse=True)) + r")\b")
    text = pattern.sub(repl_note, text)
    # 5. sufijo de dinero y convenciones
    text = text.replace("money_suffix: _cents", "money_suffix: _centavos")
    text = text.replace("Dinero siempre en <code>bigint</code>", "Dinero siempre en <code>bigint</code>")

    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"model.yaml actualizado: {len(COLUMNAS)} columnas, {len(ENUMS)} enums")


if __name__ == "__main__":
    migrar_modelo()
