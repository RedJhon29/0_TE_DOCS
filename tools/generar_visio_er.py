"""
generar_visio_er.py - Genera el diagrama entidad-relación dentro del archivo
Visio del proyecto desde schema/model.yaml (fuente única del modelo).

Uso:
    python tools/generar_visio_er.py

Salida:
    Diagrama iniciar de boceto de la base de datos.vsdx (se reescribe la página 1
    con las 108 tablas y las 112 relaciones FK del modelo).
"""
import math
import os
import zipfile
from xml.sax.saxutils import escape

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = os.path.join(ROOT, "schema", "model.yaml")
VSDX = os.path.join(ROOT, "Diagrama iniciar de boceto de la base de datos.vsdx")

COLS = 7
BOX_W = 4.25
BOX_H = 2.95
MARGIN = 0.6
TITLE_H = 0.9
NS = "http://schemas.microsoft.com/office/visio/2012/main"


def _n(v):
    return f"{v:.6f}".rstrip("0").rstrip(".")


def _shape_header(sid, pin_x, pin_y, width, height, line_color="#2F5597",
                  fill="#EAF1FB", fill_pattern=1, line_weight=0.01):
    return (
        f'<Shape ID="{sid}" Type="Shape" LineStyle="0" FillStyle="0" TextStyle="0">'
        f'<Cell N="PinX" V="{_n(pin_x)}"/><Cell N="PinY" V="{_n(pin_y)}"/>'
        f'<Cell N="Width" V="{_n(width)}"/><Cell N="Height" V="{_n(height)}"/>'
        f'<Cell N="LocPinX" V="{_n(width / 2)}"/><Cell N="LocPinY" V="{_n(height / 2)}"/>'
        f'<Cell N="LineWeight" V="{line_weight}"/><Cell N="LineColor" V="{line_color}"/>'
        f'<Cell N="LinePattern" V="1"/><Cell N="FillForegnd" V="{fill}"/>'
        f'<Cell N="FillPattern" V="{fill_pattern}"/><Cell N="ShapeShdwShow" V="0"/>'
    )


def rect_shape(sid, pin_x, pin_y, width, height, text,
               line_color="#2F5597", fill="#EAF1FB", font_size=0.085):
    return (
        _shape_header(sid, pin_x, pin_y, width, height, line_color, fill)
        + '<Section N="Character"><Row IX="0">'
        f'<Cell N="Size" V="{font_size}"/><Cell N="Color" V="#16202E"/>'
        '<Cell N="Font" V="Calibri"/></Row></Section>'
        '<Section N="Paragraph"><Row IX="0"><Cell N="HorzAlign" V="0"/>'
        '<Cell N="SpLine" V="-1.15"/></Row></Section>'
        '<Section N="Geometry" IX="0">'
        f'<Row T="MoveTo" IX="1"><Cell N="X" V="0" F="0"/><Cell N="Y" V="0" F="0"/></Row>'
        f'<Row T="LineTo" IX="2"><Cell N="X" V="{_n(width)}" F="Width"/><Cell N="Y" V="0" F="0"/></Row>'
        f'<Row T="LineTo" IX="3"><Cell N="X" V="{_n(width)}" F="Width"/><Cell N="Y" V="{_n(height)}" F="Height"/></Row>'
        f'<Row T="LineTo" IX="4"><Cell N="X" V="0" F="0"/><Cell N="Y" V="{_n(height)}" F="Height"/></Row>'
        f'<Row T="LineTo" IX="5"><Cell N="X" V="0" F="0"/><Cell N="Y" V="0" F="0"/></Row>'
        '</Section>'
        f'<Text>{escape(text)}</Text></Shape>'
    )


def line_shape(sid, x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    return (
        '<Shape ID="%d" Type="Shape" LineStyle="0" FillStyle="0" TextStyle="0">'
        '<Cell N="PinX" V="%s"/><Cell N="PinY" V="%s"/>'
        '<Cell N="Width" V="0.01"/><Cell N="Height" V="0.01"/>'
        '<Cell N="LocPinX" V="0"/><Cell N="LocPinY" V="0"/>'
        '<Cell N="LineWeight" V="0.006"/><Cell N="LineColor" V="#9BB7D4"/>'
        '<Cell N="LinePattern" V="1"/><Cell N="FillPattern" V="0"/>'
        '<Cell N="ShapeShdwShow" V="0"/>'
        '<Section N="Geometry" IX="0">'
        f'<Row T="MoveTo" IX="1"><Cell N="X" V="0"/><Cell N="Y" V="0"/></Row>'
        f'<Row T="LineTo" IX="2"><Cell N="X" V="{_n(dx)}"/><Cell N="Y" V="{_n(dy)}"/></Row>'
        '</Section></Shape>' % (sid, _n(x1), _n(y1))
    )


def build():
    model = yaml.safe_load(open(MODEL, encoding="utf-8"))
    tables = model["tables"]
    schema_order = list(model.get("schemas", {}).keys())
    order = {s: i for i, s in enumerate(schema_order)}
    tables = sorted(tables, key=lambda t: (order.get(t["name"].split(".")[0], 99), t["name"]))

    rows = int(math.ceil(len(tables) / COLS))
    page_w = MARGIN * 2 + COLS * BOX_W
    page_h = MARGIN * 2 + TITLE_H + rows * BOX_H

    pos = {}
    for idx, t in enumerate(tables):
        c, r = idx % COLS, idx // COLS
        x = MARGIN + c * BOX_W + BOX_W / 2
        y = page_h - MARGIN - TITLE_H - r * BOX_H - BOX_H / 2
        pos[t["name"]] = (x, y)

    shapes = []
    sid = 1

    # Título
    shapes.append(rect_shape(
        sid, page_w / 2, page_h - MARGIN - TITLE_H / 2 + 0.15,
        page_w - MARGIN * 2, 0.55,
        "Diagrama Entidad-Relación — Servicio Express Thimpson v2.5.0\n"
        f"{len(tables)} tablas · {len(model.get('schemas', {}))} esquemas · "
        "generado desde schema/model.yaml · líneas = relaciones FK",
        line_color="#FFFFFF", fill="#FFFFFF", font_size=0.16))
    sid += 1

    # Líneas de relación (se dibujan primero para quedar detrás de las cajas)
    for t in tables:
        x1, y1 = pos[t["name"]]
        for col in t["columns"]:
            fk = col.get("fk")
            if not fk or fk not in pos:
                continue
            x2, y2 = pos[fk]
            shapes.append(line_shape(sid, x1, y1, x2, y2))
            sid += 1

    # Cajas de entidades
    for t in tables:
        x, y = pos[t["name"]]
        lines = [t["name"].upper()]
        for col in t["columns"]:
            marks = []
            if col.get("key") == "pk":
                marks.append("PK")
            if col.get("fk"):
                marks.append("FK")
            if col.get("unique"):
                marks.append("UK")
            prefix = f"[{'/'.join(marks)}] " if marks else ""
            ctype = str(col.get("type", ""))
            fk_note = f" -> {col['fk']}" if col.get("fk") else ""
            line = f"{prefix}{col['name']}: {ctype}{fk_note}"
            if len(line) > 56:
                line = line[:53] + "..."
            lines.append(line)
        shapes.append(rect_shape(sid, x, y, BOX_W - 0.16, BOX_H - 0.14,
                                 "\n".join(lines), font_size=0.078))
        sid += 1

    page_contents = (
        "<?xml version='1.0' encoding='utf-8' ?>\n"
        f"<PageContents xmlns='{NS}' "
        "xmlns:r='http://schemas.openxmlformats.org/officeDocument/2006/relationships' "
        "xml:space='preserve'><Shapes>"
        + "".join(shapes) + "</Shapes></PageContents>"
    )

    # pages.xml: actualizar tamaño y centro de vista de la página 1
    with zipfile.ZipFile(VSDX, "r") as zin:
        items = {n: zin.read(n) for n in zin.namelist()}

    pages = items["visio/pages/pages.xml"].decode("utf-8")
    import re
    pages = re.sub(r'(<Cell N=\'PageWidth\' V=\')[^\']*(\')', rf'\g<1>{_n(page_w)}\g<2>', pages)
    pages = re.sub(r'(<Cell N=\'PageHeight\' V=\')[^\']*(\')', rf'\g<1>{_n(page_h)}\g<2>', pages)
    pages = re.sub(r'(ViewCenterX=\')[^\']*(\')', rf'\g<1>{_n(page_w / 2)}\g<2>', pages)
    pages = re.sub(r'(ViewCenterY=\')[^\']*(\')', rf'\g<1>{_n(page_h / 2)}\g<2>', pages)
    pages = re.sub(r"(ViewScale=')[^']*(')", r"\g<1>0.18\g<2>", pages)
    pages = pages.replace("NameU='Page-1' Name='Página-1'",
                          "NameU='ER Thimpson Express' Name='Diagrama ER'")
    items["visio/pages/pages.xml"] = pages.encode("utf-8")
    items["visio/pages/page1.xml"] = page_contents.encode("utf-8")

    tmp = VSDX + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in items.items():
            zout.writestr(name, data)
    os.replace(tmp, VSDX)
    print(f"Visio ER generado: {len(tables)} tablas, {sid - 1 - len(tables) - 1} relaciones, "
          f"página {page_w:.1f} x {page_h:.1f} in")


if __name__ == "__main__":
    build()
