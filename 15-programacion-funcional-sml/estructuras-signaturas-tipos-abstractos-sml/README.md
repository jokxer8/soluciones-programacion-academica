
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/15-programacion-funcional-sml-estructuras-signaturas-tipos-abstractos-sml.svg" alt="Estructuras, Signaturas y Tipos Abstractos en SML (Structures, Signatures, and Abstract Types in SML)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.sml) · [Evidencia](actividad-estructuras-signaturas-tipos-abstractos.pdf)

![Lenguaje](https://img.shields.io/badge/Lenguaje-SML-purple)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

Una estructura reúne operaciones relacionadas. Una signatura indica cuáles se pueden usar desde fuera. Piensa en una caja: puedes usar sus botones públicos sin saber cómo están conectados por dentro.

### Signatura de estudiante

- **¿Por qué?** Cambiar la representación interna no debería obligar a reescribir quien la usa.
- **¿Para qué?** Para mantener las mismas operaciones con una lista de asociación o un record.
- **¿Cómo?** Compara las funciones `put` y `get` de ambas versiones y verifica el caso de un campo repetido en los ejemplos.
- **¿Cuándo usarlo?** Cuando varias implementaciones deban compartir la misma interfaz.

### Secuencia abstracta

- **¿Por qué?** Quien consume una secuencia no necesita saber cómo se guardan o unen sus partes.
- **¿Para qué?** Para combinar secuencias sin depender de su representación.
- **¿Cómo?** Une dos secuencias pequeñas y mira el orden cuando las conviertes a lista.
- **¿Cuándo usarlo?** Cuando quieras definir operaciones estables y dejar oculta la estructura interna.

## Qué trabajé y cómo leer los ejemplos

Separo la interfaz de una estructura de su implementación. Una signatura declara los tipos y operaciones disponibles; el tipo abstracto permite utilizarlos sin depender de su representación interna. Los números de los ejemplos son datos de prueba, no identificadores de tipos.

## Descripción de la actividad

Esta actividad trabaja conceptos avanzados de Standard ML relacionados con signaturas, estructuras, tipos abstractos de datos, records, listas de asociación, excepciones y tipos algebraicos.

El ejercicio se divide en dos partes principales:

1. Implementar una signatura de estudiante usando dos estructuras diferentes.
2. Definir una estructura y signatura para un tipo abstracto de secuencia.

---

## Objetivo

Aplicar los mecanismos de modularidad de SML para construir tipos de datos abstractos mediante signaturas y estructuras.

La actividad busca demostrar cómo una misma interfaz puede implementarse con diferentes representaciones internas, manteniendo ocultos los detalles de implementación.

---

## Conceptos aplicados

- Standard ML.
- Programación funcional.
- Signaturas.
- Estructuras.
- Tipos abstractos de datos.
- Encapsulación.
- Listas de asociación.
- Records.
- Excepciones.
- Tipos algebraicos.
- Tipos polimórficos.
- Pruebas de funciones.
- Manejo de errores.

---

## Parte 1: Signatura de estudiante

La primera parte define una signatura llamada `ESTUDIANTE`.

Esta signatura permite crear y manipular datos de un estudiante mediante funciones `put` y `get`.

Las funciones `put` permiten agregar datos como:

- Nombre.
- Apellido.
- ID.
- Género.
- Año académico.
- Índice.

Las funciones `get` permiten recuperar esos valores.

Una regla importante del ejercicio es que cada función `put` solo puede ser llamada una vez para cada propiedad. Si se intenta colocar una propiedad repetida, el programa debe lanzar una excepción.

---

## Implementaciones realizadas

La signatura `ESTUDIANTE` se implementa de dos maneras:

### 1. Estructura con lista de asociación

Utiliza una lista de pares ordenados donde cada elemento contiene:

```text
nombre de la propiedad, valor de la propiedad
```

### 2. Estructura con record

Utiliza un record de SML con campos opcionales.

Cada campo inicia como `NONE` y, al asignarse un valor, pasa a ser `SOME valor`.

---

## Parte 2: Tipo abstracto de secuencia

La segunda parte define una signatura y estructura para representar una secuencia.

Una secuencia puede ser:

- Vacía.
- Una secuencia con un solo elemento.
- Una secuencia formada por la unión de dos secuencias.

La estructura implementa funciones para:

- Agregar un elemento al inicio.
- Agregar un elemento al final.
- Unir dos secuencias.
- Convertir una secuencia a lista.

---

## Corrección aplicada

En la versión documentada se agregan casos de prueba con resultados esperados para mostrar la efectividad de las funciones.

Esto corrige la debilidad señalada en el documento original, donde faltaba mostrar claramente la ejecución y los resultados de los casos de prueba.

---

## Archivos de esta carpeta

```text
estructuras-signaturas-tipos-abstractos-sml/
├── README.md
├── desarrollo.md
├── solution.sml
└── actividad-estructuras-signaturas-tipos-abstractos.pdf
```

El archivo `README.md` presenta la actividad de forma general.

El archivo `desarrollo.md` contiene la explicación organizada de la solución y los casos de prueba.

El archivo `solution.sml` contiene la implementación limpia y corregida en Standard ML.

El archivo `actividad-estructuras-signaturas-tipos-abstractos.pdf` conserva la evidencia documental de la práctica original.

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

Actividad organizada, corregida y documentada como parte del portafolio académico de Programación Funcional-SML.

---

[Volver a la materia](../README.md) · [Notación y estados](../../docs/GUIA-DE-LECTURA.md)
