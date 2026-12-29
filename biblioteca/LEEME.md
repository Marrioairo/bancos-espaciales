# Biblioteca sin internet, en una USB

## 1. Armar la USB (hazlo ahora, con internet)

Necesitas en tu computadora [Python 3](https://www.python.org/downloads/) y una memoria en formato **exFAT** o NTFS. Con FAT32 no caben los archivos grandes.

| Nivel | Descarga | USB recomendada |
|---|---|---|
| 1 | unos 8 GB | 32 GB |
| 2 | unos 31 GB | 64 GB |
| 3 | unos 61 GB | 128 GB |

En una terminal, dentro de esta carpeta (cambia `E:\` por la letra de tu USB):

```
python preparar_usb.py --destino E:\ --nivel 1
```

Si se corta, repite el mismo comando: continúa.

## 2. Usarla (sin internet)

- **Windows:** doble clic en `INICIAR.bat`. No necesita instalar nada.
- **Linux o Mac:** `sh iniciar.sh`. Necesita `python3` instalado.

Se abre una página donde preguntas. La IA tarda cerca de un minuto en cargar y pide unos 8 GB de memoria. Sobre 4 procesadores sin tarjeta gráfica, cada respuesta tardó entre 15 y 60 segundos.

**Haz la prueba completa con el internet apagado antes de guardarla.**

## 3. El cuaderno: tus fuentes

Funciona como NotebookLM, pero en tu computadora:

1. Copia tus PDF, MD o TXT a la carpeta `fuentes` de la USB (tus recetas, por ejemplo).
2. En la página pulsa **vuelve a leer**.
3. Pregunta.

Qué hace para no inventar:

| Control | Qué pasa |
|---|---|
| Nada relacionado en tus fuentes | Dice que no está, sin preguntarle a la IA |
| La IA no encuentra la respuesta en el texto | Dice que no está |
| Las citas no aparecen palabra por palabra en el documento | Marca **no comprobada** y esconde la respuesta |
| Una cifra o unidad no está en lo citado | Igual |
| La IA se salta pasos numerados | Te los muestra aparte |

**No es infalible.** Puede omitir algo que no sea un paso numerado, o citar bien una frase que no responde lo que preguntaste. Por eso abajo siempre ves el texto original, con archivo y página. Resultados de la prueba: [PRUEBA-IA.md](PRUEBA-IA.md).

No lee fotos ni escaneos sin texto: te avisa cuál.

## 4. Qué hay de cada tema que pediste

| Tema | Dónde | Nivel |
|---|---|---|
| Supervivencia, bosque y montaña, señales, protocolos, caza, pesca | Manuales 1 y 2 | 1 |
| Medicina, enfermería, odontología, partos | Libros de Hesperian, MedlinePlus, Wikipedia médica | 1 |
| Cirugía | Cirugía de guerra, Cruz Roja, en inglés | 1 |
| Recetas | Recetario y conservación de comida | 1 |
| Energía con basura, biogás | Manual de Auto a Basura y FAO | 1 |
| Energías renovables, hidroponía, cultivo | Tomo 2, Appropedia, Energypedia, foros de cultivo | 2 |
| Mecánica y reparación | Tomo 2, iFixit en español | 2 |
| Programación y software | Manuales de Python, C, Bash y Git | 2 |
| Química, ingeniería, arquitectura, física | Wikipedia y libros de texto | 2 |
| Electrónica, electricidad, redes, robótica, hardware, sistemas | Foros técnicos en inglés y Tomo 2 | 3 |
| Meditación, botánica, medicina tradicional, alcohol, materiales | Fichas cortas del Tomo 2 y Wikipedia | 1 y 2 |

**Lo más flojo:** no encontré para descargar un libro completo de botánica medicinal ni de medicina tradicional. Si consigues uno en PDF, ponlo en `fuentes`.

## 5. Abrir las enciclopedias y libros

- **`.zim`:** con [Kiwix](https://kiwix.org) (el programa lo baja a `programas`). El cuaderno **no** lee estos archivos.
- **`.pdf`:** con cualquier lector. Para preguntarles con el cuaderno, cópialos a `fuentes`.

## 6. Para revivir computadoras

Graba en otra USB una distribución ligera y pruébala: [Debian](https://www.debian.org/distrib/), [MX Linux](https://mxlinux.org) o [antiX](https://antixlinux.com).

## Qué se probó y qué no

**Probado**, en Linux:
- Las 32 enciclopedias existen, con su código de verificación.
- Libros, manuales, modelo, motor llamafile, Python portátil y lector de PDF bajan y su código coincide.
- La USB armada arrancó con `iniciar.sh` y respondió preguntas con PDF y texto.
- Pruebas automáticas: `python -m unittest`.

**Sin probar:** `INICIAR.bat` y todo en Windows y Mac, la bajada de las enciclopedias `.zim` (sus servidores estaban bloqueados) y la de Kiwix.

## Derechos

Cada obra es de sus autores y se baja de su sitio para uso propio. Hesperian permite compartir sin lucro citando la fuente.
