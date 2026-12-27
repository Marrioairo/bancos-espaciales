# Fases 1 a 4: archivo de protocolos

**Ninguna fase está iniciada.** Aquí queda escrito qué pide el plan, para consultarlo si algún día se retoma.

| Fase | Entrega | Criterio de aceptación |
|---|---|---|
| 1. Instrumentación | Registro ESP32 con pruebas, plantilla de experimento | Un experimento sin registro completo no cuenta |
| 2. Prototipo mínimo | Fotos, materiales con costo real, primera medición | Funciona una vez, medido, al aire libre, con detector de CO y extintor |
| 3. Medición seria | Promedios, dispersión, comparación con gasolina, gas LP y CFE | Si sale más caro que lo comercial, se dice |
| 4. Aplicación útil | Propuesta con números y riesgos | Uso real de dos semanas, o cierre documentado |

## Condiciones antes de la fase 2

1. Autorización de SENER obtenida, o confirmado por escrito que no hace falta.
2. Demás pendientes legales resueltos (`02-marco-legal-mexico.md`).
3. Instrumentos probados antes de encender nada.
4. Dos personas presentes, sitio abierto, extintor y alarma de CO.
5. Diseño revisado por alguien con experiencia en gas o combustión.

## Qué medir

| Ruta | Variables | Resultado |
|---|---|---|
| Biodigestor | kg de carga, temperatura, m³ de gas por día, días al primer gas | L de biogás por kg, minutos de cocción |
| Gasura | kg y humedad del residuo, temperatura, CO ambiente, potencia | kg por kWh |
| Pirólisis | No se documenta operación: ruta descartada | |

## Cálculo de la fase 3

Costo por unidad = (residuo + arranque + trabajo + equipo prorrateado) / energía útil.

Mínimo tres repeticiones por condición. Se reportan promedio y desviación estándar, y también las pruebas fallidas.

## Contraejemplos que tumbarían cada ruta

- **Biodigestor:** no hay carga constante, o el gas no alcanza ni para una comida al día.
- **Gasura:** el carbón cuesta más de 15 MXN por kg, el residuo pasa de 25 % de humedad, o hay CO medible donde está la gente.
