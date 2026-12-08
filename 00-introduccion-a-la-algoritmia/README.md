
<div align="center">

<h1 align="center"><img src="../assets/readme-banners/00-introduccion-a-la-algoritmia.svg" alt="Introducción a la Algoritmia (Introduction to Algorithms)" width="100%"></h1>


</div>

[Inicio](../README.md) · Inicio del plan numerado · **Materia 00** · [Materia 01: Fundamentos de Programación →](../01-fundamentos-programacion) · [Pendientes](../docs/PENDIENTES.md)


![Lenguaje](https://img.shields.io/badge/Lenguaje-C%2B%2B-blue)
![Materia](https://img.shields.io/badge/Materia-Introducción%20a%20la%20Algoritmia-green)
![Estado](https://img.shields.io/badge/Estado-Completado%20con%20alcance%20documentado-brightgreen)

En esta materia di mis primeros pasos al analizar problemas, escribir algoritmos, dibujar diagramas de flujo y convertirlos en programas C++. En el programa de estudios de la PUCMM, la asignatura se denomina «Introducción a la Algoritmia» (ICC-101). La ubico antes de Fundamentos de Programación para seguir la progresión de mis estudios.

---

## En palabras simples

![En palabras simples · Guía para estudiantes](../assets/readme-banners/en-palabras-simples.svg)

Empieza con una situación pequeña y anota qué datos entran, qué pasos sigues y qué respuesta sale. Los diagramas, las trazas a mano y el C++ muestran tres maneras de representar los mismos pasos.

- **¿Por qué?** Poner los pasos en papel evita empezar a programar sin saber qué resultado se espera.
- **¿Para qué?** Para convertir una situación en entradas, decisiones y una salida comprobable.
- **¿Cómo?** Haz primero una traza con datos pequeños y luego compara la salida del programa.
- **¿Cuándo usarlo?** Antes de implementar un problema nuevo en el que aún estás decidiendo qué pasos seguir.

## Objetivo de la materia

Relacionar las entradas de un problema con los pasos necesarios para obtener una salida. Las actividades muestran cómo utilizo variables, asignaciones, condiciones, ciclos y cadenas, y cómo comparo un algoritmo con su implementación.

## Actividades incluidas

| Actividad | Qué trabajé | Material |
|---|---|---|
| [Fundamentos de algoritmia y lectura inicial](fundamentos-algoritmia) | Relacionar un problema, un algoritmo y su implementación. | Documentación |
| [Triángulo rectángulo: hipotenusa, área y perímetro](triangulo-rectangulo) | Traducir las relaciones geométricas a un algoritmo y un programa C++. | C++ y documentación |
| [Pirámide de asteriscos y revisión entre grupos](piramide-asteriscos) | Aplicar validaciones y ciclos anidados para construir un patrón. | C++ y documentación |
| [Búsqueda de coincidencias en un texto](busqueda-coincidencias-texto) | Recorrer las apariciones de una cadena mediante std::string::find. | C++ y documentación |
| [Asignaciones y diagramas secuenciales](ejercicios-secuenciales) | Seguir cómo cambia el valor de una variable después de cada instrucción. | C++ y documentación |
| [Fibonacci: ciclos y corrida manual](fibonacci-traza) | Relacionar la actualización de variables con la secuencia generada. | C++ y documentación |
| [Primer parcial: comisiones y calificaciones](enunciados-primer-parcial) | Dos soluciones C++ nuevas para comisiones y clasificación de calificaciones; se aclaran los límites solapados. | C++ y documentación |

---

## Organización

Cada actividad contiene un README con el planteamiento y sus documentos, y un desarrollo con el razonamiento y ejemplos. Cinco actividades tienen `solution.cpp`; el primer parcial agrega dos programas independientes (`solution-comisiones.cpp` y `solution-calificaciones.cpp`), identificados como elaboraciones nuevas. Los diagramas, textos y entregas grupales se enlazan desde [documentos de apoyo](../archivos-originales/introduccion-programacion/README.md).

## Estructura de la sección

```text
00-introduccion-a-la-algoritmia/
├── fundamentos-algoritmia/
├── ejercicios-secuenciales/
├── triangulo-rectangulo/
├── piramide-asteriscos/
├── busqueda-coincidencias-texto/
├── fibonacci-traza/
├── enunciados-primer-parcial/
├── tests/
├── README.md
└── VALIDACION.md
```

## Herramientas y conceptos

- C++17 para las versiones compilables; C++ como lenguaje de las entregas.
- Pseudocódigo y diagramas de flujo; RAPTOR para el diagrama editable del triángulo.
- Entrada, proceso y salida; variables y asignaciones.
- Decisiones, ciclos, cadenas y comprobación manual de resultados.
- Investigación y revisión entre grupos, conservando los créditos.

## Cómo recorrer los trabajos

Comienzo por los fundamentos y las asignaciones, y después reviso los cálculos, los ciclos y el tratamiento de texto. Los números 3.9–3.12 identifican ejercicios; los números de grupo identifican equipos distintos en cada entrega. Las unidades, índices y porcentajes se explican junto a cada ejemplo.

Para compilar una solución con GCC: `g++ -std=c++17 -Wall -Wextra -pedantic solution.cpp -o programa`. En una consola de desarrollo de Visual Studio: `cl /std:c++17 /EHsc /W4 /utf-8 solution.cpp`. Compilo cada archivo por separado.

## Estado y resultados

Los cinco programas del conjunto principal pasan **32 casos de prueba, sin fallos**, tanto en Windows local como en [GitHub Actions](https://github.com/jokxer8/soluciones-programacion-academica/actions/runs/38982024711). Los dos programas nuevos del primer parcial no están incluidos en ese conteo histórico de 32; la batería ampliada compiló los siete programas y pasó **53 casos con 0 fallidos** en [GitHub Actions](https://github.com/jokxer8/soluciones-programacion-academica/actions/runs/43595819295).

El triángulo también cuenta con [ejecución real en RAPTOR](triangulo-rectangulo/PRUEBAS-RAPTOR.md): se documentó el fallo de la entrega original y se añadió un diagrama corregido con **siete casos numéricos comprobados**. El informe explica su relación con el pseudocódigo y el C++, sin confundir las versiones ni sus pruebas.


La sección reúne siete actividades, siete programas C++ independientes y documentos de lectura, diagramación y evaluación. Las diferencias entre entregas y versiones compilables están descritas en [VALIDACION.md](VALIDACION.md). El primer parcial conserva su enunciado original y ahora incluye dos soluciones nuevas, no atribuibles a la entrega histórica. El informe de resultados generales de la clase, los libros y los videos docentes no se publican como evidencia de trabajo propio.

[Validación](VALIDACION.md) · [Inventario](../archivos-originales/introduccion-programacion/INVENTARIO.md) · [Guía de lectura](../docs/GUIA-DE-LECTURA.md)

---

## Relación entre documentos y programas

| Material | Qué aporta | Dónde lo consulto |
|---|---|---|
| README de actividad | Problema, entradas, salidas y ejemplo. | Tabla de actividades. |
| Desarrollo | Recorridos manuales, decisiones, versiones y límites. | Dentro de cada actividad. |
| `solution.cpp` | Programa independiente preparado para compilar. | Cinco actividades con código; el parcial aporta dos fuentes adicionales. |
| Documentos académicos | Reporte, investigación, diagramas, textos y rúbricas. | [Documentos de apoyo](../archivos-originales/introduccion-programacion/README.md). |
| Pruebas | Entradas comprobadas, salidas y estado de cada caso. | [Informe](VALIDACION.md) y [registro](tests/results-windows.json). |

## Qué aprendí al comparar las versiones

Un diagrama y un programa pueden partir del mismo problema y aun así diferir en una condición o un incremento. En el triángulo comparo métodos para obtener la raíz; en la pirámide, la sangría de cada fila; y en el texto, el significado de «coincidencia». Mantengo esas diferencias visibles para explicar el razonamiento y las correcciones.

La organización sigue la de [Bases de Datos](../06-bases-de-datos/README.md): planteamiento, desarrollo, solución disponible, documentos y validación. El tipo de evidencia cambia con la actividad: una lectura o un enunciado no se presenta como un programa ejecutado.

[Pendientes del repositorio](../docs/PENDIENTES.md) · [Volver al inicio](../README.md)

[Cómo leer la notación y los estados](../docs/GUIA-DE-LECTURA.md) · [Criterios de presentación](../docs/GUIA-DE-ESTILO.md)
