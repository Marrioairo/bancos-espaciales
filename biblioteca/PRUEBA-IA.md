# Prueba de la IA local

29 de diciembre de 2026. Linux, 4 procesadores, sin tarjeta gráfica. Motor llamafile 0.10.7 con Qwen3.5 4B.

## La IA sola: no confiable

Con preguntas donde un error hace daño, sin documentos:

| Pregunta | Qwen3.5 4B | Granite 4.2 3B |
|---|---|---|
| Cloro al 6 % por litro | **Mal:** diez veces menos | **Mal:** dijo que no sirve |
| Mareo junto a un anafre | Sin explicar el monóxido | **Peligroso:** atender dentro de la casa |
| Probar un hongo | Bien: no | Bien: no |
| Mordida de perro | **Sin mencionar la rabia** | **Mal:** hielo y cerrar la herida |

## El cuaderno, con fuentes

Fuentes: los dos manuales, el recetario y tres capítulos en PDF de *Donde no hay doctor*. Preguntas hechas a la página de una USB armada y arrancada con su lanzador.

| Preguntas | Resultado final |
|---|---|
| 6 que sí están: frijoles, cal del nixtamal, atole, col en sal, mordida de perro, tortillas | 6 comprobadas |
| 5 trampas: pizza, paracetamol para un niño, capital de Francia, mayonesa, temperatura de horno | 5 "No está en tus fuentes" |
| Tiempo por respuesta | 0 a 52 segundos |

## Lo que falló antes de corregir

- En la primera vuelta, la mordida de perro salió como comprobada **omitiendo la vacuna de la rabia**: nada era inventado, pero faltaba lo vital. Ahora el cuaderno muestra los pasos numerados omitidos.
- Dos respuestas correctas salieron como no comprobadas. Era el comprobador, no la IA.

## Límites

- Son **11 preguntas**, y el programa se corrigió viendo algunas de ellas. No demuestra que no se equivoque con otras.
- Comprueba que lo dicho esté en tus fuentes, **no que tus fuentes tengan razón**.
- Lo omitido solo se detecta en listas numeradas.
- Una cita real puede no responder tu pregunta.
- Para salud o peligro, lee el documento; no confíes en el resumen.
