
<div align="center">

<h1 align="center"><img src="../assets/readme-banners/05-diseno-y-analisis-de-algoritmos.svg" alt="Diseño y Análisis de Algoritmos (Algorithm Design and Analysis)" width="100%"></h1>


</div>

[Inicio](../README.md) · [← Materia 04: Algoritmos Clásicos y Estructuras de Datos](../04-algoritmo-clasico-y-estructura-de-datos) · **Materia 05** · [Materia 06: Bases de Datos →](../06-bases-de-datos) · [Pendientes](../docs/PENDIENTES.md)


![Lenguaje](https://img.shields.io/badge/Lenguaje-C%23-blue)
![Nivel](https://img.shields.io/badge/Nivel-Intermedio%20a%20Avanzado-red)
![Estado](https://img.shields.io/badge/Estado-Completado-brightgreen)

En esta materia comparé formas de resolver problemas de búsqueda, ordenamiento y optimización. Reúno seis ejercicios con sus ejemplos y el análisis del tiempo y la memoria que requieren.

---

## En palabras simples

![En palabras simples · Guía para estudiantes](../assets/readme-banners/en-palabras-simples.svg)

Un mismo problema puede resolverse con estrategias distintas. Compara buscar en una lista ordenada, dividir un conjunto para ordenarlo o guardar cálculos parciales para no repetir trabajo.

- **¿Por qué?** Una solución que funciona con cinco datos puede perder eficiencia al crecer.
- **¿Para qué?** Para elegir entre dividir, recorrer o reutilizar resultados parciales.
- **¿Cómo?** Prueba una entrada pequeña de cada ejercicio y compara qué decisiones reducen el trabajo.
- **¿Cuándo usarlo?** Cuando diseñes una solución que debe responder a datos de distintos tamaños.

## Objetivo de la materia

Evidenciar la capacidad de resolver problemas computacionales utilizando algoritmos eficientes, analizando su comportamiento y seleccionando estrategias adecuadas según el tipo de problema.

Esta sección representa una etapa más avanzada del proceso de formación, donde no solo importa que el programa funcione, sino también cómo se comporta en términos de tiempo, memoria y estructura lógica.

---

## Ejercicios incluidos

| Ejercicio | Descripción | Conceptos aplicados |
|---|---|---|
| [Fibonacci recursivo](fibonacci-recursivo) | Calcula un número de la sucesión de Fibonacci utilizando recursividad optimizada. | Recursividad, casos base, memoización, complejidad |
| [Búsqueda binaria](busqueda-binaria) | Busca un valor dentro de un arreglo ordenado dividiendo el espacio de búsqueda. | Búsqueda eficiente, arreglos ordenados, complejidad O(log n) |
| [Ordenamiento rápido - QuickSort](ordenamiento-rapido-quicksort) | Ordena un arreglo utilizando la técnica de divide y vencerás. | Recursividad, pivote, partición, ordenamiento |
| [Subsecuencia creciente con suma máxima](subsecuencia-creciente-suma-maxima) | Encuentra una subsecuencia creciente cuya suma sea máxima. | Programación dinámica, optimización, reconstrucción de solución |
| [Cambio de monedas limitado](cambio-monedas-limitado) | Calcula el mínimo número de monedas para formar un valor exacto con cantidades limitadas. | Programación dinámica, restricciones, optimización |
| [Conteo y conexión de islas](conteo-y-conexion-de-islas) | Cuenta islas en una matriz y calcula el mínimo de celdas de agua a convertir para conectarlas. | Matrices, BFS, grafos implícitos, máscaras de bits, optimización |

---

## Organización actual

```text
05-diseno-y-analisis-de-algoritmos/
├── busqueda-binaria/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── cambio-monedas-limitado/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── conteo-y-conexion-de-islas/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── fibonacci-recursivo/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── ordenamiento-rapido-quicksort/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── subsecuencia-creciente-suma-maxima/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
└── README.md
```

---

## Habilidades evidenciadas

Esta carpeta demuestra habilidades en:

- Diseño de algoritmos.
- Análisis de complejidad temporal.
- Análisis de complejidad espacial.
- Uso de recursividad.
- Aplicación de memoización.
- Implementación de algoritmos de búsqueda.
- Implementación de algoritmos de ordenamiento.
- Aplicación de programación dinámica.
- Reconstrucción de soluciones óptimas.
- Trabajo con matrices.
- Modelado de problemas como grafos implícitos.
- Uso de búsqueda en anchura.
- Resolución de problemas de optimización.
- Organización de soluciones algorítmicas documentadas en C#.

---

## Enfoque académico

Los ejercicios de esta sección representan un nivel más avanzado dentro del proceso de formación en Ciencias de la Computación.

Aquí el objetivo no es únicamente resolver un problema, sino también analizar la estrategia utilizada, comprender la eficiencia de la solución y justificar el comportamiento del algoritmo.

---

## Ejercicios destacados

Los ejercicios más fuertes de esta carpeta son:

```text
subsecuencia-creciente-suma-maxima
cambio-monedas-limitado
conteo-y-conexion-de-islas
```

Estos ejercicios evidencian un nivel más avanzado porque requieren análisis previo, selección de estrategia, optimización y comprensión del comportamiento del algoritmo.

---

## Organización de cada ejercicio

Cada ejercicio está organizado en una carpeta independiente con la siguiente estructura:

```text
nombre-del-ejercicio/
├── README.md
├── desarrollo.md
└── solution.cs
```

El archivo `README.md` explica el problema, el objetivo, la entrada, la salida, los conceptos aplicados, el análisis del algoritmo y la complejidad.

El archivo `solution.cs` contiene la solución desarrollada en C#.

---

## Nivel de dificultad

Los ejercicios de esta sección van desde nivel intermedio hasta nivel avanzado.

Los problemas de programación dinámica y conexión de islas representan los ejemplos más exigentes, ya que requieren modelar el problema antes de implementar la solución.

---

## Lenguaje utilizado

C#

---

## Recorrido de la materia

En la tabla de actividades se puede abrir cada trabajo y consultar su objetivo, explicación, solución y documentos de apoyo. Los ejemplos se leen junto con sus unidades y condiciones; los resultados ejecutados se identifican con su informe de pruebas.

[Cómo leer la notación y los estados](../docs/GUIA-DE-LECTURA.md) · [Criterios de presentación](../docs/GUIA-DE-ESTILO.md)
