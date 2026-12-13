"""
normalizar_texto_es.py - Pasa los identificadores de columnas al espanol en
los textos que no se generan desde schema/model.yaml (filas del diccionario,
diagramas escritos a mano, guias .md).

Solo toca dos contextos seguros:
  * listas "Columnas: a, b, c." de las fichas de tabla
  * identificadores dentro de <code>...</code> y de `...` (Markdown)

Uso:
    python tools/normalizar_texto_es.py            # aplica
    python tools/normalizar_texto_es.py --dry-run   # solo informa
"""

import glob
import os
import re
import sys

from columnas_es import COLUMNAS, PELIGROSAS

# Palabras que en prosa no son columnas: claves de configuracion de OpenCode,
# variables de entorno del sistema, etc.
NO_COLUMNAS = {"provider", "environment"}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _mapear(token):
    return COLUMNAS.get(token, token)


def _columnas_lista(linea):
    """Traduce 'Columnas: a, b, c' respetando anotaciones tipo 'geom geography(...)'."""
    def repl(match):
        cuerpo = match.group(1)
        # la lista termina en el primer punto seguido de espacio o comilla
        corte = re.search(r"\.(?=\s|$|\")", cuerpo)
        lista, resto = (cuerpo[:corte.start()], cuerpo[corte.start():]) if corte else (cuerpo, "")
        partes = []
        for token in lista.split(", "):
            token = token.strip()
            m = re.match(r"^([a-z_0-9]+)(.*)$", token)
            if m:
                partes.append(_mapear(m.group(1)) + m.group(2))
            else:
                partes.append(token)
        return "Columnas: " + ", ".join(partes) + resto
    return re.sub(r"Columnas: ([^\"<\n]*)", repl, linea)


def _codigo(linea, tag_open="<code>", tag_close="</code>"):
    def repl(match):
        ident = match.group(1).strip()
        if ident in COLUMNAS and ident not in PELIGROSAS and ident not in NO_COLUMNAS:
            return tag_open + COLUMNAS[ident] + tag_close
        return match.group(0)
    return re.sub(re.escape(tag_open) + r"([^<`]{1,40})" + re.escape(tag_close), repl, linea)


def transformar(texto):
    lineas = []
    for linea in texto.split("\n"):
        if "Columnas: " in linea:
            linea = _columnas_lista(linea)
        if "<code>" in linea:
            linea = _codigo(linea)
        if "`" in linea:
            linea = _codigo(linea, "`", "`")
        # El sufijo de dinero va despues del mapeo para no romper la clave.
        linea = linea.replace("_cents", "_centavos")
        lineas.append(linea)
    return "\n".join(lineas)


def main(argv):
    dry = "--dry-run" in argv
    patrones = ["tools/*.py", "prompts/**/*.md", "memory/*.md", "*.md"]
    archivos = []
    for patron in patrones:
        archivos.extend(glob.glob(os.path.join(ROOT, patron), recursive=True))
    excluir = {"columnas_es.py", "normalizar_texto_es.py"}
    cambios = 0
    for ruta in sorted(set(archivos)):
        if os.path.basename(ruta) in excluir:
            continue
        with open(ruta, encoding="utf-8", newline="") as fh:
            original = fh.read()
        nuevo = transformar(original)
        if nuevo != original:
            cambios += 1
            if not dry:
                with open(ruta, "w", encoding="utf-8", newline="") as fh:
                    fh.write(nuevo)
            print("  ·", os.path.relpath(ruta, ROOT))
    print(f"{cambios} archivos {'por cambiar' if dry else 'actualizados'}")


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main(sys.argv[1:])
