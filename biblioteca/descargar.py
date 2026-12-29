#!/usr/bin/env python3
"""Descarga la biblioteca sin internet. Solo usa la biblioteca estándar de Python.

    python descargar.py --lista                 ver qué bajaría y cuánto pesa
    python descargar.py --nivel 1               lo esencial
    python descargar.py --nivel 2 --destino E:\\biblioteca
    python descargar.py --nivel 3               todo

Si se corta, vuelve a ejecutarlo: continúa donde iba y salta lo ya verificado.
"""
import argparse
import hashlib
import os
import re
import shutil
import sys
import urllib.error
import urllib.request

AGENTE = {"User-Agent": "biblioteca-sin-internet/1.0"}
KIWIX = "https://download.kiwix.org"
HESPERIAN = "https://hesperian.org/wp-content/uploads/pdf"
HF = "https://huggingface.co"

# (nivel, carpeta en Kiwix, nombre sin fecha, para qué, MB aproximados)
ZIM = [
    (1, "wikipedia", "wikipedia_es_medicine_maxi", "Medicina (Wikipedia en español)", 450),
    (1, "zimit", "medlineplus.gov_es_all", "Enciclopedia médica MedlinePlus en español", 1600),
    (1, "other", "zimgit-medicine_en", "Medicina de emergencia (inglés)", 70),
    (1, "other", "zimgit-water_en", "Agua (inglés)", 20),
    (1, "other", "zimgit-food-preparation_en", "Conservar y preparar comida (inglés)", 95),
    (1, "other", "zimgit-knots_en", "Nudos (inglés)", 27),
    (1, "other", "zimgit-post-disaster_en", "Después de un desastre (inglés)", 615),
    (1, "zimit", "ready.gov_es_all", "Preparación para emergencias en español", 1900),
    (2, "wikipedia", "wikipedia_es_all_nopic", "Wikipedia completa en español, sin imágenes", 12500),
    (2, "ifixit", "ifixit_es_all", "Guías de reparación iFixit en español", 3400),
    (2, "wikibooks", "wikibooks_es_all_maxi", "Libros de texto en español", 270),
    (2, "wiktionary", "wiktionary_es_all_nopic", "Diccionario en español", 630),
    (2, "other", "appropedia_en_all_maxi", "Tecnología apropiada: agua, energía, cultivo (inglés)", 555),
    (2, "other", "energypedia_en_all_maxi", "Energías renovables (inglés)", 760),
    (2, "zimit", "solar.lowtechmagazine.com_mul_all", "Tecnología de baja energía", 670),
    (2, "stack_exchange", "gardening.stackexchange.com_en_all", "Cultivo (inglés)", 890),
    (2, "stack_exchange", "outdoors.stackexchange.com_en_all", "Campo y montaña (inglés)", 135),
    (2, "stack_exchange", "ham.stackexchange.com_en_all", "Radioafición (inglés)", 75),
    (2, "devdocs", "devdocs_en_python", "Manual de Python (inglés)", 5),
    (2, "devdocs", "devdocs_en_c", "Manual de C (inglés)", 2),
    (2, "devdocs", "devdocs_en_bash", "Manual de Bash (inglés)", 1),
    (2, "devdocs", "devdocs_en_git", "Manual de Git (inglés)", 2),
    (3, "wikipedia", "wikipedia_es_all_maxi", "Wikipedia en español con imágenes", 34000),
    (3, "stack_exchange", "electronics.stackexchange.com_en_all", "Electrónica (inglés)", 4000),
    (3, "stack_exchange", "diy.stackexchange.com_en_all", "Casa, plomería y electricidad (inglés)", 1900),
    (3, "stack_exchange", "unix.stackexchange.com_en_all", "Linux (inglés)", 1200),
    (3, "stack_exchange", "raspberrypi.stackexchange.com_en_all", "Computadoras pequeñas (inglés)", 285),
    (3, "stack_exchange", "mechanics.stackexchange.com_en_all", "Mecánica (inglés)", 330),
    (3, "stack_exchange", "robotics.stackexchange.com_en_all", "Robótica (inglés)", 235),
    (3, "stack_exchange", "engineering.stackexchange.com_en_all", "Ingeniería (inglés)", 250),
    (3, "stack_exchange", "networkengineering.stackexchange.com_en_all", "Redes (inglés)", 125),
    (3, "stack_exchange", "woodworking.stackexchange.com_en_all", "Carpintería (inglés)", 100),
    (3, "stack_exchange", "cooking.stackexchange.com_en_all", "Cocina y conservación (inglés)", 230),
]

# (nivel, carpeta, prefijo, capítulos, para qué, MB aproximados)
LIBROS_HESPERIAN = [
    (1, "es_wtnd_2017", "es_wtnd_2017", ["fm", "gp", "bm"] + [f"{n:02d}" for n in range(1, 10)]
     + [str(n) for n in range(10, 24)], "Donde no hay doctor", 20),
    (1, "es_midw_2016", "es_midw_2016", ["int", "gp", "bm"] + [f"{n:02d}" for n in range(1, 10)]
     + [str(n) for n in range(10, 26)], "Un libro para parteras", 19),
    (1, "es_dent_2010", "dentista_05", ["TOC", "bm"] + [str(n) for n in range(1, 19)],
     "Donde no hay dentista", 18),
    (1, "es_wwhnd_2014", "es_wwhnd_2014", ["fm", "gp"] + [f"{n:02d}" for n in range(1, 10)]
     + [str(n) for n in range(10, 30)], "Donde no hay doctor para mujeres", 19),
]

# (nivel, carpeta, archivo, url, para qué, MB)
DIRECTOS = [
    (1, "cirugia", "cirugia-de-guerra-vol1-en.pdf",
     "https://www.icrc.org/sites/default/files/external/doc/en/assets/files/other/icrc_002_0973.pdf",
     "Cirugía de guerra, tomo 1, Cruz Roja Internacional (inglés)", 6),
    (1, "cirugia", "cirugia-de-guerra-vol2-en.pdf",
     "https://www.icrc.org/fr/doc/assets/files/publications/icrc-002-4105.pdf",
     "Cirugía de guerra, tomo 2 (inglés)", 11),
    (1, "energia", "auto-a-basura-completa.pdf",
     "https://autoabasura.com/archivos/Guia-en-Espanol-Auto-a-Basura-Completa.pdf",
     "Gasificador, Ing. Edmundo Ramos", 3),
    (1, "energia", "manual-biogas-fao.pdf",
     "https://www.fao.org/4/as400s/as400s.pdf", "Manual de biogás, FAO", 3),
    (2, "campo", "sacrificio-aves-fao.pdf",
     "https://www.fao.org/4/i3531s/i3531s03.pdf", "Aves de traspatio, FAO", 1),
    (2, "campo", "curtido-rural-fao-en.pdf",
     "https://preparedness-downloads.s3.amazonaws.com/Homestead-Skills/Other-Skills/"
     "Rural_Tanning_Techniques_No-68_1974.pdf", "Curtido de pieles, FAO 1974 (inglés, copia de terceros)", 17),
]

# Piezas para que la USB funcione sola: (nivel, carpeta, archivo, url, sha256, para qué, MB)
PIEZAS = [
    (1, "programas", "llamafile.exe", f"{HF}/mozilla-ai/llamafile_0.10/resolve/main/llamafile-0.10.7",
     "fc6c53ebb362257d3a87df0c20e424381b16bf0d790e4e25aa64e32adfe3e9a5", "Motor de IA llamafile 0.10.7", 368),
    (1, "programas", "python-3.14.11.nupkg", "https://api.nuget.org/v3-flatcontainer/python/3.14.11/python.3.14.11.nupkg",
     "8a4fa1ea5416120d30b6488ac4757cd0ccca3f132e3b7da22d696ccad30090ae", "Python portátil para Windows", 16),
    (1, "programas", "pypdf-7.4.2-py3-none-any.whl",
     "https://files.pythonhosted.org/packages/22/9e/d1dfa9f3fe72390050fff365c34137aab93f9d46771046fdd33ba0281ada/pypdf-7.4.2-py3-none-any.whl",
     "50c057d2928b337757944aff50d9da4f72666381f9f94f3684f490f1380bd3f7", "Lector de PDF pypdf", 1),
]

# (nivel, archivo, repositorio, nombre en el repositorio, sha256, MB)
MODELOS = [
    (2, "granite-4.2-3b-Q4_K_M.gguf", "ibm-granite/granite-4.2-3b-GGUF", "granite-4.2-3b-Q4_K_M.gguf",
     "e0406663965846ae22a403456eb826ccce5f450840491f71952f18a7cb78e7d5", 2245),
    (1, "Qwen3.5-4B-Q4_K_M.gguf", "unsloth/Qwen3.5-4B-GGUF", "Qwen3.5-4B-Q4_K_M.gguf",
     "00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4", 2741),
]


def abrir(url, cabeceras=None, metodo="GET", espera=120):
    peticion = urllib.request.Request(url, headers={**AGENTE, **(cabeceras or {})}, method=metodo)
    return urllib.request.urlopen(peticion, timeout=espera)


def ultimo_nombre(indice_html, nombre):
    """El archivo más reciente `nombre_AAAA-MM.zim` de un listado (acepta sufijo de letra)."""
    patron = re.compile(r'href="(' + re.escape(nombre) + r'_(\d{4}-\d{2})([a-z]?)\.zim)"')
    hallados = sorted(patron.findall(indice_html), key=lambda h: (h[1], h[2]))
    return hallados[-1][0] if hallados else None


def sha256_de(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def bajar(url, destino, sha=None, decir=print):
    """Descarga con reanudación. Devuelve 'ya estaba' o 'descargado'; lanza si falla."""
    if os.path.exists(destino):
        return "ya estaba"
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)
    parcial = destino + ".parcial"
    hecho = os.path.getsize(parcial) if os.path.exists(parcial) else 0
    try:
        respuesta = abrir(url, {"Range": f"bytes={hecho}-"} if hecho else None)
    except urllib.error.HTTPError as error:
        if error.code != 416:  # 416: el archivo parcial ya está completo o sobra
            raise
        os.remove(parcial)
        hecho = 0
        respuesta = abrir(url)
    with respuesta:
        if hecho and respuesta.status != 206:  # el servidor no reanuda: empezar de cero
            hecho = 0
        falta = respuesta.headers.get("Content-Length")
        total = hecho + int(falta) if falta else None
        marca = -1
        with open(parcial, "ab" if hecho else "wb") as salida:
            for bloque in iter(lambda: respuesta.read(1 << 20), b""):
                salida.write(bloque)
                hecho += len(bloque)
                if total and total > 50 << 20 and hecho * 10 // total != marca:
                    marca = hecho * 10 // total
                    decir(f"    {marca * 10} % de {total / 1e9:.2f} GB")
    if total and hecho < total:
        raise OSError("descarga incompleta; vuelve a ejecutar para continuar")
    if sha and sha256_de(parcial) != sha:
        os.remove(parcial)
        raise OSError("el archivo no coincide con su código de verificación; se borró")
    os.replace(parcial, destino)
    return "descargado"


def tareas(nivel):
    """Lista de (mb, descripción, función(carpeta) -> [(ruta, url, sha)])."""
    salida = []
    for n, carpeta, nombre, para, mb in ZIM:
        if n > nivel or (nombre == "wikipedia_es_all_nopic" and nivel >= 3):
            continue

        def zim(raiz, carpeta=carpeta, nombre=nombre):
            indice = f"{KIWIX}/zim/{carpeta}/"
            archivo = ultimo_nombre(abrir(indice).read().decode("utf-8", "replace"), nombre)
            if not archivo:
                raise OSError(f"no encontré {nombre} en {indice}")
            ruta = os.path.join(raiz, "kiwix", archivo)
            if os.path.exists(ruta):
                return [(ruta, indice + archivo, None)]
            sha = abrir(indice + archivo + ".sha256").read().decode().split()[0]
            return [(ruta, indice + archivo, sha)]
        salida.append((mb, para, zim))
    for n, carpeta, prefijo, capitulos, para, mb in LIBROS_HESPERIAN:
        if n <= nivel:
            def libro(raiz, carpeta=carpeta, prefijo=prefijo, capitulos=capitulos, para=para):
                return [(os.path.join(raiz, "salud", para, f"{prefijo}_{c}.pdf"),
                         f"{HESPERIAN}/{carpeta}/{prefijo}_{c}.pdf", None) for c in capitulos]
            salida.append((mb, f"{para} (Hesperian)", libro))
    for n, carpeta, archivo, url, para, mb in DIRECTOS:
        if n <= nivel:
            def directo(raiz, carpeta=carpeta, archivo=archivo, url=url):
                return [(os.path.join(raiz, carpeta, archivo), url, None)]
            salida.append((mb, para, directo))
    for n, carpeta, archivo, url, sha, para, mb in PIEZAS:
        if n <= nivel:
            def pieza(raiz, carpeta=carpeta, archivo=archivo, url=url, sha=sha):
                return [(os.path.join(raiz, carpeta, archivo), url, sha)]
            salida.append((mb, para, pieza))
    for n, archivo, repo, nombre, sha, mb in MODELOS:
        if n <= nivel:
            def modelo(raiz, archivo=archivo, repo=repo, nombre=nombre, sha=sha):
                return [(os.path.join(raiz, "ia", archivo), f"{HF}/{repo}/resolve/main/{nombre}", sha)]
            salida.append((mb, f"Modelo de IA local {archivo}", modelo))
    return salida


def programas(raiz):
    """Lectores: sin ellos los archivos no se abren. Devuelve [(ruta, url, sha)]."""
    salida = []
    base = f"{KIWIX}/release/"
    for carpeta, patron in [("kiwix-desktop", r'kiwix-desktop_windows_x64_[\d.\-]+\.zip'),
                            ("kiwix-desktop", r'kiwix-desktop_x86_64_[\d.\-]+\.appimage'),
                            ("kiwix-android", r'kiwix-[\d.\-]+\.apk'),
                            ("kiwix-tools", r'kiwix-tools_linux-aarch64-[\d.\-]+\.tar\.gz')]:
        indice = base + carpeta + "/"
        nombres = re.findall(r'href="(' + patron + r')"', abrir(indice).read().decode("utf-8", "replace"), re.I)
        if nombres:
            clave = lambda n: [int(x) for x in re.findall(r"\d+", n)]
            ultimo = max(nombres, key=clave)
            salida.append((os.path.join(raiz, "programas", ultimo), indice + ultimo, None))
    return salida


def main(argv=None):
    p = argparse.ArgumentParser(description="Biblioteca sin internet")
    p.add_argument("--nivel", type=int, choices=[1, 2, 3], default=1)
    p.add_argument("--destino", default="biblioteca-descargada")
    p.add_argument("--lista", action="store_true", help="solo mostrar, sin descargar")
    a = p.parse_args(argv)

    plan = tareas(a.nivel)
    total = sum(mb for mb, _, _ in plan)
    print(f"Nivel {a.nivel}: {len(plan)} elementos, unos {total / 1000:.0f} GB")
    if a.lista:
        for mb, para, _ in plan:
            print(f"  {mb:>7} MB  {para}")
        return 0
    os.makedirs(a.destino, exist_ok=True)
    libre = shutil.disk_usage(a.destino).free / 1e6
    ya = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(a.destino) for f in fs) / 1e6
    if libre + ya < total * 1.05:
        print(f"No hay espacio: faltan unos {(total * 1.05 - libre - ya) / 1000:.0f} GB")
        return 2

    fallos = []
    for i, (mb, para, archivos) in enumerate(plan + [(0, "Programas lectores", programas)], 1):
        print(f"[{i}/{len(plan) + 1}] {para}")
        try:
            lista = archivos(a.destino)
        except Exception as error:
            fallos.append((para, error))
            print(f"    FALLÓ: {error}")
            continue
        for ruta, url, sha in lista:
            try:
                bajar(url, ruta, sha)
            except Exception as error:
                fallos.append((url, error))
                print(f"    FALLÓ {url}: {error}")
    print(f"\nTerminado con {len(fallos)} fallos.")
    for que, error in fallos:
        print(f"  - {que}: {error}")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
