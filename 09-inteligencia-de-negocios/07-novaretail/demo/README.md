# NovaRetail · Ventas y utilidad no dicen lo mismo

**Pregunta:** ¿Qué categoría vendió más y cuál aportó más utilidad en un año?

Esta muestra es **ficticia**, creada para esta práctica. No deriva de Superstore y no reproduce ni valida el tablero de Power BI original. Separa ambos indicadores para practicar una decisión que el tablero del caso también permite investigar.

## Cómo reproducirlo

Con Python 3, abre esta carpeta y ejecuta `python3 verificar.py` (en Windows, `py -3 verificar.py`). Solo utiliza la biblioteca estándar. La base SQLite vive en memoria; no se conecta a servicios ni modifica el CSV.

La [consulta](consulta.sql) filtra el año y suma ventas y utilidad por categoría. Los [datos de ejemplo](ventas.csv) usan centavos enteros para evitar problemas de redondeo; incluyen una operación con pérdida. La utilidad viene como dato de entrada, no se calcula ni se confunde con el margen porcentual.

## Resultado e interpretación

![La categoría Tecnología lidera ventas, pero Oficina lidera utilidad en la muestra ficticia de 2025.](ventas-utilidad-2025.svg)

| Categoría (2025) | Ventas | Utilidad |
|---|---:|---:|
| Tecnología | 1 500,00 | 40,00 |
| Oficina | 600,00 | 180,00 |
| Mobiliario | 350,00 | 70,00 |

Tecnología lideró las ventas en 2025, pero Oficina aportó más utilidad. Con el filtro de 2026, Tecnología lidera ambos indicadores. El verificador compara las filas completas de ambos años y comprueba que 2024 no devuelve filas. Consulta la [salida obtenida](resultado.txt).

[Volver al caso NovaRetail](../README.md).
