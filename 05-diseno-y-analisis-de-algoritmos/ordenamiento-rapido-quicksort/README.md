
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/05-diseno-y-analisis-de-algoritmos-ordenamiento-rapido-quicksort.svg" alt="Ordenamiento Rápido - QuickSort (Quicksort)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.cs)

![Lenguaje](https://img.shields.io/badge/Lenguaje-C%23-blue)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

Se elige un número como referencia y se separan los valores según queden por debajo o por encima. Se repite en los grupos pequeños. Para seguirlo a mano, prueba con cinco números y marca dónde termina la referencia tras separar.

- **¿Por qué?** Ordenar toda la lista de una sola vez es menos manejable que dividir el trabajo.
- **¿Para qué?** Para dejar los valores en orden mediante particiones.
- **¿Cómo?** Elige una referencia, separa los valores según su comparación con ella y aplica el procedimiento a los grupos que falten.
- **¿Cuándo usarlo?** Cuando quieres ordenar un arreglo; si el pivote produce grupos muy desequilibrados una y otra vez, el trabajo puede crecer mucho.

## Qué trabajé y cómo leer los ejemplos

Ordeno mediante particiones alrededor de un pivote. n indica la cantidad de elementos. O(n log n) describe el crecimiento promedio del trabajo y O(n²) el peor caso; estas expresiones no son tiempos medidos en segundos.

## Planteamiento

Este ejercicio consiste en ordenar un arreglo de números enteros utilizando el algoritmo QuickSort.

QuickSort es un algoritmo de ordenamiento basado en la técnica de divide y vencerás. Su funcionamiento consiste en seleccionar un elemento como pivote, dividir el arreglo en dos partes y ordenar recursivamente cada una de ellas.

## Objetivo

Aplicar un algoritmo de ordenamiento eficiente utilizando recursividad y división del problema en partes más pequeñas.

## Entrada

El programa trabaja con un arreglo de números enteros desordenados.

Ejemplo:

```text
8, 3, 1, 7, 0, 10, 2
```

## Salida

El programa muestra el arreglo ordenado de menor a mayor.

Ejemplo:

```text
0, 1, 2, 3, 7, 8, 10
```

## Conceptos aplicados

- Arreglos
- Recursividad
- Divide y vencerás
- Pivote
- Intercambio de valores
- Ordenamiento
- Análisis de complejidad

## Análisis del algoritmo

El algoritmo QuickSort selecciona un pivote y reorganiza el arreglo colocando los valores menores a un lado y los mayores al otro. Luego repite el mismo proceso de forma recursiva en cada subarreglo.

Este enfoque permite ordenar los datos de manera eficiente en la mayoría de los casos.

## Complejidad

- Mejor caso: O(n log n)
- Caso promedio: O(n log n)
- Peor caso: O(n²)
- Espacio: O(log n), debido a las llamadas recursivas

## Lenguaje utilizado

C#

---

[Volver a la materia](../README.md) · [Notación y estados](../../docs/GUIA-DE-LECTURA.md)
