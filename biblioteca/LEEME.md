# Biblioteca sin internet

Haz esto **ahora, con internet**, en tu computadora. El día que no haya red ya no se puede.

## 1. Descargar

Necesitas [Python 3](https://www.python.org/downloads/) y espacio libre. Abre una terminal en esta carpeta.

```
python descargar.py --lista --nivel 3      ver todo y cuánto pesa
python descargar.py --nivel 1              lo esencial, unos 7 GB
python descargar.py --nivel 2              unos 30 GB
python descargar.py --nivel 3              unos 60 GB
```

Si se corta, repite el comando: continúa. Para bajar a un disco externo añade `--destino E:\biblioteca`.

| Nivel | Qué trae |
|---|---|
| 1 | Medicina y preparación en español (MedlinePlus, Wikipedia médica, ready.gov), los cuatro libros de Hesperian, cirugía de la Cruz Roja, biogás, gasificador y el modelo de IA |
| 2 | Wikipedia en español sin imágenes, reparación iFixit, libros de texto, diccionario, energía, cultivo, programación, un modelo de IA más chico |
| 3 | Wikipedia con imágenes, electrónica, mecánica, robótica, redes, Linux y más |

## 2. Abrir los archivos

- **`.zim` (enciclopedias):** con [Kiwix](https://kiwix.org), en computadora o teléfono. El programa baja los instaladores a `programas/`.
- **`.pdf`:** con cualquier lector. Copia al teléfono los de salud.

## 3. Preguntar a tus manuales

Funciona sin IA; muestra las secciones relacionadas de los dos manuales:

```
python preguntar.py "me mordió un perro"
```

## 4. IA local (opcional)

Usa [llamafile](https://github.com/mozilla-ai/llamafile/releases) (el programa lo baja a `programas/`). En Windows el archivo debe terminar en `.exe`; en Linux y Mac dale permiso con `chmod +x`.

```
llamafile --server -m ia/Qwen3.5-4B-Q4_K_M.gguf --port 8080 --jinja
```

En otra ventana:

```
python preguntar.py --ia "me mordió un perro"
```

Pide unos 8 GB de memoria en la computadora. **La IA se equivoca**: ve [PRUEBA-IA.md](PRUEBA-IA.md). Manda el texto del manual, que sale primero.

## 5. Computadoras recicladas

Para revivir un equipo, descarga y graba hoy en una USB una distribución ligera: [Debian](https://www.debian.org/distrib/), [MX Linux](https://mxlinux.org) o [antiX](https://antixlinux.com). Pruébala arrancando antes de guardarla.

## 6. Más fuentes para bajar a mano

El programa no las incluye y **no las probé desde aquí**:

- [Surgical care at the district hospital](https://iris.who.int/handle/10665/42564), OMS.
- [OpenStax en español](https://openstax.org/subjects): física, química y matemáticas.
- [Biblioteca de Medicina Tradicional Mexicana](http://www.medicinatradicionalmexicana.unam.mx), UNAM.
- Mapas sin conexión de tu región.

## Qué se probó y qué no

Probado desde la sesión de trabajo, el 29 de diciembre de 2026:

- Las 32 enciclopedias existen en Kiwix, con su código de verificación.
- Los 111 archivos de libros y manuales bajaron completos con este programa.
- Los dos modelos bajaron y su código coincide.
- La descarga con reanudación y la búsqueda tienen pruebas automáticas: `python -m unittest`.

**Sin probar:** la bajada de los archivos `.zim` (salen de servidores espejo que aquí estaban bloqueados), la de los programas lectores y llamafile, y todo en Windows. La IA se probó con el servidor de llama.cpp, que es el motor de llamafile.

## Derechos

Cada obra es de sus autores y se baja de su sitio para uso propio. Hesperian permite compartir sin lucro citando la fuente. No subas estos archivos a internet como si fueran tuyos.
