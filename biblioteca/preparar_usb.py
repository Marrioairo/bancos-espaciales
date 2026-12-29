#!/usr/bin/env python3
"""Arma la memoria USB completa. Ejecútalo en una computadora con internet.

    python preparar_usb.py --destino E:\\ --nivel 2

La USB debe estar en formato exFAT o NTFS: FAT32 no admite archivos de más de 4 GB.
Repetir el comando continúa lo que faltó y actualiza los programas y manuales.
"""
import argparse
import glob
import os
import shutil
import sys
import zipfile

import descargar

AQUI = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(AQUI, "..", "docs")
PROGRAMAS = ("cuaderno.py", "descargar.py", "preparar_usb.py")
MODELO = "Qwen3.5-4B-Q4_K_M.gguf"

INICIAR_BAT = """@echo off
chcp 65001 >nul
cd /d "%~dp0"
if exist ia\\{modelo} start "Motor de IA (no cerrar)" programas\\llamafile.exe --server -m ia\\{modelo} --host 127.0.0.1 --port 8080 -c 8192 --jinja
programas\\python-windows\\python.exe cuaderno\\cuaderno.py --abrir
pause
""".format(modelo=MODELO)

INICIAR_SH = """#!/bin/sh
# Linux y Mac: sh iniciar.sh   (necesita python3 instalado)
cd "$(dirname "$0")" || exit 1
if [ -f ia/{modelo} ]; then
  sh programas/llamafile.exe --server -m ia/{modelo} --host 127.0.0.1 --port 8080 -c 8192 --jinja > motor.log 2>&1 &
  trap 'kill $! 2>/dev/null' EXIT INT TERM
fi
python3 cuaderno/cuaderno.py --abrir
""".format(modelo=MODELO)

LEEME_USB = """BIBLIOTECA SIN INTERNET

Windows:       doble clic en INICIAR.bat
Linux o Mac:   sh iniciar.sh

Se abre una pagina: escribe tu pregunta. La IA tarda cerca de un minuto en cargar.
Solo contesta con lo que hay en la carpeta "fuentes". Agrega ahi tus PDF, MD o TXT
y pulsa "vuelve a leer".

manuales\\   los manuales para leer o imprimir
kiwix\\      enciclopedias; se abren con Kiwix (carpeta programas)
salud\\ cirugia\\ energia\\ campo\\   libros en PDF
"""


def copiar_contenido(destino, docs=DOCS):
    """Copia programas, manuales y fuentes, y escribe los lanzadores."""
    for carpeta in ("cuaderno", "fuentes", "manuales", "programas"):
        os.makedirs(os.path.join(destino, carpeta), exist_ok=True)
    for nombre in PROGRAMAS:
        shutil.copy2(os.path.join(AQUI, nombre), os.path.join(destino, "cuaderno", nombre))
    for ruta in glob.glob(os.path.join(docs, "Manual-*.md")) + glob.glob(os.path.join(docs, "Recetario.md")):
        shutil.copy2(ruta, os.path.join(destino, "fuentes", os.path.basename(ruta)))
    for ruta in glob.glob(os.path.join(docs, "Manual-*.pdf")) + glob.glob(os.path.join(docs, "Recetario.pdf")):
        shutil.copy2(ruta, os.path.join(destino, "manuales", os.path.basename(ruta)))
    for nombre, texto, fin in (("INICIAR.bat", INICIAR_BAT, "\r\n"), ("iniciar.sh", INICIAR_SH, "\n"),
                               ("LEEME.txt", LEEME_USB, "\r\n")):
        with open(os.path.join(destino, nombre), "w", encoding="utf-8", newline=fin) as f:
            f.write(texto)


def desempacar(destino):
    """Deja listos pypdf y el Python portátil a partir de los paquetes descargados."""
    programas = os.path.join(destino, "programas")
    faltan = []
    ruedas = glob.glob(os.path.join(programas, "pypdf-*.whl"))
    if ruedas:
        with zipfile.ZipFile(ruedas[0]) as z:
            z.extractall(os.path.join(programas, "vendor"))
    else:
        faltan.append("pypdf (sin él no se leen PDF)")
    paquetes = glob.glob(os.path.join(programas, "python-*.nupkg"))
    if paquetes:
        raiz = os.path.realpath(os.path.join(programas, "python-windows"))
        with zipfile.ZipFile(paquetes[0]) as z:
            for info in z.infolist():
                if info.is_dir() or not info.filename.startswith("tools/"):
                    continue
                salida = os.path.realpath(os.path.join(raiz, info.filename[len("tools/"):]))
                if not salida.startswith(raiz + os.sep):
                    raise ValueError(f"ruta peligrosa en el paquete: {info.filename}")
                os.makedirs(os.path.dirname(salida), exist_ok=True)
                with z.open(info) as origen, open(salida, "wb") as f:
                    shutil.copyfileobj(origen, f)
    else:
        faltan.append("Python para Windows")
    for ruta, que in ((os.path.join(programas, "llamafile.exe"), "motor de IA"),
                      (os.path.join(destino, "ia", MODELO), "modelo de IA")):
        if not os.path.exists(ruta):
            faltan.append(que)
    return faltan


def main(argv=None):
    p = argparse.ArgumentParser(description="Arma la USB de la biblioteca")
    p.add_argument("--destino", required=True, help="letra o carpeta de la USB")
    p.add_argument("--nivel", type=int, choices=[1, 2, 3], default=1)
    p.add_argument("--sin-descargar", action="store_true", help="solo copiar y preparar lo ya descargado")
    a = p.parse_args(argv)
    fallo = 0
    copiar_contenido(a.destino)
    if not a.sin_descargar:
        fallo = descargar.main(["--nivel", str(a.nivel), "--destino", a.destino])
    faltan = desempacar(a.destino)
    if faltan:
        print("Todavía falta: " + ", ".join(faltan) + ". Repite el comando.")
        return 1
    print("USB lista. Pruébala AHORA sin internet: abre INICIAR.bat y haz una pregunta.")
    return fallo


if __name__ == "__main__":
    sys.exit(main())
