
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/01-fundamentos-programacion-busqueda-secuencial-arreglo.svg" alt="Búsqueda Secuencial en un Arreglo (Linear Search in an Array)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.cs)

![Lenguaje](https://img.shields.io/badge/Lenguaje-C%23-blue)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

Si tienes la lista `10, 4, 8` y buscas el `8`, el programa revisa `10`, luego `4` y por último `8`. Muestra la posición `2` porque C# empieza a contar en `0`. Si buscas `7`, revisará toda la lista y te dirá que no aparece.

- **¿Por qué?** Sin ordenar la lista no puedes saber de antemano dónde está un valor.
- **¿Para qué?** Para encontrar su índice o reconocer que no aparece.
- **¿Cómo?** En `[10, 4, 8]` busca `8` desde el inicio: se encuentra en el índice `2` al contar desde `0`.
- **¿Cuándo usarlo?** Cuando la lista es pequeña o está desordenada y no conviene ordenarla solo para buscar.

## Qué trabajé y cómo leer los ejemplos

Busco un valor recorriendo el arreglo desde el principio. Los índices de C# empiezan en 0: el índice 2 identifica el tercer elemento. Si se muestra una posición para el usuario, hay que comprobar si el programa suma 1 al índice.

## Planteamiento

Este ejercicio consiste en buscar un número dentro de un arreglo de enteros utilizando el método de búsqueda secuencial.

La búsqueda secuencial revisa cada elemento del arreglo desde el inicio hasta encontrar el valor buscado o hasta terminar el recorrido.

## Objetivo

Aplicar conceptos fundamentales de programación mediante el uso de arreglos, ciclos, condicionales, métodos y validación de datos.

## Entrada

El programa solicita la cantidad de elementos del arreglo, luego permite ingresar cada número y finalmente solicita el valor que se desea buscar.

Ejemplo:

```text
Ingrese la cantidad de elementos: 5
Ingrese el número 1: 10
Ingrese el número 2: 4
Ingrese el número 3: 8
Ingrese el número 4: 20
Ingrese el número 5: 6

Ingrese el número que desea buscar: 20
```

## Salida

El programa muestra si el número fue encontrado y en qué posición se encuentra.

Ejemplo:

```text
El número 20 fue encontrado en la posición 3.
```

Si el número no existe en el arreglo, muestra:

```text
El número no fue encontrado.
```

## Conceptos aplicados

- Entrada de datos
- Variables
- Arreglos
- Ciclos
- Condicionales
- Métodos
- Búsqueda secuencial
- Validación de entrada

## Análisis del algoritmo

El programa recorre el arreglo desde la primera posición hasta la última.

En cada posición compara el valor almacenado con el número buscado. Si ambos son iguales, retorna la posición donde fue encontrado.

Si termina el recorrido sin encontrar el número, retorna -1 para indicar que el valor no existe en el arreglo.

## Complejidad

- Tiempo: O(n)
- Espacio: O(n)

## Lenguaje utilizado

C#

---

[Volver a la materia](../README.md) · [Notación y estados](../../docs/GUIA-DE-LECTURA.md)
