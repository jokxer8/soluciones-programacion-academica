# Guía de presentación del portafolio

Las 16 materias comparten la misma navegación, incluidas las pendientes. Las insignias y los accesos a materiales reflejan lo que cada materia tiene disponible. Las actividades conservan el contenido académico y sus explicaciones particulares; la uniformidad facilita encontrarlos sin reducirlos a textos idénticos.

## Portada y recorrido entre materias

Debajo del banner va la ruta académica: **Inicio · anterior · materia actual · siguiente · Pendientes**. La materia 00 indica el comienzo y la 15 el final. Las materias pendientes 11 a 14 forman parte de la ruta; sus portadas indican que todavía no hay material. Los accesos locales, como actividades, proyecto e inventario, van en una línea aparte, sin sustituir la ruta.

Antes de publicar, abre la portada en GitHub y comprueba los enlaces en ambos sentidos, el estado de la materia y el texto visible del banner. Guarda los SVG en UTF-8 y revisa la imagen renderizada: que el código XML abra no garantiza que las tildes y signos se lean bien.

## En palabras simples

![En palabras simples · Guía para estudiantes](../assets/readme-banners/en-palabras-simples.svg)

La misma ruta se repite en las actividades: explicación breve primero, desarrollo y evidencia después. En cada ficha didáctica responde:

- **¿Por qué?** Explica qué problema o necesidad justifica el tema.
- **¿Para qué?** Di qué resultado concreto permite obtener.
- **¿Cómo?** Describe el procedimiento en palabras sencillas. Añade un ejemplo breve o una ilustración cuando ayude a practicar.
- **¿Cuándo usarlo?** Da una situación en la que sirve y, si aplica, una condición que deba cumplirse.

Si una guía tiene varios capítulos, pon las cuatro respuestas en cada tema tratado dentro de su capítulo. Si una ficha agrupa ejercicios, responde por separado para cada uno. Enlaza el desarrollo y la evidencia sin duplicarlos. Si solo existe un enunciado, describe cómo abordarlo y conserva su estado; un ejemplo propuesto no se presenta como una prueba ejecutada ni como una entrega. Los índices e inventarios enlazan a la ficha que enseña el tema.

## Estructura común de una actividad

- `README.md`: descripción, objetivo, ejemplos y enlaces de navegación.
- `desarrollo.md`: razonamiento, conceptos, estructura o complejidad según corresponda.
- Código con los nombres ya establecidos; los programas independientes se mantienen separados.
- Evidencia documental cuando existe, enlazada a su ubicación real, con créditos y tratamiento de datos personales.

La barra de cada actividad enlaza Inicio, Materia, Desarrollo y el código disponible. Solo se muestra Evidencia si existe un PDF local; los respaldos externos a la actividad se enlazan en su contenido. No se crean entregas ni resultados para llenar una plantilla.

## Criterios visuales

Se mantienen títulos Markdown, tablas comparables, bloques de código con lenguaje e insignias de Shields: azul para C/C#, morado para SML, gris para SQL y verde para estados documentados. Las portadas del perfil y del repositorio usan la misma paleta. Las materias enlazan a sus vecinas y al índice general.

### Niveles de navegación

La portada del repositorio y cada materia conservan su banner. En los subíndices y fichas de Sistemas Operativos e Ingeniería de Software se usa una cabecera compacta: icono con etiqueta, número de materia, enlace al índice general y enlace a la carpeta superior. Esto da continuidad sin repetir una imagen grande.

En el índice general, el campo de estado de las materias solo admite **Completado** o **Pendiente**. Las pruebas ejecutadas, los créditos y las limitaciones se leen junto a la evidencia. Los indicadores de portada deben llevar alcance verificable y no se usan como calificaciones.

## Cobertura y redacción

Las carpetas con actividades mantienen una navegación y una presentación común, con tablas e insignias cuando ayudan a recorrer el material. Los índices reflejan los archivos presentes y distinguen con claridad entre enunciados, entregas, soluciones documentadas y resultados ejecutados.

La revisión visual y documental no equivale a ejecutar de nuevo todos los ejercicios. Los resultados comprobados siguen ligados a sus informes; la mejora de contraseñas del hotel tiene pruebas propias. La materia 04 registra por separado las entregas disponibles, el archivo de práctica que falta y las actividades que todavía no han pasado una validación independiente.

[Inicio](../README.md) · [Pendientes](PENDIENTES.md)

Escribo las explicaciones desde el trabajo realizado: qué resuelvo, cómo lo organizo y qué resultado espero. Defino las siglas al usarlas y acompaño cifras, porcentajes y patrones de bits con su significado. Conservo los créditos de trabajos en equipo y distingo los enunciados sin solución de las entregas resueltas.

Los enlaces de documentación apuntan al contenido publicado. Los inventarios identifican documentos y versiones sin incluir la ubicación de los materiales en mi computadora. En `archivos-originales/` se conservan los nombres de origen para mantener la trazabilidad; los nombres normalizados se aplican a las entregas organizadas en las carpetas de cada materia, y sus índices conservan los títulos académicos originales. La [guía de lectura](GUIA-DE-LECTURA.md) reúne la notación compartida.
