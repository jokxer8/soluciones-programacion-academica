# Arquitectura BI · RegaloMundo

[Materia 09](../README.md) · [Anterior](../05-teoria-power-bi/README.md) · [Siguiente](../07-novaretail/README.md)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

**¿Por qué?** El reporte pierde confianza si una cancelación, un duplicado y un error reciben el mismo tratamiento.

**¿Para qué?** Dejar rastro de los datos desde la entrada hasta el indicador.

**¿Cómo?** Sigue la bitácora de ETL; revisa la zona cruda, el tratamiento de cancelaciones y el modelo estrella. Prueba luego una operación OLAP y relaciona el resultado con el tablero.

**¿Cuándo usarlo?** Cuando tengas que explicar por qué una cifra del tablero no coincide con el archivo de entrada.

**Ejemplo.** Conserva una devolución en la bitácora con su motivo. Después decide si restarla o excluirla según lo que mida el indicador.

## Evidencias

- [Informe de arquitectura BI](evidencias/informe-regalomundo.pdf).
- [Anexo de evidencias](evidencias/anexo-evidencias.pdf).
- [Resumen de los cinco retos](evidencias/resumen-cinco-retos.pdf).
- [Tablero exportado](evidencias/tablero-regalomundo.pdf).
- [Imagen del modelo estrella](evidencias/modelo-estrella.png).

Práctica individual: modelo estrella, bitácora, Excel, anexo y tablero. No presenta un despliegue empresarial.

## De la fuente al indicador

```mermaid
flowchart LR
    A["Fuentes y zona cruda"] --> B["Bitácora: errores, duplicados y cancelaciones"]
    B --> C["Modelo estrella"]
    C --> D["Consultas OLAP"]
    D --> E["Tablero y decisiones"]
```

El tablero exportado muestra **90.747,56 GBP**, **248 facturas distintas** y **179 clientes únicos** para el corte de la práctica. Estas cifras provienen de la evidencia adjunta; no corresponden a ventas propias. Los identificadores de clientes del libro de trabajo no se redistribuyen en esta versión. El informe y anexo explican los cinco retos, criterios y límites.
