#!/usr/bin/env python3
"""Cuaderno: preguntas a tus propios documentos, sin internet.

    python cuaderno.py                      abre la página en el navegador
    python cuaderno.py "cómo hago atole"    pregunta desde la terminal

Pon tus archivos (.pdf .md .txt) en la carpeta `fuentes`. La IA solo puede contestar con lo que
haya ahí, y el programa comprueba sus citas contra el documento antes de darlas por buenas.
"""
import argparse
import html
import json
import logging
import os
import re
import sqlite3
import sys
import threading
import unicodedata
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTOR = "http://127.0.0.1:8080/v1/chat/completions"
EXTENSIONES = (".pdf", ".md", ".txt")
TAM = 1100  # caracteres por fragmento
CUANTOS = 3

VACIAS = set("a al algo como con cual cuando cuanto cuanta de del donde el ella en es esa ese esta este hay la las "
             "le lo los me mi mis muy no o para pero por porque que se si sin sobre su sus te tengo tiene un una uno "
             "y ya yo hago hacer hace puedo debo doy dar les mas quiero receta preparo prepara preparar lleva".split())

INSTRUCCION = (
    "Contestas SOLO con lo que digan los fragmentos numerados. No uses nada que sepas por tu cuenta. "
    "Primero llena 'citas' copiando palabra por palabra las frases del fragmento que responden. "
    "Después escribe 'respuesta' en español, en pasos cortos, usando solo esas frases. "
    "Incluye TODOS los pasos, cantidades y advertencias del fragmento que responde; no omitas ninguno. "
    "Si los fragmentos no responden la pregunta, deja 'citas' vacía y 'respuesta' vacía.")

ESQUEMA = {
    "type": "object",
    "properties": {
        "citas": {"type": "array", "maxItems": 8, "items": {
            "type": "object", "properties": {"fragmento": {"type": "integer"}, "texto": {"type": "string"}},
            "required": ["fragmento", "texto"]}},
        "respuesta": {"type": "string"},
    },
    "required": ["citas", "respuesta"],
}


# ---------- lectura de documentos ----------

def carpeta_fuentes():
    vecina = os.path.join(AQUI, "..", "fuentes")
    return os.path.abspath(vecina if os.path.isdir(vecina) else os.path.join(AQUI, "fuentes"))


def _pypdf():
    for extra in (os.path.join(AQUI, "vendor"), os.path.join(AQUI, "..", "programas", "vendor")):
        if os.path.isdir(extra) and extra not in sys.path:
            sys.path.append(extra)
    import pypdf
    logging.getLogger("pypdf").setLevel(logging.ERROR)  # avisos de tipografías que no afectan al texto
    return pypdf


def partir(texto, tam=TAM):
    """Fragmentos de tamaño parecido sin cortar líneas."""
    salida, actual = [], ""
    for linea in texto.splitlines():
        while len(linea) > tam:
            corte = linea.rfind(" ", 0, tam)
            corte = corte if corte > 0 else tam
            if actual:
                salida.append(actual)
                actual = ""
            salida.append(linea[:corte])
            linea = linea[corte:].lstrip()
        if actual and len(actual) + len(linea) + 1 > tam:
            salida.append(actual)
            actual = ""
        actual = f"{actual}\n{linea}" if actual else linea
    if actual.strip():
        salida.append(actual)
    return [t.strip() for t in salida if t.strip()]


def leer(ruta):
    """[(lugar, texto)] donde lugar es 'pág. 3' o el título de la sección."""
    if ruta.lower().endswith(".pdf"):
        lector = _pypdf().PdfReader(ruta)
        return [(f"pág. {n}", t) for n, pag in enumerate(lector.pages, 1) for t in partir(pag.extract_text() or "")]
    with open(ruta, encoding="utf-8", errors="replace") as f:
        lineas = f.read().splitlines()
    salida, padre, titulo, bloque = [], "", "", []

    def cerrar():
        lugar = " > ".join(x for x in (padre, titulo) if x) or "inicio"
        for t in partir("\n".join(bloque)):
            salida.append((lugar, f"{titulo or padre}\n{t}" if (titulo or padre) else t))

    for linea in lineas:
        if linea.startswith("## "):
            cerrar()
            padre, titulo, bloque = linea[3:].strip(), "", []
        elif linea.startswith("### "):
            cerrar()
            titulo, bloque = linea[4:].strip(), []
        else:
            bloque.append(linea)
    cerrar()
    return salida


# ---------- índice ----------

def abrir_indice(ruta_db):
    db = sqlite3.connect(ruta_db, timeout=30)
    db.executescript("""
        CREATE TABLE IF NOT EXISTS archivo(nombre TEXT PRIMARY KEY, firma TEXT, aviso TEXT);
        CREATE VIRTUAL TABLE IF NOT EXISTS trozo USING fts5(
            texto, nombre UNINDEXED, lugar UNINDEXED, tokenize = 'unicode61 remove_diacritics 2');
    """)
    return db


def indexar(fuentes, db, decir=print):
    """Pone al día el índice. Devuelve {nombre: aviso} de lo que no se pudo leer."""
    presentes = {}
    for carpeta, _, archivos in os.walk(fuentes):
        for a in archivos:
            if a.lower().endswith(EXTENSIONES):
                ruta = os.path.join(carpeta, a)
                info = os.stat(ruta)
                presentes[os.path.relpath(ruta, fuentes).replace(os.sep, "/")] = f"{info.st_size}-{int(info.st_mtime)}"
    conocidos = dict(db.execute("SELECT nombre, firma FROM archivo"))
    for nombre in set(conocidos) - set(presentes):
        db.execute("DELETE FROM trozo WHERE nombre = ?", (nombre,))
        db.execute("DELETE FROM archivo WHERE nombre = ?", (nombre,))
    for nombre, firma in sorted(presentes.items()):
        if conocidos.get(nombre) == firma:
            continue
        decir(f"Leyendo {nombre} ...")
        db.execute("DELETE FROM trozo WHERE nombre = ?", (nombre,))
        aviso = ""
        try:
            trozos = leer(os.path.join(fuentes, nombre))
            db.executemany("INSERT INTO trozo(texto, nombre, lugar) VALUES (?,?,?)",
                           [(t, nombre, lugar) for lugar, t in trozos])
            if not trozos:
                aviso = "no tiene texto (¿es una foto o un escaneo?)"
        except ImportError:
            aviso = "falta pypdf para leer PDF"
            firma = ""  # reintentar la próxima vez
        except Exception as error:  # un PDF dañado no debe tumbar el resto
            aviso = f"no se pudo leer: {error}"[:200]
        db.execute("INSERT OR REPLACE INTO archivo VALUES (?,?,?)", (nombre, firma, aviso))
        db.commit()
    db.commit()
    return dict(db.execute("SELECT nombre, aviso FROM archivo WHERE aviso <> ''"))


def normalizar(texto):
    sin = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in sin if not unicodedata.combining(c))


def terminos(pregunta):
    hallados = [p for p in re.findall(r"[a-z0-9]{2,}", normalizar(pregunta)) if p not in VACIAS]
    return list(dict.fromkeys(hallados))


def raiz(termino):
    return termino[:5] if len(termino) > 5 else termino


def buscar(db, pregunta, cuantos=CUANTOS):
    """Fragmentos [(nombre, lugar, texto)] que comparten suficientes palabras con la pregunta."""
    claves = terminos(pregunta)
    if not claves:
        return []
    consulta = " OR ".join(f'"{raiz(t)}"*' for t in claves)
    filas = db.execute("SELECT nombre, lugar, texto FROM trozo WHERE trozo MATCH ? ORDER BY bm25(trozo) LIMIT 40",
                       (consulta,)).fetchall()
    minimo = max(1, (len(claves) + 1) // 2)
    puntuadas = []
    for orden, (nombre, lugar, texto) in enumerate(filas):
        plano = normalizar(f"{lugar} {texto}")
        cubiertas = sum(bool(re.search(r"\b" + re.escape(raiz(t)), plano)) for t in claves)
        titulo = sum(bool(re.search(r"\b" + re.escape(raiz(t)), normalizar(lugar))) for t in claves)
        if cubiertas >= minimo:
            puntuadas.append((-(cubiertas + titulo), orden, (nombre, lugar, texto)))
    mejores = sorted(puntuadas)[:cuantos]
    # solo lo casi tan pertinente como lo mejor: menos ruido para el modelo y respuesta más rápida
    return [fila for puntos, _, fila in mejores if puntos <= mejores[0][0] + 1]


# ---------- respuesta comprobada ----------

NUMERO_DE_PASO = re.compile(r"(?m)(?:^|(?<=[.:!?]))[ \t]*\d{1,2}[.)][ \t]+")


def _plano(texto):
    """Para comparar citas: sin acentos, sin números de lista ni marcas de formato y con espacios simples."""
    limpio = re.sub(r"[*_`|#>\[\]]", " ", NUMERO_DE_PASO.sub(" ", normalizar(texto).replace("*", "")))
    return " ".join(limpio.split()).strip(" .,;:\"'-")


# inicio de palabra -> unidad; lo que no esté aquí no se trata como unidad
UNIDADES = {"seg": "s", "minu": "min", "min": "min", "hora": "h", "dia": "dia", "dias": "dia", "sema": "sem",
            "mes": "mes", "litr": "l", "l": "l", "ml": "ml", "mili": "ml", "g": "g", "gr": "g", "gram": "g",
            "kg": "kg", "kilo": "kg", "mg": "mg", "taza": "taza", "cuch": "cuch", "gota": "gota", "cm": "cm",
            "mm": "mm", "m": "m", "metr": "m", "grad": "°", "°": "°", "%": "%", "v": "v", "w": "w", "a": ""}


def _cifras(texto):
    """Pares (número, unidad), para que '12 minutos' no pase por '12 horas'."""
    limpio = re.sub(r"\[\d+\]", " ", NUMERO_DE_PASO.sub(" ", normalizar(texto).replace("*", "")))
    pares = re.findall(r"(\d+(?:[.,]\d+)?)[ \t]*([a-z%°]*)", limpio)
    return {(n.replace(",", "."), UNIDADES.get(palabra[:4], "")) for n, palabra in pares}


def _lugar(texto, fragmentos):
    """Índice del fragmento que contiene `texto` palabra por palabra, o None."""
    buscado = _plano(texto)
    if len(buscado) < 8:
        return None
    return next((i for i, (_, _, t) in enumerate(fragmentos) if buscado in _plano(t)), None)


def omitidos(respuesta, fragmentos, usados):
    """Pasos numerados de los fragmentos citados que la respuesta no recoge. No confía en el modelo."""
    dicho = {raiz(t) for t in terminos(respuesta)}
    faltan = []
    for i in sorted(usados):
        fuera, dentro = [], 0
        for paso in re.findall(r"(?m)^[ \t]*\d{1,2}[.)][ \t]+(.+)$", fragmentos[i][2]):
            claves = {raiz(t) for t in terminos(paso)}
            if claves and len(claves & dicho) < len(claves) / 2:
                fuera.append(paso.replace("*", "").strip())
            else:
                dentro += 1
        if dentro:  # si no recogió ningún paso, contestó un dato suelto: no es un procedimiento a medias
            faltan += fuera
    return faltan


def comprobar(salida, fragmentos, pregunta=""):
    """Decide si la salida del modelo está respaldada. No confía en lo que el modelo diga de sí mismo."""
    respuesta = str(salida.get("respuesta", "")).strip()
    buenas, malas = [], []
    for cita in salida.get("citas") or []:
        texto = str(cita.get("texto", ""))
        lugar = _lugar(texto, fragmentos)
        if lugar is None:
            malas.append(texto)
        else:
            buenas.append((lugar, texto))
    if not salida.get("citas") and respuesta:
        # sin citas, pero si TODAS las frases de la respuesta están en las fuentes, la respuesta es la cita
        frases = [x for x in re.split(r"(?<=[.!?])\s+|\n+", NUMERO_DE_PASO.sub("\n", respuesta)) if len(_plano(x)) >= 8]
        lugares = [_lugar(x, fragmentos) for x in frases]
        if frases and None not in lugares:
            buenas = list(zip(lugares, frases))
    if not salida.get("citas") and not respuesta:
        estado, sobran = "no_esta", set()
    else:
        respaldo = _cifras(" ".join(t for _, t in buenas)) | _cifras(pregunta)
        numeros = {n for n, _ in respaldo}
        sobran = {(n, u) for n, u in _cifras(respuesta) if n not in numeros or (u and (n, u) not in respaldo)}
        estado = "comprobada" if buenas and respuesta and not malas and not sobran else "dudosa"
    faltan = omitidos(respuesta, fragmentos, {i for i, _ in buenas}) if respuesta else []
    return {"estado": estado, "respuesta": respuesta, "citas": buenas, "citas_falsas": malas,
            "cifras_sin_respaldo": sorted(f"{n} {p}".strip() for n, p in sobran), "omitidos": faltan}


def pedir(pregunta, fragmentos, motor=MOTOR):
    texto = "\n\n".join(f"[{i}] ({n}, {lugar})\n{t}" for i, (n, lugar, t) in enumerate(fragmentos, 1))
    cuerpo = json.dumps({
        "messages": [{"role": "system", "content": INSTRUCCION},
                     {"role": "user", "content": f"{texto}\n\nPregunta: {pregunta}"}],
        "temperature": 0, "max_tokens": 900,
        "chat_template_kwargs": {"enable_thinking": False},
        "response_format": {"type": "json_schema", "json_schema": {"name": "respuesta", "schema": ESQUEMA}},
    }).encode()
    peticion = urllib.request.Request(motor, data=cuerpo, headers={"Content-Type": "application/json"})
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(peticion, timeout=900) as r:
        contenido = json.load(r)["choices"][0]["message"]["content"]
    try:
        salida = json.loads(contenido)
        return salida if isinstance(salida, dict) else {"citas": [], "respuesta": contenido}
    except ValueError:  # respuesta cortada o sin formato: nunca se da por comprobada
        return {"citas": [], "respuesta": contenido}


def preguntar(db, pregunta, motor=MOTOR):
    fragmentos = buscar(db, pregunta)
    base = {"fragmentos": fragmentos, "respuesta": "", "citas": [], "citas_falsas": [], "cifras_sin_respaldo": [],
            "omitidos": []}
    if not fragmentos:
        return {**base, "estado": "no_esta"}
    try:
        salida = pedir(pregunta, fragmentos, motor)
    except (OSError, KeyError, ValueError):
        return {**base, "estado": "sin_motor"}
    return {**base, **comprobar(salida, fragmentos, pregunta)}


AVISOS = {
    "comprobada": "Las citas sí están en tus fuentes. Puede faltar algo: lee el texto de abajo.",
    "dudosa": "NO COMPROBADA: la IA dijo algo que no pude encontrar en tus fuentes. Guíate solo por los textos.",
    "no_esta": "No está en tus fuentes.",
    "sin_motor": "El motor de IA no responde (tarda cerca de un minuto en cargar). Abajo están los textos.",
}


# ---------- página ----------

PAGINA = """<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Cuaderno</title><style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:46rem;margin:0 auto;padding:1rem;color:#1a1a1a;background:#fff}}
input[type=text]{{width:100%;font:inherit;padding:.6rem;box-sizing:border-box}}
button{{font:inherit;padding:.5rem 1rem;margin-top:.5rem}}
.aviso{{padding:.6rem .8rem;border-left:5px solid #888;background:#f2f2f2;margin:1rem 0}}
.comprobada{{border-color:#1b7f3b;background:#e9f6ec}}.dudosa{{border-color:#b3261e;background:#fdecea}}
.texto{{white-space:pre-wrap;border:1px solid #ddd;padding:.6rem;margin:.3rem 0 1rem;font-size:.92rem}}
mark{{background:#ffe27a}}small{{color:#555}}</style></head><body>
<h1>Cuaderno</h1>
<form method="get" action="/"><input type="text" name="p" value="{pregunta}" placeholder="Pregunta a tus fuentes" autofocus>
<button>Preguntar</button></form>
{cuerpo}
<hr><small>{total} fuentes en <code>{carpeta}</code>. Copia ahí tus PDF, MD o TXT y <a href="/reindexar">vuelve a leer</a>.{avisos}</small>
</body></html>"""


def resaltar(texto, citas):
    """HTML del fragmento con las frases citadas marcadas."""
    seguro = html.escape(texto)
    for cita in citas:
        partes = [re.escape(html.escape(p)) for p in cita.split()]
        if partes:
            seguro = re.sub(r"\s+".join(partes), lambda m: f"<mark>{m.group(0)}</mark>", seguro, count=1, flags=re.I)
    return seguro


def resultado_html(r):
    partes = [f'<div class="aviso {r["estado"]}">{html.escape(AVISOS[r["estado"]])}</div>']
    if r["respuesta"] and r["estado"] in ("comprobada", "dudosa"):
        cuerpo = f'<div class="texto">{html.escape(r["respuesta"])}</div>'
        if r["estado"] == "dudosa":
            cuerpo = f"<details><summary>Ver lo que dijo la IA (no confiable)</summary>{cuerpo}</details>"
        partes.append(cuerpo)
    if r["omitidos"]:
        lista = "".join(f"<li>{html.escape(p)}</li>" for p in r["omitidos"])
        partes.append(f'<div class="aviso dudosa"><b>Pasos de tu documento que la IA omitió:</b><ul>{lista}</ul></div>')
    if r["cifras_sin_respaldo"]:
        partes.append(f'<p>Cifras que no están en las citas: {html.escape(", ".join(r["cifras_sin_respaldo"]))}</p>')
    if r["fragmentos"]:
        partes.append("<h2>En tus fuentes</h2>")
    for i, (nombre, lugar, texto) in enumerate(r["fragmentos"]):
        pagina = re.match(r"pág\. (\d+)", lugar)
        enlace = "/fuente?f=" + urllib.parse.quote(nombre) + (f"#page={pagina.group(1)}" if pagina else "")
        citas = [c for j, c in r["citas"] if j == i]
        partes.append(f'<b>[{i + 1}]</b> <a href="{html.escape(enlace)}">{html.escape(nombre)}</a> · '
                      f'{html.escape(lugar)}<div class="texto">{resaltar(texto, citas)}</div>')
    return "".join(partes)


def crear_servidor(fuentes, ruta_db, motor, puerto):
    candado = threading.Lock()

    class Pagina(BaseHTTPRequestHandler):
        def enviar(self, codigo, cuerpo, tipo="text/html; charset=utf-8"):
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_GET(self):
            # solo se atiende a esta misma computadora, aunque otra página intente redirigir aquí
            if self.headers.get("Host", "").split(":")[0] not in ("127.0.0.1", "localhost"):
                return self.enviar(403, b"prohibido", "text/plain")
            url = urllib.parse.urlsplit(self.path)
            q = urllib.parse.parse_qs(url.query)
            db = abrir_indice(ruta_db)
            try:
                nombres = [n for (n,) in db.execute("SELECT nombre FROM archivo")]
                if url.path == "/fuente":
                    nombre = q.get("f", [""])[0]
                    if nombre not in nombres:  # solo archivos indexados: sin rutas arbitrarias
                        return self.enviar(404, b"no existe", "text/plain")
                    with open(os.path.join(fuentes, nombre), "rb") as f:
                        tipo = "application/pdf" if nombre.lower().endswith(".pdf") else "text/plain; charset=utf-8"
                        return self.enviar(200, f.read(), tipo)
                if url.path == "/reindexar":
                    with candado:
                        indexar(fuentes, db)
                    self.send_response(303)
                    self.send_header("Location", "/")
                    self.end_headers()
                    return None
                if url.path != "/":
                    return self.enviar(404, b"no existe", "text/plain")
                pregunta = q.get("p", [""])[0].strip()[:500]
                cuerpo = ""
                if pregunta:
                    with candado:
                        cuerpo = resultado_html(preguntar(db, pregunta, motor))
                avisos = "".join(f"<br>{html.escape(n)}: {html.escape(a)}" for n, a in
                                 db.execute("SELECT nombre, aviso FROM archivo WHERE aviso <> ''"))
                pagina = PAGINA.format(pregunta=html.escape(pregunta), cuerpo=cuerpo, total=len(nombres),
                                       carpeta=html.escape(fuentes), avisos=avisos)
                return self.enviar(200, pagina.encode())
            finally:
                db.close()

        def log_message(self, *a):
            pass

    return ThreadingHTTPServer(("127.0.0.1", puerto), Pagina)


def main(argv=None):
    p = argparse.ArgumentParser(description="Pregunta a tus documentos")
    p.add_argument("pregunta", nargs="*")
    p.add_argument("--fuentes", default=carpeta_fuentes())
    p.add_argument("--indice", default=None)
    p.add_argument("--motor", default=MOTOR)
    p.add_argument("--puerto", type=int, default=8765)
    p.add_argument("--abrir", action="store_true", help="abrir el navegador")
    a = p.parse_args(argv)
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(errors="replace")  # la consola de Windows no tiene todos los signos
    os.makedirs(a.fuentes, exist_ok=True)
    ruta_db = a.indice or os.path.join(a.fuentes, ".indice.db")
    db = abrir_indice(ruta_db)
    for nombre, aviso in indexar(a.fuentes, db).items():
        print(f"Aviso, {nombre}: {aviso}")
    if a.pregunta:
        r = preguntar(db, " ".join(a.pregunta), a.motor)
        print(AVISOS[r["estado"]])
        if r["estado"] == "comprobada":
            print("\n" + r["respuesta"])
        for paso in r["omitidos"]:
            print(f"OMITIÓ: {paso}")
        for i, (nombre, lugar, texto) in enumerate(r["fragmentos"], 1):
            print(f"\n[{i}] {nombre} · {lugar}\n{texto}")
        return 0
    db.close()
    servidor = crear_servidor(a.fuentes, ruta_db, a.motor, a.puerto)
    direccion = f"http://127.0.0.1:{servidor.server_port}/"
    print(f"Cuaderno en {direccion}  (cierra con Ctrl+C)")
    if a.abrir or argv is None and len(sys.argv) == 1:
        webbrowser.open(direccion)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
