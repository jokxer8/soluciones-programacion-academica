# Visualización de ventas · NovaRetail

[Materia 09](../README.md) · [Anterior](../06-regalomundo/README.md) · [Siguiente](../08-appol/README.md)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

**¿Por qué?** Un total dice cuánto se vendió, pero no explica qué cambió ni dónde se gana más.

**¿Para qué?** Comparar tendencia, mezcla de ventas y rentabilidad en un tablero interactivo.

**¿Cómo?** Filtra un año. Contrasta la evolución mensual con ventas por categoría y utilidad por subcategoría. Consulta el informe para seguir la preparación de los datos.

**¿Cuándo usarlo?** Cuando quieras detectar qué parte del negocio merece una revisión más detallada.

**Ejemplo.** Un segmento puede liderar ventas y no liderar en margen. No uses ingresos y utilidad como sinónimos.

## Evidencias

**[Reproduce la comparación de ventas y utilidad](demo/README.md).** Una muestra ficticia con consulta SQL, gráfica y tres comprobaciones. No es el archivo ni la validación del tablero original de Power BI.

- [Informe documentado](evidencias/informe-novaretail.pdf).
- [Ficha técnica y medidas](MODELO.md).

Práctica individual con empresa ficticia y datos de Superstore 2014–2017. No atribuye resultados a una empresa real.

## Qué leer en el tablero

1. Ventas, utilidad y unidades: tres métricas que responden preguntas distintas.
2. Evolución mensual: observa estacionalidad y picos.
3. Mezcla de ventas por categoría y utilidad por subcategoría: compara volumen y rentabilidad.
4. Segmentador por año: comprueba que el mismo filtro cambie las visualizaciones relevantes.

El informe describe **9.994 líneas de pedido**. El PBIX de trabajo incluye el modelo de origen; el PBIT conserva una conexión de Power BI y campos de clientes. La ficha y la evidencia pública no redistribuyen ese modelo ni la conexión privada.
