# Operación Datos Confiables · Clínica Salud Integral

[Materia 09](../README.md) · [Anterior](../02-streaming/README.md) · [Siguiente](../04-mineria-de-datos/README.md)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

**¿Por qué?** Si una cita cambia de estado pero no se registra quién lo cambió, cuesta explicar qué pasó.

**¿Para qué?** Vincular el proceso de citas con controles de acceso, calidad de datos y trazabilidad.

**¿Cómo?** Compara el flujo actual (AS-IS) con el proceso propuesto (TO-BE). Usa los mapas para seguir una cita y ubicar dónde se valida cada dato y quién puede consultarlo.

**¿Cuándo usarlo?** Al rediseñar procesos en los que participan varias sedes, recepción, laboratorio o gerencia.

**Ejemplo.** Para entender una cancelación, revisa el estado, la fecha de cambio y el motivo. Cada área debe ver solo lo que necesita para su tarea.

## Evidencias

- [Informe grupal](evidencias/informe-operacion-datos-confiables.pdf).
- [Documento grupal breve](evidencias/entrega-breve.pdf).
- [Dossier de trabajo](evidencias/dossier-clinica.pdf).
- [Guion TO-BE](evidencias/guion-mapa-propuesto.pdf).
- [Guía visual](evidencias/guia-visual-clinica.pdf).
- [Mapas AS-IS y TO-BE](evidencias/mapas-clinica.pdf).
- [Pitch](evidencias/pitch-tres-minutos.pdf).
- [11 mapas editables](mapas/README.md) y [diccionario con ejemplo sintético](datos/README.md).

Caso grupal de Business Accelerators. Propuesta de diseño y evidencia académica; no describe una implementación clínica real.

## Qué recorrer primero

```mermaid
flowchart LR
    A["Cita registrada"] --> B["Reglas de calidad"]
    B --> C{"¿Dato utilizable?"}
    C -->|Sí| D["Registro normalizado"]
    C -->|No| E["Revisión y motivo del rechazo"]
    D --> F["Consulta por rol e indicadores"]
    E --> B
```

Los mapas editables cubren citas y contingencia, laboratorio, encuestas, acceso y consulta entre sedes, gobierno y etapas del diseño propuesto. El modelo original incluye teléfonos y fechas en filas del caso; la copia pública no reproduce esos campos ni contiene el archivo con el modelo de datos incrustado. Las metas de calidad del caso son objetivos, no resultados clínicos.
