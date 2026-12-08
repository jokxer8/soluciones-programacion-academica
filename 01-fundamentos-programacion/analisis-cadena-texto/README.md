
<div align="center">

<h1 align="center"><img src="../../assets/readme-banners/01-fundamentos-programacion-analisis-cadena-texto.svg" alt="Análisis de Cadena de Texto (Text String Analysis)" width="100%"></h1>


</div>

[Inicio](../../README.md) · [Materia](../README.md) · [Desarrollo](desarrollo.md) · [Código](solution.cs)

![Lenguaje](https://img.shields.io/badge/Lenguaje-C%23-blue)

## En palabras simples

![En palabras simples · Guía para estudiantes](../../assets/readme-banners/en-palabras-simples.svg)

Una cadena es un texto. El programa lo revisa carácter por carácter para contar o clasificar lo que encuentra. Prueba a recorrer `Hola 2` con el dedo: el espacio y el número también ocupan un lugar.

- **¿Por qué?** Para el programa, un espacio o un dígito también ocupa una posición del texto.
- **¿Para qué?** Para recorrer y clasificar caracteres según las reglas del ejercicio.
- **¿Cómo?** Recorre `Hola 2` carácter por carácter; identifica las letras, el espacio y `2` sin saltarte ninguno.
- **¿Cuándo usarlo?** Cuando necesitas contar o distinguir tipos de caracteres, no palabras completas.

## Qué trabajé y cómo leer los ejemplos

Analizo una frase mediante recorridos y contadores. La cantidad de caracteres incluye los espacios que se conserven en la entrada; la cantidad de palabras depende de cómo el programa separa el texto. Conviene distinguir ambos resultados antes de compararlos.

## Planteamiento

Este ejercicio consiste en leer una frase ingresada por el usuario y realizar diferentes análisis sobre su contenido.

El programa determina:

- Cantidad de caracteres.
- Cantidad de palabras.
- Cantidad de vocales.
- Cantidad de consonantes.
- Texto invertido.

## Objetivo

Aplicar conceptos fundamentales de programación utilizando cadenas de texto, ciclos, condicionales y métodos.

## Entrada

El programa solicita al usuario una frase o texto.

Ejemplo:

```text
Ingrese una frase: Programar en C# es importante
```

## Salida

El programa muestra un resumen del análisis realizado.

Ejemplo:

```text
Cantidad de caracteres: 29
Cantidad de palabras: 5
Cantidad de vocales: 10
Cantidad de consonantes: 14
Texto invertido: etnatropmi se #C ne ramargorP
```

## Conceptos aplicados

- Entrada de datos
- Cadenas de texto
- Métodos
- Ciclos
- Condicionales
- Validación básica
- Manipulación de caracteres
- Separación de responsabilidades

## Análisis del algoritmo

El programa recibe una frase y utiliza varios métodos para analizarla.

Cada método realiza una tarea específica: contar palabras, contar vocales, contar consonantes o invertir el texto.

Esto permite organizar mejor el código y evitar que toda la lógica esté concentrada en el método principal.

## Complejidad

- Tiempo: O(n)
- Espacio: O(n)

Donde n representa la cantidad de caracteres de la frase.

## Lenguaje utilizado

C#

---

[Volver a la materia](../README.md) · [Notación y estados](../../docs/GUIA-DE-LECTURA.md)
