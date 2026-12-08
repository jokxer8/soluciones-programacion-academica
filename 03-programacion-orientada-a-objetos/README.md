
<div align="center">

<h1 align="center"><img src="../assets/readme-banners/03-programacion-orientada-a-objetos.svg" alt="Programación Orientada a Objetos (Object-Oriented Programming)" width="100%"></h1>


</div>

[Inicio](../README.md) · [← Materia 02: Fundamentos de Sistemas Computacionales](../02-fundamentos-sistemas-computacionales) · **Materia 03** · [Materia 04: Algoritmos Clásicos y Estructuras de Datos →](../04-algoritmo-clasico-y-estructura-de-datos) · [Pendientes](../docs/PENDIENTES.md)


![Lenguaje](https://img.shields.io/badge/Lenguaje-C%23-blue)
![Nivel](https://img.shields.io/badge/Nivel-Intermedio%20a%20Avanzado-orange)
![Estado](https://img.shields.io/badge/Estado-Completado-brightgreen)

En esta materia organicé soluciones en C# mediante clases y objetos. Los cinco ejercicios muestran cómo represento datos, valido su estado y distribuyo responsabilidades entre clases.

---

## En palabras simples

![En palabras simples · Guía para estudiantes](../assets/readme-banners/en-palabras-simples.svg)

Un objeto junta datos y acciones de una misma cosa. Empieza por el teléfono o la agenda; después mira cómo el ejemplo de nómina deja que cada tipo de trabajador calcule su pago de forma distinta.

- **¿Por qué?** Si los datos y sus reglas están dispersos, resulta fácil crear estados inválidos o duplicar lógica.
- **¿Para qué?** Para reunir información y comportamiento en clases con responsabilidades claras.
- **¿Cómo?** Modela una cita como objeto y deja el listado en una agenda; compara ese reparto con el de teléfono, avisos o nómina.
- **¿Cuándo usarlo?** Cuando varias partes del programa comparten entidades con datos, reglas y acciones propias.

## Objetivo de la materia

Evidenciar la capacidad de diseñar soluciones organizadas mediante objetos, separando responsabilidades y aplicando estructuras reutilizables, mantenibles y extensibles.

Esta sección representa un avance desde la programación estructurada hacia el diseño de programas más cercanos a situaciones reales.

---

## Ejercicios incluidos

| Ejercicio | Descripción | Conceptos aplicados |
|---|---|---|
| [Teléfono móvil POO](telefono-movil-poo) | Modela un teléfono móvil compuesto por batería y pantalla. | Clases, objetos, composición, propiedades, métodos |
| [Matriz 2x2 POO](matriz-2x2-poo) | Representa una matriz 2x2 y permite calcular su determinante e inversa. | Clases, constructores, métodos, validación |
| [Agenda de citas POO](agenda-citas-poo) | Registra y muestra citas dentro de una agenda médica. | Enumeraciones, listas, excepciones, encapsulación |
| [Avisos con archivo y serialización](avisos-archivo-serializacion-poo) | Administra avisos, genera reportes TXT y serializa datos en JSON. | Archivos, listas, JSON, serialización, deserialización |
| [Sistema de nómina con polimorfismo](sistema-nomina-polimorfismo-poo) | Calcula salarios de diferentes tipos de empleados usando polimorfismo. | Abstracción, herencia, clases abstractas, sobrescritura, polimorfismo |

---

## Organización actual

```text
03-programacion-orientada-a-objetos/
├── agenda-citas-poo/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── avisos-archivo-serializacion-poo/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── matriz-2x2-poo/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── sistema-nomina-polimorfismo-poo/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
├── telefono-movil-poo/
│   ├── README.md
│   ├── desarrollo.md
│   └── solution.cs
│
└── README.md
```

---

## Habilidades evidenciadas

Esta carpeta demuestra habilidades en:

- Diseño de clases y objetos.
- Uso de constructores.
- Aplicación de encapsulación.
- Organización de responsabilidades dentro del código.
- Composición entre objetos.
- Manejo de listas.
- Uso de enumeraciones.
- Validación de datos.
- Manejo de excepciones.
- Lectura y escritura de archivos.
- Serialización y deserialización JSON.
- Herencia entre clases.
- Uso de clases abstractas.
- Aplicación de polimorfismo.
- Sobrescritura de métodos.
- Diseño de soluciones extensibles.

---

## Enfoque académico

Los ejercicios de esta sección muestran una transición desde programas estructurados hacia soluciones organizadas mediante objetos.

Cada ejercicio representa un escenario donde los datos y comportamientos se agrupan dentro de clases, permitiendo construir programas más claros, reutilizables y fáciles de mantener.

---

## Ejercicio destacado

El ejercicio más avanzado de esta carpeta es:

```text
sistema-nomina-polimorfismo-poo
```

Este ejercicio evidencia un uso más completo de programación orientada a objetos, porque integra:

- Clase abstracta.
- Herencia.
- Métodos abstractos.
- Sobrescritura de métodos.
- Lista de objetos de una clase base.
- Polimorfismo en tiempo de ejecución.
- Separación de responsabilidades.

---

## Organización de cada ejercicio

Cada ejercicio está organizado en una carpeta independiente con la siguiente estructura:

```text
nombre-del-ejercicio/
├── README.md
├── desarrollo.md
└── solution.cs
```

El archivo `README.md` describe el problema, el objetivo, los conceptos aplicados, la estructura del programa y el análisis de la solución.

El archivo `solution.cs` contiene la implementación en C#.

---

## Nivel de dificultad

Los ejercicios de esta sección van desde un nivel intermedio hasta un nivel avanzado.

El propósito principal es demostrar que el código puede organizarse mediante objetos y que una solución puede crecer sin perder claridad ni estructura.

---

## Lenguaje utilizado

C#

---

## Recorrido de la materia

En la tabla de actividades se puede abrir cada trabajo y consultar su objetivo, explicación, solución y documentos de apoyo. Los ejemplos se leen junto con sus unidades y condiciones; los resultados ejecutados se identifican con su informe de pruebas.

[Cómo leer la notación y los estados](../docs/GUIA-DE-LECTURA.md) · [Criterios de presentación](../docs/GUIA-DE-ESTILO.md)
