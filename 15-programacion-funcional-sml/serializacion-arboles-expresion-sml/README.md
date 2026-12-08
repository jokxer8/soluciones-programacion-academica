
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/15-programacion-funcional-sml-serializacion-arboles-expresion-sml.svg" alt="Serialización de Árboles de Expresión en SML (Expression Tree Serialization in SML)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.sml) · [Evidencia](actividad-serializacion-arboles-expresion.pdf)

![Lenguaje](https://img.shields.io/badge/Lenguaje-SML-purple)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

Puedes dibujar `2 + 3` como un árbol: la suma arriba y los números debajo. Serializar es guardar el árbol de forma que después puedas reconstruirlo. El orden de lectura importa porque no basta con recordar los números: necesitas la forma y las operaciones.

### Formato en prefijo

- **¿Por qué?** A veces conviene identificar primero la operación principal.
- **¿Para qué?** Para leer la expresión en prefijo.
- **¿Cómo?** Para `2 + 3`, visita primero `+`, después `2` y luego `3`.
- **¿Cuándo usarlo?** Cuando el consumidor espera el operador antes de los operandos.

### Formato en infijo

- **¿Por qué?** Queremos leer la expresión como una operación escrita en papel.
- **¿Para qué?** Para escribir el operador entre sus operandos.
- **¿Cómo?** Para `2 + 3`, visita `2`, luego `+` y después `3`; usa paréntesis cuando haga falta conservar agrupación.
- **¿Cuándo usarlo?** Cuando quieras mostrar una expresión aritmética a una persona.

### Formato en postfijo

- **¿Por qué?** Algunos formatos necesitan los valores antes de indicar qué operación hacer.
- **¿Para qué?** Para leer la expresión en postfijo.
- **¿Cómo?** Para `2 + 3`, visita `2` y `3` antes de `+`.
- **¿Cuándo usarlo?** Cuando el formato o evaluador espera primero los operandos.

## Qué trabajé y cómo leer los ejemplos

Represento expresiones con árboles y las convierto a texto. En prefijo, el operador aparece antes de sus operandos; en postfijo, después. En infijo se sitúa entre ellos y los paréntesis permiten conservar la estructura de la expresión.

## Descripción de la actividad

Esta actividad trabaja el uso de tipos de datos recursivos en Standard ML para representar árboles de expresión correspondientes a expresiones aritméticas.

A partir de un tipo de dato `tree`, se construye un árbol binario que representa una expresión matemática y luego se implementan funciones para serializarlo en diferentes recorridos.

---

## Objetivo

Construir funciones en SML que reciban un árbol de expresión como parámetro y produzcan una cadena que represente el recorrido del árbol.

Los recorridos solicitados son:

- Preorden.
- Enorden.
- Postorden.

---

## Conceptos aplicados

- Standard ML.
- Programación funcional.
- Tipos de datos algebraicos.
- Tipos de datos recursivos.
- Árboles binarios.
- Árboles de expresión.
- Pattern matching.
- Recursividad.
- Serialización de estructuras.
- Recorridos de árboles.

---

## Tipo de dato utilizado

El tipo de dato recursivo utilizado para representar el árbol es:

```sml
datatype tree = Leaf | Br of tree * string * tree;
```

Donde:

- `Leaf` representa una hoja vacía.
- `Br` representa una rama con subárbol izquierdo, dato y subárbol derecho.

---

## Expresión representada

La expresión aritmética trabajada es:

```text
(x * 45) + z / (y + 5050)
```

Esta expresión puede representarse mediante un árbol binario donde los operadores funcionan como nodos internos y los operandos como hojas.

---

## Recorridos implementados

### Preorden

Visita primero el nodo actual, luego el subárbol izquierdo y finalmente el subárbol derecho.

```text
raíz - izquierda - derecha
```

### Enorden

Visita primero el subárbol izquierdo, luego el nodo actual y finalmente el subárbol derecho.

```text
izquierda - raíz - derecha
```

### Postorden

Visita primero el subárbol izquierdo, luego el subárbol derecho y finalmente el nodo actual.

```text
izquierda - derecha - raíz
```

---

## Archivos de esta carpeta

```text
serializacion-arboles-expresion-sml/
├── README.md
├── desarrollo.md
├── solution.sml
└── actividad-serializacion-arboles-expresion.pdf
```

El archivo `README.md` presenta la actividad de forma general.

El archivo `desarrollo.md` contiene la explicación organizada del problema y los recorridos.

El archivo `solution.sml` contiene la implementación limpia en Standard ML.

El archivo `actividad-serializacion-arboles-expresion.pdf` conserva la evidencia documental de la práctica original.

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
