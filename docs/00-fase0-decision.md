# Fase 0: estudio y decisión de ruta

Versión 4, 27 de diciembre de 2026. Corrige las anteriores con el manual, la FAO y las leyes ya leídos (ver `auditoria-plan.md`).

**Alcance:** referencia para una posible escasez. No se construye nada.

## Cómo leer la evidencia

| Marca | Significado |
|---|---|
| **[L]** | Leído en el documento original |
| **[B]** | Visto en el extracto de una búsqueda web. No se abrió el documento completo |
| **[A]** | Afirmación del autor o inventor, sin comprobación independiente |
| **[P]** | Viene del plan original |
| **[C]** | Cálculo propio, con sus supuestos a la vista |
| **[G]** | Conocimiento técnico general, sin fuente consultada aquí |

Ningún dato de este documento es una medición propia. Las fuentes están en `fuentes.md`.

## Recomendación

**Si algún día se construye algo, la primera ruta es el biodigestor (ruta 3).**

- Trabaja a temperatura ambiente y casi sin presión, y su producto sirve directamente para cocinar.
- El clima cálido le ayuda: a 35 °C el tiempo de retención es de 25 a 30 días, contra 90 a 125 días a 10 °C [B].
- No necesita motor, refinación ni residuo seco.

La gasura queda como segunda ruta, de estudio. La pirólisis casera queda descartada.

**Lo que haría cambiar esta decisión:** no tener residuo húmedo constante, o necesitar electricidad en vez de calor. En esos casos la ruta a estudiar es la gasura con motor estacionario.

**Lo que el biodigestor no es:** una solución de emergencia. Hay que empezar a probar el gas unos 15 días después de la carga, y puede tardar 30 a 45 [L].

## Las tres rutas

| Criterio | 1. Gasura | 2. Pirólisis de plástico | 3. Biodigestor |
|---|---|---|---|
| Producto | Gas pobre para motor o quemador | Líquido crudo inflamable | Biogás para cocinar |
| Residuo | Seco y carbonizado | PE, PP, PS limpios y separados | Orgánico húmedo o estiércol |
| Dificultad | Media a alta | Alta | Baja a media |
| Peligro principal | Intoxicación por CO | Incendio, explosión, gases tóxicos | Metano explosivo, H₂S tóxico |
| Costo de arranque | Parcial, ver abajo | No estimado: ruta descartada | No verificado |
| Uso realista | Motor o generador estacionario | Ninguno casero | Cocina |
| Obstáculo local | Humedad del material | Separar plásticos y refinar | Requiere carga constante |
| Trámite legal | Autorización o permiso de SENER [L] | No claro [L] | Autorización o permiso de SENER [L] |

## Ruta 1: gasura

**Qué es.** Un gas de gasógeno. La FAO da, para gas de carbón vegetal: CO 28 a 32 %, hidrógeno 4 a 10 %, metano 0 a 2 % y nitrógeno 55 a 65 % [L]. **El agua no es un combustible**: la energía sale del carbón [G].

El manual completo está resumido en `01-manual-auto-a-basura.md`. Lo principal:

| Afirmación del autor [A] | Contraste |
|---|---|
| Auto a 115 km/h, moto a 75 km/h | Sin medición independiente |
| Moto: 5 kg por 100 km en una página, 4 en otra [L] | El manual se contradice. El 3.5 del plan no aparece |
| Misma potencia que con gas natural | FAO: cerca de 30 % menos que con gasolina, y eso con buenas adaptaciones [L] |
| 10,000 kcal/m³ | FAO: entre 7 y 9 veces menos [L] [C] |

**Otros datos de la FAO** [L]: el residuo debe tener menos de 25 % de humedad, en base seca, para usarse en motor. Una planta gastó 1.89 kg de astilla por kWh. El mayor riesgo de fuga de CO está al arrancar y al apagar.

## Ruta 2: gasolina de plástico

- PET rinde menos de 5 % de líquido. PS, PE y PP superan 50 % en laboratorio [B].
- El PET forma ácidos tereftálico y benzoico, que se solidifican y **tapan tuberías** [B]. Un reactor tapado acumula presión [G].
- El PVC libera ácido clorhídrico y puede formar dioxinas [B].
- **Precisión sobre el plan:** el plan atribuye dioxinas a PET y PVC. Las dioxinas cloradas necesitan cloro, y el PET no lo contiene [G]. El PET sigue prohibido, por la obstrucción y porque puede venir contaminado con PVC.
- Una planta piloto danesa explotó en 2020 y otra vez en 2021. El mayor riesgo está al arrancar, al parar y al operar por ratos, justo como se usaría una casera [B].

| Referencia del plan | Lo encontrado |
|---|---|
| Gerardo Nungaray, "Güero Bombas" | Dice obtener 900 L por tonelada (0.9 L/kg) [A]. Un reporte da **79 octanos**, contra 87 de la Magna [B]. Prensa de 2017 |
| Julian Brown, Plastoline | La búsqueda no devolvió nada. Sin verificar |
| Fidel Ontiveros, Venezuela | La búsqueda no devolvió nada. Sin verificar |

Comparación útil: Petgas, en Veracruz, reporta unos 1,350 L por 1.5 t de plástico, también 0.9 L/kg, pero en planta piloto [B].

## Ruta 3: otras energías

- **Biodigestor.** La FAO da, por kg húmedo, 40 L de biogás con estiércol de vaca, 60 con cerdo y 80 con gallina [L]. Una familia de cinco gasta 1.5 m³ al día para cocinar 5 horas: unos 37.5 kg de estiércol de vaca [L] [C]. El manual también suma el gas de residuos vegetales, pero no deja claro si es en peso seco. No encontré un dato confiable para sobras de cocina. El primer gas se suelta sin usarse, durante 10 a 15 días [L]. El H₂S se retiene con compuestos de hierro [L].
- **Compost con recuperación de calor y biochar.** Sin investigar a fondo. No verifiqué que exista mercado local para vender biochar.
- **Generador con gasificador.** Mismos riesgos de CO que la ruta 1.
- **Biodiésel de aceite usado.** Usa metanol (tóxico, inflamable) y sosa o potasa (corrosivas) [G]. No es un proceso de cocina.

## Precios de referencia

| Energía | Precio | Fecha |
|---|---|---|
| Gasolina Magna, promedio nacional | 23.74 MXN/L | 25 y 26 dic 2026 [B] |
| Gas LP en Chiapas, cilindro de 20 kg | 437 MXN (21.85 MXN/kg) | 20 a 26 dic 2026 [B] |
| CFE, bloques básico, intermedio y excedente | 1.148, 1.393 y 4.080 MXN/kWh, sin IVA | dic 2026 [B], sitio no oficial |

La tarifa de CFE depende de la localidad.

### Materiales

Precios de lista en línea consultados el 27 de diciembre de 2026; los anuncios no muestran fecha propia.

| Material | Precio (MXN) |
|---|---|
| Tambo metálico de 200 L nuevo | 2,103 a 2,499 |
| Extintor PQS de 4.5 kg | 760 a 842 |
| Alarma de CO de marca | 509 a 639 |
| Placa ESP32 | 160 a 255 |
| MAX6675 con termopar K | 89 a 182 |
| Carbón vegetal, costal de 20 kg | 690 (34.50 por kg) |
| Carbón a granel, Veracruz, oct 2025 | 7.50 por kg |
| MQ-7, sensor de presión, tambo usado, motor, biodigestor | **Sin precio verificado** |

## Cuentas de escritorio [C]

**Moto con gasura contra gasolina.** Usa los datos del propio autor: 5 kg de carbón por 100 km, y 4 L de gasolina por 125 km.

| Combustible | Costo por 100 km |
|---|---|
| Gasolina Magna | 76 MXN |
| Carbón de costal | **173 MXN** |
| Carbón a granel | 38 MXN |

El empate está en 15 MXN por kg de carbón, o 19 con el consumo más bajo del manual. **Con carbón de tienda, la gasura cuesta más del doble que la gasolina.** Con residuo gratis no hay que comprar carbón, pero hacen falta unos 20 kg de residuo crudo por cada 100 km, más el equipo y el trabajo.

**Biogás contra gas LP.** Con 60 % de metano, 1 m³ tiene unos 21.5 MJ; el gas LP, unos 46 MJ/kg. Entonces 1 m³ de biogás equivale a 0.47 kg de gas LP, unos **10 MXN**. Reemplazar un cilindro pide cerca de 43 m³, o sea unos **1,070 kg de estiércol** a 40 L/kg. El ahorro es modesto.

**Electricidad.** No calculé costo por kWh: faltan el consumo del motor y su precio. Con luz de 1.15 a 1.39 MXN/kWh, el valor probable es el respaldo, no el ahorro.

## Pendiente

- Ver los videos: no puedo reproducir video; haría falta una transcripción.
