# Sin luz ni internet: guía de consulta

27 de diciembre de 2026. Complementa la guía de energía a partir de basura.

**[B]** visto en extractos de búsqueda, sin abrir la fuente. **[C]** cálculo propio. **[G]** conocimiento técnico general. Nada se probó aquí.

## Lo esencial

1. **Ninguna antena da internet satelital gratis.** Hace falta un equipo y una cuenta activa, contratados antes de la emergencia.
2. **Una red de malla no da internet.** Comunica entre sí a quienes tienen el equipo. Si uno de ellos tiene internet, puede compartirlo por WiFi.
3. **Lo que no esté descargado y probado antes, no existirá ese día.**
4. La energía manda: primero luz y teléfono, después lo demás.

## Primero lo primero: la regla de los 3

La tecnología es lo último. Una persona aguanta, como regla general [G]:

- 3 minutos sin aire
- 3 horas sin refugio en frío o calor extremo
- 3 días sin agua
- 3 semanas sin comida

**Orden de prioridad:** seguridad, agua, refugio y temperatura, energía, comida, salud, y hasta el final, comunicación.

- **Agua:** unos 4 L por persona al día, para beber e higiene, mínimo 3 días [B]. Si se acaba la de reserva, hervir un minuto a borbotón es lo más confiable; también sirven las gotas de cloro sin aroma o un filtro. Consulta ready.gov/water para las dosis exactas.
- **Botiquín y medicinas personales** para varios días, y una copia en papel de recetas y padecimientos.
- **Documentos y dinero:** copias en papel y efectivo en billetes chicos; sin luz no hay terminal de tarjeta.

Esta guía trata la parte de energía y comunicación. Lo de arriba va primero.

## Primera hora sin luz

1. Desconecta los aparatos delicados: al volver la luz puede haber picos.
2. Pon los teléfonos en ahorro de energía. Sin señal, usa modo avión: buscar red gasta batería.
3. Manda mensajes de texto en vez de llamar: pasan con menos señal.
4. Enciende un radio AM/FM de pilas. Es la fuente de noticias que menos falla.
5. No abras el refrigerador: aguanta 4 horas. Un congelador lleno, 48; a la mitad, 24 [B].
6. Generador, carbón y leña: siempre afuera. El monóxido de carbono mata.

## Qué usar para comunicarse

| Necesidad | Opción | ¿Necesita internet o torre? |
|---|---|---|
| Oír noticias | Radio AM/FM de pilas | No |
| Pedir auxilio sin señal | iPhone 14 o posterior, o mensajero satelital | No, usa satélite |
| Hablar cerca | Radio portátil FRS | No |
| Textos en la colonia | Malla LoRa (Meshtastic) | No |
| Textos en un edificio | Briar o Bitchat por Bluetooth | No |
| Internet de verdad | Starlink con cuenta activa | No torre local, sí energía |
| Larga distancia | Radioafición en HF | No |

## Satélite

### Auxilio desde el teléfono

- **iPhone 14 o posterior:** Emergencia SOS vía satélite funciona en México desde noviembre de 2025, con iOS 18.4 o más nuevo [B]. Se usa a cielo abierto y el teléfono indica hacia dónde apuntar. Conviene practicar antes con la demostración que trae en Ajustes [G].
- **Teléfono común con Starlink directo:** en México sigue en pruebas, sin venta al público [B]. No cuentes con eso.
- **Mensajero satelital** (Garmin inReach): 5,999 MXN el equipo, con planes desde 7.99 USD al mes [B]. Manda textos y SOS.

### Internet con Starlink Mini

| Dato | Valor |
|---|---|
| Equipo | 2,999 MXN, o 399 con contrato de 12 meses [B] |
| Plan itinerante | Unos 900 MXN al mes por 100 GB [B] |
| Consumo | 25 a 40 W; entrada de 12 a 48 V [B] |
| Todo el día encendido | 600 a 960 Wh [C] |
| Dos horas al día | 50 a 80 Wh [C] |

- Necesita cielo despejado de árboles y techos.
- Puede funcionar aunque caigan la fibra y las torres de la zona, pero depende de la empresa, de sus estaciones en tierra y de que la cuenta esté pagada.
- **Se alimenta directo de batería**, sin inversor. Con USB-C, el cargador debe dar 100 W a 20 V [B]. Prueba el cable antes.
- Enciéndelo por ratos: mandar mensajes, descargar noticias, apagar.

### La verdad sobre el "internet satelital gratis con una antena"

Circula la idea de que con un plato y un programa se "entra" al internet satelital, incluso al del gobierno o la milicia. **No funciona, y conviene entender por qué, no por regla sino por física:**

- Internet es de **dos vías**: hay que **transmitir** al satélite, no solo recibir. Un plato de TV solo tiene receptor (LNB); para subir haría falta un transmisor (BUC) y un plato grande, de 1.2 a 3.7 m [B].
- Aunque transmitieras, el satélite **solo repite a terminales que el operador autenticó**. Cada terminal lleva credenciales; sin ellas, el satélite ignora la señal. El tráfico va **cifrado**.
- El gobierno y la milicia **no tienen "internet del aire"**: usan terminales provisionadas (VSAT, Starlink de cuenta, enlaces militares) con esas mismas credenciales. No se puede "colgar" de ellas con un plato, y entrar a esos sistemas sería acceso no autorizado a comunicaciones.
- Todo anuncio de "internet satelital gratis de por vida" o un aparatito de unos cientos de pesos **es estafa** [B].

Para tener internet por satélite en una crisis, la única vía real es un servicio contratado de antes, como Starlink, con su cuenta y su energía.

### Lo que una antena SÍ recibe gratis (solo escuchar)

Recibir señales abiertas es legal; descifrar lo cerrado, no [B]. Con un receptor **RTL-SDR** (unos cientos de pesos), una antena y software libre se recibe, sin pagar nada:

- **GPS:** ubicación sin internet ni señal. Solo hacen falta los mapas descargados antes.
- **Fotos del clima:** los satélites **Meteor-M** transmiten en 137.9 MHz; se decodifican con el programa SatDump [B]. **Las guías viejas ya no sirven:** los NOAA 15, 18 y 19 se apagaron en 2025 [B].
- **Avisos marítimos y de seguridad (Inmarsat STD-C / EGC SafetyNET):** en banda L (~1.5 GHz), con una antena de parche; traen alertas y meteorología [B].
- **Rastreo de aviones (ADS-B, 1090 MHz) y de barcos (AIS):** útil para saber qué se mueve cerca [G].
- **Radio AM/FM y onda corta:** noticias nacionales e internacionales con un radio de pilas; lo que menos falla.
- **TV y radio "free-to-air" (FTA):** canales abiertos por satélite, sobre todo noticias internacionales, con un plato Ku y un receptor DVB-S2. No esperes entretenimiento comercial, y la oferta se reduce cada año [B].

Todo esto es **solo recepción**: te informa, pero no te conecta ni te permite responder.

### Baliza de rescate (PLB): el único SOS satelital gratis de verdad

Una **baliza personal de localización (PLB)** manda en 406 MHz una señal de auxilio con tu identificador al sistema internacional **Cospas-Sarsat**, que ubica la señal y avisa al centro de rescate. **No tiene mensualidad** [B].

- Se activa a mano, solo para emergencia real. No sirve para platicar: solo dice "auxilio, aquí estoy".
- Hay que **registrarla antes** (gratis) para que el rescate sepa quién eres [B].
- Funciona donde no hay ninguna señal. Es el respaldo de último recurso, junto con el SOS por satélite del iPhone.
- Los datos de arriba son de fuentes de otros países; confirma el registro y la autoridad en México antes de confiar en ella [B].

### Othernet

Datos por satélite, solo recepción. No pude confirmar que siga activo en 2026. No lo compres sin verificarlo.

## Red de malla LoRa: textos sin internet

Aparatos pequeños que se pasan mensajes de uno a otro. Se manejan desde el teléfono por Bluetooth. Mandan **textos cortos y ubicación**, no voz, fotos ni páginas web.

**Alcance** [G]: desde unos cientos de metros entre edificios hasta varios kilómetros con vista libre. La altura importa más que la potencia.

### Qué comprar

- Mínimo **dos** aparatos de **915 MHz**; con tres o más ya hay relevo. La versión de 868 MHz es para Europa.
- Una placa tipo Heltec V3 cuesta de 920 a 1,506 MXN [B].
- La banda de 902 a 928 MHz es de uso libre en México [B].

### Cómo se pone en marcha

1. **Conecta la antena antes de encender.** Sin ella se puede quemar el radio.
2. Instala el programa desde el sitio de Meshtastic, y su aplicación en el teléfono. Guarda copia de ambos.
3. Elige la región **US**, que usa de 902 a 928 MHz.
4. Deja el modo **LongFast** en todos. Si un aparato tiene otro modo, no se oyen.
5. Deja los saltos en **3**. El máximo es 7, pero más saltos saturan la red [B].
6. Crea un **canal privado con clave aleatoria** y compártelo por código QR en persona.
7. Pon uno en lo más alto que puedas, con panel pequeño, como relevo.
8. Haz una prueba al mes caminando con uno y anota hasta dónde llega.

### Lo que debes saber

- El canal que viene de fábrica **es público**: su clave la conoce todo el mundo [B].
- Aun en canal privado se ve qué aparato transmite [B].
- MeshCore es otra red parecida. **No se entienden entre sí** [B]: el grupo debe usar la misma.

## Teléfono a teléfono, sin aparatos extra

| Aplicación | Sistemas | Límite |
|---|---|---|
| Briar | Android | Hay que agregarse antes, de preferencia en persona. Gasta batería [B] |
| Bitchat | Android y iPhone | Nueva y poco revisada: nada confidencial [B] |

Bluetooth alcanza unos 10 m entre paredes y quizá 100 m al aire libre [B]. Solo sirven si hay varias personas cerca.

## Radio

- **FRS, los radios portátiles comunes:** en México, los canales 8 a 14 con 0.5 W son de uso libre según las dos fuentes consultadas; en los canales 1 a 7 no coinciden [B]. Acuerden canal y horario antes, por ejemplo cada hora en punto durante 5 minutos.
- **Radioafición:** alcanza todo el país. Transmitir requiere autorización; **escuchar no** [G]. La red nacional de emergencia ha usado 7060 kHz de día y 3690 kHz de noche, aunque una fuente de 2024 da otras [B].

## Red local: tu propio internet en casa

**Un router común sigue funcionando sin internet.** Con energía, da WiFi y conecta los aparatos entre sí.

### Biblioteca para todos

1. Descarga Kiwix y la Wikipedia en español: unos **34 GB** con imágenes o **12.4 GB** sin ellas [B].
2. Para uso personal basta la aplicación Kiwix en el teléfono o la computadora.
3. Para compartir, Kiwix ofrece un sistema que convierte una Raspberry Pi en punto WiFi con la biblioteca. Funciona en los modelos 3B, 4 y 5, **no en la Zero 2 W**, y atiende hasta unas 20 personas [B].
4. O desde cualquier computadora, dentro de la carpeta de la biblioteca:

```
kiwix-serve --port 8080 wikipedia.zim
```

Los demás abren `http://IP-DE-LA-COMPUTADORA:8080`. Es `http`, no `https`.

### Compartir archivos

```
python3 -m http.server 8000
```

Comparte la carpeta donde se ejecuta, y **cualquiera en la red puede leerla**. Usa una carpeta solo para eso.

### Unir varias casas

- **Cable de red:** hasta 100 m y lo más confiable.
- **Antenas WiFi direccionales:** unen dos puntos con vista libre.
- **Malla WiFi:** routers con OpenWrt pueden formar una malla 802.11s [B]. Todos llevan el mismo canal, nombre y clave. Ármala antes: requiere práctica.

Si una casa tiene Starlink, puede compartirlo así con las demás.

## Energía para los aparatos

### Cuánto gasta cada cosa

| Aparato | Consumo | Uso al día | Energía |
|---|---|---|---|
| Lámpara LED | 5 W | 5 h | 25 Wh |
| Teléfono | | 1 carga | 20 Wh |
| Aparato LoRa | hasta 0.5 W | 24 h | 12 Wh |
| Raspberry Pi 4 | 3 W [B] | 24 h | 72 Wh |
| Router | 10 W | 24 h | 240 Wh |
| Laptop | 50 W | 3 h | 150 Wh |
| Starlink Mini | 40 W [B] | 2 h | 80 Wh |

Salvo los marcados, son valores típicos [G]. La etiqueta de cada aparato da el máximo.

**Fórmula:** watts × horas = Wh al día.

### Tres niveles

| Nivel | Qué lleva | Para qué alcanza |
|---|---|---|
| 1. Básico | Batería externa de 20,000 mAh, lámpara y radio | Unas 3 cargas de teléfono |
| 2. Varios días | Panel de 100 W, controlador y batería LiFePO4 de 12 V y 100 Ah | Luz, teléfonos, LoRa, biblioteca y Starlink 2 h |
| 3. Largo | Dos o tres paneles de 100 W y la misma batería | Lo anterior, más laptop y router |

**Cuenta del nivel 2** [C]:

- La batería entrega unos 920 Wh útiles.
- El panel da unos 315 Wh al día, con 4.5 horas de sol pleno y 30 % de pérdidas.
- Dos lámparas, dos teléfonos, LoRa, Raspberry Pi y Starlink 2 h suman 254 Wh.
- Alcanza, y la batería cubre unos tres días nublados.

| Pieza | Precio en línea [B] |
|---|---|
| Panel de 100 W | 1,989 a 2,249 MXN |
| Controlador MPPT de 20 A | 687 a 2,299 MXN |
| Batería LiFePO4 de 100 Ah | 3,998 a 7,174 MXN |

### Conexión segura

1. Batería al controlador **primero**; panel **después**. Para desconectar, al revés.
2. **Fusible en el cable positivo, pegado a la batería.** Un corto en una batería grande funde el cable y causa incendio.
3. Revisa el positivo y el negativo dos veces antes de conectar.
4. Carga por USB o 12 V directo. El inversor desperdicia energía.
5. No calientes ni enfríes con batería: parrilla, plancha y microondas la vacían.

### Baterías

- Las de plomo sueltan hidrógeno al cargar, que explota: lugar ventilado y sin chispas. Úsalas solo hasta la mitad.
- Las LiFePO4 aprovechan 80 % o más. No se cargan bajo 0 °C [B].
- Batería inflada, golpeada o caliente: no la uses ni la perfores. Aléjala de lo que arda.
- Batería de auto: carga teléfonos con adaptador de 12 V, pero vigila que quede fuerza para arrancar.

## Preparar la computadora y el teléfono

**Descargar ahora:**

- [ ] Kiwix con Wikipedia en español, y la enciclopedia médica si está disponible
- [ ] Mapas de tu país en Organic Maps o CoMaps; funcionan sin datos [B]
- [ ] Esta guía, la de energía y los manuales
- [ ] Instaladores de tus programas y del sistema operativo, en una USB de arranque ya probada
- [ ] Programa y aplicación de Meshtastic, y controladores USB de las placas
- [ ] Traductor con idiomas sin conexión

**Copias:** tres copias de lo importante, en dos medios distintos y una en otro lugar. La memoria USB con documentos va cifrada, y la clave no va pegada a ella.

**En papel:** teléfonos, direcciones, punto de reunión, canal y horarios de radio. Un teléfono sin batería no sirve de agenda.

**Lo que deja de funcionar sin internet:** pagos con tarjeta, archivos solo en la nube, programas que piden iniciar sesión. Ten efectivo en billetes chicos.

## Prueba de una tarde

Una vez cada seis meses, apaga el router del proveedor y usa solo lo preparado:

- [ ] El teléfono abre mapas y Wikipedia en modo avión
- [ ] Los aparatos LoRa se mandan mensajes
- [ ] El panel carga la batería
- [ ] La batería externa sigue cargada
- [ ] El radio de pilas enciende
- [ ] Starlink conecta usando la batería, si lo tienes

Lo que falle ese día es lo que hay que arreglar.

## Por dónde empezar

1. **Gratis, hoy:** descargas, contactos en papel y plan de reunión.
2. **Poco dinero:** radio de pilas, batería externa y lámpara.
3. **Después:** dos aparatos LoRa.
4. **Luego:** panel, controlador y batería.
5. **Al final:** Starlink, si se justifica pagar el servicio.
