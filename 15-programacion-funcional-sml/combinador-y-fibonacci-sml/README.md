
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/15-programacion-funcional-sml-combinador-y-fibonacci-sml.svg" alt="Combinador Y y Fibonacci en SML (Y Combinator and Fibonacci in SML)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.sml) · [Evidencia](actividad-combinador-y-fibonacci.pdf)

![Lenguaje](https://img.shields.io/badge/Lenguaje-SML-purple)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

Fibonacci repite una misma regla sobre casos más pequeños. El combinador Y permite expresar la idea de repetición sin escribir la función con su propio nombre. Sigue primero el caso base y luego una sola llamada antes de mirar la expresión completa.

### Combinador de punto fijo

- **¿Por qué?** Una regla puede necesitar repetirse sin referirse a sí misma por su nombre.
- **¿Para qué?** Para distinguir la regla de Fibonacci del mecanismo que hace posible repetirla.
- **¿Cómo?** Sigue la reducción teórica pasando a la regla una función que representa la siguiente llamada. Distingue esa notación del SML que ejecuta el ejercicio.
- **¿Cuándo usarlo?** Al estudiar cómo se explica la recursividad en cálculo lambda.

### Fibonacci

- **¿Por qué?** Una llamada solo termina si se sabe qué devolver para casos pequeños.
- **¿Para qué?** Para poner a prueba la regla recursiva con un ejemplo conocido.
- **¿Cómo?** Sigue el caso `4`: descompón en `3` y `2`, y detente en los casos base `1` y `2`.
- **¿Cuándo usarlo?** Cuando practiques casos base y llamadas más pequeñas; no como método eficiente para calcular valores grandes.

## Qué trabajé y cómo leer los ejemplos

Relaciono recursión y puntos fijos con Fibonacci. Un punto fijo satisface f(x)=x, pero un combinador de punto fijo permite expresar una función recursiva. La formulación del cálculo lambda debe distinguirse de lo que admite el sistema de tipos y la evaluación estricta de SML.

## Descripción de la actividad

Esta actividad trabaja el uso del combinador Y para expresar funciones recursivas dentro del contexto de la programación funcional.

El ejercicio se centra en la función de Fibonacci, primero desde una perspectiva teórica mediante reducción lambda y luego mediante una implementación en Standard ML.

---

## Objetivo

Comprender cómo una función recursiva puede expresarse como un punto fijo utilizando el combinador Y.

Además, se busca implementar en SML una versión cuasi-recursiva de Fibonacci y comprobar su funcionamiento mediante diferentes pruebas.

---

## Conceptos aplicados

- Programación funcional.
- Cálculo lambda.
- Combinador Y.
- Punto fijo.
- Funciones de orden superior.
- Recursividad.
- Función Fibonacci.
- Reducción beta.
- Standard ML.
- Pruebas en SOSML.

---

## Definición teórica

El combinador Y permite expresar funciones recursivas sin declarar la recursividad directamente dentro de la función original.

Una forma del combinador Y es:

```text
Y ≜ λf.λn.f(Y f)n
```

La función cuasi-recursiva de Fibonacci se expresa como:

```text
Fib = λg.λm. if (m = 1 or m = 2) then 1 else (g(m - 1) + g(m - 2))
```

La actividad solicita reducir la expresión:

```text
(Y Fib)4
```

---

## Implementación en SML

La actividad también solicita expresar el combinador Y en Standard ML:

```sml
val rec Y = fn f => fn n => f (Y f) n
```

Luego se define la versión cuasi-recursiva de Fibonacci y se aplica el combinador Y para obtener una función recursiva funcional.

---

## Archivos de esta carpeta

```text
combinador-y-fibonacci-sml/
├── README.md
├── desarrollo.md
├── solution.sml
└── actividad-combinador-y-fibonacci.pdf
```

El archivo `README.md` presenta la actividad de forma general.

El archivo `desarrollo.md` contiene la explicación organizada de la reducción teórica.

El archivo `solution.sml` contiene la implementación limpia en Standard ML.

El archivo `actividad-combinador-y-fibonacci.pdf` conserva la evidencia documental de la práctica original.

---

## Relación con los archivos originales

El documento original de la actividad se conserva como respaldo académico en:

```text
archivos-originales/programacion-funcional-sml/
```

Esta carpeta contiene una versión organizada, limpia y profesional de la actividad.

---

## Nota sobre datos personales

El PDF complementa la explicación y permite consultar el planteamiento académico de la actividad.

En caso de que el documento original contenga datos personales, se debe subir una versión limpia o censurada.

---

## Estado

Actividad organizada y documentada como parte del portafolio académico de Programación Funcional-SML.

---

[Volver a la materia](../README.md) · [Notación y estados](../../docs/GUIA-DE-LECTURA.md)
