
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/05-diseno-y-analisis-de-algoritmos-cambio-monedas-limitado.svg" alt="Cambio de Monedas con Cantidad Limitada (Coin Change with Limited Quantities)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.cs)

![Lenguaje](https://img.shields.io/badge/Lenguaje-C%23-blue)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

Quieres formar un total sin usar más monedas de las que tienes. Una opción que parece buena al inicio puede dejarte sin forma de terminar. El ejercicio conserva resultados parciales para comparar combinaciones respetando las cantidades disponibles.

- **¿Por qué?** Tomar primero la moneda más grande puede impedir alcanzar el total con las monedas que quedan.
- **¿Para qué?** Para comprobar qué combinaciones son posibles con existencias limitadas.
- **¿Cómo?** Para total 6, con una moneda de 5 y dos de 3, tomar 5 no funciona; conservar combinaciones parciales permite encontrar `3 + 3`.
- **¿Cuándo usarlo?** Cuando debes cumplir un objetivo exacto y cada tipo de recurso tiene un límite.

## Qué trabajé y cómo leer los ejemplos

Busco alcanzar un importe usando monedas cuya disponibilidad es limitada. El importe y las denominaciones deben expresarse en la misma unidad. La cantidad de monedas disponibles no equivale al valor de cada moneda; esa diferencia determina qué combinaciones son posibles.

## Planteamiento

Este ejercicio consiste en determinar el mínimo número de monedas necesarias para formar exactamente un valor objetivo X.

A diferencia del problema clásico de cambio de monedas, en este caso cada tipo de moneda tiene una cantidad limitada disponible.

## Objetivo

Aplicar programación dinámica para resolver un problema de optimización con restricciones de cantidad.

## Entrada

El programa solicita la cantidad de tipos de monedas, los valores de cada moneda, la cantidad disponible de cada una y el valor objetivo X.

Ejemplo:

```text
Cantidad de tipos de monedas: 3
Ingrese los valores de las monedas separados por espacio:
1 3 4
Ingrese las cantidades disponibles separadas por espacio:
2 1 1
Ingrese el valor objetivo X: 6
```

## Salida

El programa muestra el mínimo número de monedas necesarias para formar exactamente el valor objetivo.

Ejemplo:

```text
Mínimo número de monedas: 3
```

Si no es posible formar el valor objetivo, muestra:

```text
-1
```

## Conceptos aplicados

- Programación dinámica
- Arreglos
- Listas
- Optimización
- Cantidad limitada de recursos
- Problema de cambio de monedas
- Análisis de complejidad

## Análisis del algoritmo

El algoritmo convierte las monedas disponibles en una lista individual, respetando la cantidad limitada de cada tipo de moneda.

Luego aplica programación dinámica para calcular el mínimo número de monedas necesario para alcanzar cada suma desde 0 hasta X.

El recorrido de las sumas se realiza de derecha a izquierda para evitar reutilizar una misma moneda más de una vez.

## Complejidad

Sea M la cantidad total de monedas disponibles después de expandir las cantidades.

- Tiempo: O(M × X)
- Espacio: O(X)

## Lenguaje utilizado

C#

---

[Volver a la materia](../README.md) · [Notación y estados](../../docs/GUIA-DE-LECTURA.md)
