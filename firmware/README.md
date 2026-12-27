# Firmware: especificación archivada

**No hay código.** Esto documenta lo que pide la fase 1: ESP32 con ESP-IDF puro, sin Arduino, y con pruebas.

| Señal | Sensor candidato | Interfaz | Límite |
|---|---|---|---|
| Temperatura | Termopar K con MAX6675 | SPI, solo lectura | 0 a 1024 °C, pasos de 0.25 °C. No sirve para un núcleo más caliente |
| CO | MQ-7 | ADC | Pide ciclo de calentamiento y calibración. **No es alarma de seguridad** |
| Presión | Por elegir | Por definir | |

La salida del MQ-7 puede superar el voltaje que admite el ADC: hay que adaptarla.

## Pruebas requeridas, escritas antes del código

1. MAX6675: palabra de 16 bits a °C, con cero, máximo y termopar abierto.
2. MQ-7: lectura sin calibrar marcada como inválida, nunca como 0 ppm.
3. Un sensor desconectado produce un error, no un valor normal.
4. La fila CSV conserva orden, unidades y marca de tiempo.
5. Al perder energía no se corrompen las filas anteriores.

La conversión va en funciones puras, para probarla en la computadora sin la placa.
