#!/usr/bin/env python3
"""Pregunta a tus manuales, sin internet. Solo biblioteca estándar.

    python preguntar.py "me mordió un perro"            muestra las secciones del manual
    python preguntar.py --ia "me mordió un perro"       además pide un resumen al modelo local

Para --ia, antes arranca el modelo en otra ventana (ver biblioteca/LEEME.md):
    llamafile --server -m Qwen3.5-4B-Q4_K_M.gguf --port 8080 --jinja

El texto del manual manda. La IA se equivoca, y lo dice con seguridad.
"""
import argparse
import glob
import json
import math
import os
import re
import sys
import unicodedata
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = "http://127.0.0.1:8080/v1/chat/completions"

VACIAS = set("a al algo como con cual cuando de del donde el ella en es esa ese esta este hay he la las le lo los "
             "me mi mis muy no o para pero por porque que se si sin sobre su sus te tengo tiene tu un una uno y ya "
             "yo hago hacer hace puedo debo doy dar le les mas cerca dentro esta estoy fue son ser "
             "uso usar cuanto cuanta cuales".split())

SINONIMOS = {
    "mareo": "monoxido", "mareado": "monoxido", "humo": "monoxido", "anafre": "monoxido", "brasero": "monoxido",
    "mordio": "mordida", "morder": "mordida", "perro": "mordida rabia", "gato": "mordida rabia", "culebra": "vibora", "serpiente": "vibora",
    "cloro": "desinfectar agua", "potabilizar": "desinfectar agua", "beber": "agua",
    "ahoga": "atragantado", "atraganto": "atragantado", "desmayo": "respira reanimacion",
    "corte": "sangrado herida", "sangra": "sangrado", "quemo": "quemadura", "hongo": "silvestres hongos",
    "led": "ohm resistencia", "resistencia": "ohm", "hueso": "fractura", "roto": "fractura",
}

INSTRUCCION = ("Eres un ayudante que responde en español, breve y en pasos. Usa SOLO el texto del manual que se "
               "te da. Si el texto no lo responde, di: 'El manual no lo dice'. No inventes dosis ni cantidades.")


def normalizar(texto):
    sin = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in sin if not unicodedata.combining(c))


def palabras(texto):
    # las primeras 5 letras bastan para juntar curtir/curtido, hongo/hongos
    return [p[:5] for p in re.findall(r"[a-z0-9]{2,}", normalizar(texto)) if p not in VACIAS]


def secciones(rutas):
    """[(archivo, título, texto)] partiendo en los encabezados ## y ###."""
    salida = []
    for ruta in rutas:
        with open(ruta, encoding="utf-8") as f:
            contenido = f.read()
        padre, titulo, lineas = "", "", []

        def cerrar():
            cuerpo = "\n".join(lineas).strip()
            if cuerpo:
                nombre = f"{padre} > {titulo}" if titulo and padre else titulo or padre
                salida.append((os.path.basename(ruta), nombre, cuerpo))

        for linea in contenido.splitlines():
            if linea.startswith("## "):
                cerrar()
                padre, titulo, lineas = linea[3:].strip(), "", []
            elif linea.startswith("### "):
                cerrar()
                titulo, lineas = linea[4:].strip(), []
            else:
                lineas.append(linea)
        cerrar()
    return salida


def buscar(pregunta, todas, cuantas=2):
    """Las secciones más relacionadas; lista vacía si nada coincide."""
    consulta = {p: 1.0 for p in palabras(pregunta)}
    claves = {palabras(k)[0]: v for k, v in SINONIMOS.items() if palabras(k)}
    for palabra in list(consulta):  # las señales de peligro pesan más que el resto de la frase
        for extra in palabras(claves.get(palabra, "")):
            consulta[extra] = 4.0
    docs = [(set(palabras(titulo)), palabras(cuerpo)) for _, titulo, cuerpo in todas]
    n = len(docs)
    frecuencia = {p: sum(p in t or p in c for t, c in docs) for p in consulta}
    puntajes = []
    for i, (titulo, cuerpo) in enumerate(docs):
        total = 0.0
        for p in consulta:
            veces = cuerpo.count(p)
            if not veces and p not in titulo:
                continue
            peso = consulta[p] * math.log(1 + n / frecuencia[p])
            total += peso * (veces / (veces + 1.5) + (2.0 if p in titulo else 0.0))
        if total:
            puntajes.append((total, i))
    puntajes.sort(key=lambda x: (-x[0], x[1]))
    # la segunda sección solo entra si es casi tan pertinente: mezclar temas confunde al modelo
    return [todas[i] for t, i in puntajes[:cuantas] if t >= 0.6 * puntajes[0][0]]


def resumir(pregunta, halladas, url=SERVIDOR):
    texto = "\n\n".join(f"[{t}]\n{c}" for _, t, c in halladas)[:6000]
    cuerpo = json.dumps({
        "messages": [{"role": "system", "content": INSTRUCCION},
                     {"role": "user", "content": f"Texto del manual:\n{texto}\n\nPregunta: {pregunta}"}],
        "temperature": 0.1, "max_tokens": 350,
        "chat_template_kwargs": {"enable_thinking": False},
    }).encode()
    peticion = urllib.request.Request(url, data=cuerpo, headers={"Content-Type": "application/json"})
    abridor = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with abridor.open(peticion, timeout=600) as r:
        return json.load(r)["choices"][0]["message"]["content"].strip()


def manuales():
    return sorted(glob.glob(os.path.join(AQUI, "..", "docs", "Manual-*.md"))
                  + glob.glob(os.path.join(AQUI, "manuales", "*.md")))


def main(argv=None):
    p = argparse.ArgumentParser(description="Pregunta a tus manuales")
    p.add_argument("pregunta", nargs="+")
    p.add_argument("--ia", action="store_true", help="añadir un resumen del modelo local")
    p.add_argument("--servidor", default=SERVIDOR)
    a = p.parse_args(argv)
    pregunta = " ".join(a.pregunta)
    halladas = buscar(pregunta, secciones(manuales()))
    if not halladas:
        print("No encontré nada en los manuales. Prueba con otras palabras.")
        return 1
    for archivo, titulo, cuerpo in halladas:
        print(f"=== {titulo}  ({archivo})\n{cuerpo}\n")
    if a.ia:
        print("--- Resumen de la IA (puede estar mal; compáralo con el texto de arriba) ---")
        try:
            print(resumir(pregunta, halladas, a.servidor))
        except OSError as error:
            print(f"No pude hablar con el modelo ({error}). Arráncalo primero; ver LEEME.md.")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
