# Datos

**No hay mediciones.** `esquema.csv` solo tiene el encabezado acordado.

| Columna | Unidad | Regla |
|---|---|---|
| `fecha_hora` | ISO 8601 con zona horaria | Obligatoria |
| `experimento` | nombre de la carpeta | Obligatoria |
| `temperatura_c` | °C | Vacía si falla, nunca 0 |
| `co_ppm` | ppm | Vacía si no está calibrado |
| `presion_kpa` | kPa manométricos | Vacía si falla |
| `estado` | `ok` o código de error | Obligatoria |

Los datos crudos no se editan. Las correcciones van en otro archivo.
