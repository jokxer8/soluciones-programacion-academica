
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/15-programacion-funcional-sml-map-inferencia-tipos-sml.svg" alt="Función Map e Inferencia de Tipos en SML (Map Function and Type Inference in SML)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.sml) · [Evidencia](actividad-map-inferencia-tipos.pdf)

![Lenguaje](https://img.shields.io/badge/Lenguaje-SML-purple)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

La función `map` aplica la misma regla a cada elemento. Si duplicas `[1, 2, 3]`, obtienes `[2, 4, 6]`. SML puede deducir el tipo de entrada y salida a partir de la función aplicada; no siempre hay que escribirlo.

### Función `map`

- **¿Por qué?** Repetir a mano la misma transformación oculta la regla que comparten los datos.
- **¿Para qué?** Para devolver una lista con un resultado por elemento, en el mismo orden.
- **¿Cómo?** Aplica la regla duplicar a `[1, 2, 3]` para leer `[2, 4, 6]`.
- **¿Cuándo usarlo?** Cuando cada elemento se transforma de forma independiente.

### Inferencia de tipos

- **¿Por qué?** Una función general no tiene que limitarse a cadenas o números.
- **¿Para qué?** Para reconocer qué tipos relaciona `map` en la función, la entrada y la salida.
- **¿Cómo?** Llama `'a` al tipo que recibe la regla y `'b` al que devuelve; `map` lleva una lista de `'a` a una lista de `'b`.
- **¿Cuándo usarlo?** Cuando leas una función reutilizable o quieras entender por qué una aplicación no encaja.

## Qué trabajé y cómo leer los ejemplos

Aplico una función a cada elemento de una lista y sigo la inferencia de tipos. En ('a -> 'b) -> 'a list -> 'b list, 'a y 'b son variables de tipo; list indica una lista y -> separa argumentos y resultado. No son caracteres ni valores que deba escribir el usuario.

## Descripción de la actividad

Esta actividad trabaja la función `map` en Standard ML y el proceso de inferencia de tipos según Hindley-Milner.

El ejercicio consiste en analizar cómo se reduce una llamada a la función `map`, determinar su tipo más general y explicar el razonamiento utilizado para llegar a ese tipo.

---

## Objetivo

Comprender el funcionamiento de la función `map` en programación funcional y analizar cómo el sistema de tipos de SML puede inferir su tipo general.

La actividad busca reforzar conceptos relacionados con funciones de orden superior, listas, aplicación de funciones e inferencia de tipos.

---

## Conceptos aplicados

- Programación funcional.
- Standard ML.
- Funciones de orden superior.
- Función `map`.
- Listas.
- Recursividad.
- Concatenación de cadenas.
- Inferencia de tipos.
- Hindley-Milner.
- Tipos polimórficos.

---

## Función base

La función `map` aplica una función a cada elemento de una lista.

```sml
fun map f [] = []
  | map f (hd::tl) = (f hd) :: (map f tl);
```

Ejemplo:

```sml
map (fn n => 2 * n) [1,2,3,4,5,6,7,8];
```

Resultado esperado:

```text
[2,4,6,8,10,12,14,16]
```

---

## Actividad desarrollada

La llamada analizada es:

```sml
map (fn s => s ^ s) ["uno", "dos", "tres"];
```

La función anónima:

```sml
fn s => s ^ s
```

recibe una cadena y la concatena consigo misma.

Por tanto, el resultado esperado es:

```text
["unouno", "dosdos", "trestres"]
```

---

## Tipo más general de map

El tipo más general de la función `map` es:

```sml
('a -> 'b) -> 'a list -> 'b list
```

Esto significa que `map` recibe:

1. Una función que transforma valores de tipo `'a` en valores de tipo `'b`.
2. Una lista de elementos de tipo `'a`.

Y retorna:

1. Una lista de elementos de tipo `'b`.

---

## Archivos de esta carpeta

```text
map-inferencia-tipos-sml/
├── README.md
├── desarrollo.md
├── solution.sml
└── actividad-map-inferencia-tipos.pdf
```

El archivo `README.md` presenta la actividad de forma general.

El archivo `desarrollo.md` contiene la explicación organizada de la reducción y la inferencia de tipos.

El archivo `solution.sml` contiene la implementación limpia de la función `map` y pruebas en Standard ML.

El archivo `actividad-map-inferencia-tipos.pdf` conserva la evidencia documental de la práctica original.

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
