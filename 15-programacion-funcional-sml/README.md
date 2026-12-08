
<div align="center">

<h1 align="center"><img src="../assets/readme-banners/15-programacion-funcional-sml.svg" alt="Programación Funcional-SML (Functional Programming — SML)" width="100%"></h1>


</div>

[Inicio](../README.md) · [← Materia 14: Contabilidad para Ciencias de la Computación](../14-contabilidad-para-ciencias-de-la-computacion) · **Materia 15** · Fin del plan numerado · [Pendientes](../docs/PENDIENTES.md)


![Lenguaje](https://img.shields.io/badge/Lenguaje-SML-purple)
![Paradigma](https://img.shields.io/badge/Paradigma-Programaci%C3%B3n%20Funcional-blue)
![Estado](https://img.shields.io/badge/Estado-Completado-brightgreen)

En esta materia trabajé programación funcional con Standard ML y fundamentos de cálculo lambda. Las seis actividades relacionan funciones, tipos, recursión, módulos y estructuras de datos.

---

## En palabras simples

![En palabras simples · Guía para estudiantes](../assets/readme-banners/en-palabras-simples.svg)

Estas actividades estudian cómo combinar funciones y transformar datos. Empieza con una sustitución pequeña o con map; luego sigue hacia módulos, árboles y listas que calculan valores al pedirlos.

- **¿Por qué?** Una misma transformación puede expresarse sin controlar cada paso ni cambiar los datos originales.
- **¿Para qué?** Para leer y construir funciones, transformar listas y organizar soluciones en módulos.
- **¿Cómo?** Abre primero cálculo lambda y `map`; prueba una entrada pequeña y sigue después con listas perezosas, módulos o árboles.
- **¿Cuándo usarlo?** Cuando quieras explicar qué recibe una función, qué devuelve y cómo combinarla con otras.

## Objetivo de la materia

Presentar ejercicios y actividades desarrolladas durante la formación académica en programación funcional, organizadas de manera clara, documentada y profesional.

Esta sección complementa los ejercicios de programación estructurada, programación orientada a objetos y análisis de algoritmos, mostrando el dominio de otro paradigma de programación.

---

## Actividades incluidas

| Actividad | Descripción | Conceptos aplicados |
|---|---|---|
| [Cálculo Lambda - Fundamentos](calculo-lambda-fundamentos) | Actividad teórica sobre árboles de sintaxis, sustituciones y reducciones beta. | Cálculo lambda, abstracción, sustitución, reducción beta, forma normal |
| [Combinador Y y Fibonacci en SML](combinador-y-fibonacci-sml) | Actividad teórico-práctica sobre recursividad mediante el combinador Y y la función Fibonacci. | Combinador Y, punto fijo, Fibonacci, recursividad, funciones de orden superior |
| [Función Map e Inferencia de Tipos en SML](map-inferencia-tipos-sml) | Actividad sobre la función `map`, reducción de llamadas e inferencia de tipos Hindley-Milner. | Map, listas, funciones de orden superior, recursividad, Hindley-Milner |
| [Serialización de Árboles de Expresión en SML](serializacion-arboles-expresion-sml) | Actividad sobre árboles binarios de expresión y recorridos en preorden, enorden y postorden. | Tipos recursivos, árboles, pattern matching, recursividad, serialización |
| [Estructuras, Signaturas y Tipos Abstractos en SML](estructuras-signaturas-tipos-abstractos-sml) | Actividad sobre modularidad, tipos abstractos, estructuras, signaturas, records, listas de asociación y secuencias. | Signaturas, estructuras, tipos abstractos, records, listas de asociación, excepciones |
| [Listas Perezosas en SML](listas-perezosas-sml) | Actividad sobre secuencias infinitas, evaluación diferida, múltiplos, factoriales y Fibonacci. | Listas perezosas, evaluación diferida, secuencias infinitas, mapSeq, filterSeq, factorial, Fibonacci |

---

## Organización actual

```text
15-programacion-funcional-sml/
├── calculo-lambda-fundamentos/
│   ├── README.md
│   ├── desarrollo.md
│   └── actividad-calculo-lambda-fundamentos.pdf
│
├── combinador-y-fibonacci-sml/
│   ├── README.md
│   ├── desarrollo.md
│   ├── solution.sml
│   └── actividad-combinador-y-fibonacci.pdf
│
├── map-inferencia-tipos-sml/
│   ├── README.md
│   ├── desarrollo.md
│   ├── solution.sml
│   └── actividad-map-inferencia-tipos.pdf
│
├── serializacion-arboles-expresion-sml/
│   ├── README.md
│   ├── desarrollo.md
│   ├── solution.sml
│   └── actividad-serializacion-arboles-expresion.pdf
│
├── estructuras-signaturas-tipos-abstractos-sml/
│   ├── README.md
│   ├── desarrollo.md
│   ├── solution.sml
│   └── actividad-estructuras-signaturas-tipos-abstractos.pdf
│
├── listas-perezosas-sml/
│   ├── README.md
│   ├── desarrollo.md
│   ├── solution.sml
│   └── actividad-listas-perezosas-sml.pdf
│
└── README.md
```

---

## Habilidades evidenciadas

Esta carpeta evidencia habilidades en:

- Comprensión del cálculo lambda.
- Interpretación de expresiones funcionales.
- Aplicación de sustituciones y reducciones beta.
- Comprensión del combinador Y.
- Uso de funciones de orden superior.
- Aplicación de recursividad.
- Implementación de funciones en Standard ML.
- Manejo de listas.
- Uso de la función `map`.
- Inferencia de tipos mediante Hindley-Milner.
- Comprensión de tipos polimórficos.
- Definición de tipos de datos recursivos.
- Representación de árboles binarios.
- Serialización de árboles de expresión.
- Uso de pattern matching.
- Definición de signaturas.
- Implementación de estructuras.
- Uso de tipos abstractos de datos.
- Manejo de records.
- Uso de listas de asociación.
- Manejo de excepciones.
- Diseño de pruebas para validar funciones.
- Construcción de listas perezosas.
- Simulación de evaluación diferida en SML.
- Generación de secuencias infinitas.
- Resolución de problemas mediante programación funcional.
- Organización profesional de soluciones académicas en GitHub.

---

## Enfoque académico

Esta sección evidencia una base importante del pensamiento funcional.

Las actividades muestran tanto la parte teórica de la programación funcional, mediante cálculo lambda y reducciones, como la parte práctica, mediante código en Standard ML, funciones de orden superior, tipos recursivos, estructuras, signaturas y listas perezosas.

---

## Organización de cada actividad

Cada actividad está organizada en una carpeta independiente con una estructura similar a:

```text
nombre-de-la-actividad/
├── README.md
├── desarrollo.md
├── solution.sml
└── evidencia.pdf
```

No todas las actividades incluyen `solution.sml`, porque algunas son principalmente teóricas. En esos casos, la actividad se documenta mediante `README.md`, `desarrollo.md` y evidencia en PDF.

---

## Relación con archivos originales

Los documentos originales utilizados como base académica se conservan en:

```text
archivos-originales/programacion-funcional-sml/
```

La carpeta actual contiene las versiones limpias, explicadas y documentadas de las actividades seleccionadas.

---

## Lenguaje utilizado

Standard ML

---

## Estado de la sección

Esta sección queda completada con seis actividades representativas de la asignatura, cubriendo fundamentos teóricos y prácticos de programación funcional con SML.

---

## Recorrido de la materia

En la tabla de actividades se puede abrir cada trabajo y consultar su objetivo, explicación, solución y documentos de apoyo. Los ejemplos se leen junto con sus unidades y condiciones; los resultados ejecutados se identifican con su informe de pruebas.

[Cómo leer la notación y los estados](../docs/GUIA-DE-LECTURA.md) · [Criterios de presentación](../docs/GUIA-DE-ESTILO.md)
