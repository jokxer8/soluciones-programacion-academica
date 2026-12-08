<div align="center">

<h1 align="center"><img src="../assets/readme-banners/07-fundamentos-de-redes.svg" alt="Fundamentos de Redes (Networking Fundamentals)" width="100%"></h1>

</div>

[Inicio](../README.md) · [← Materia 06: Bases de Datos](../06-bases-de-datos) · **Materia 07** · [Materia 08: Sistemas Operativos →](../08-sistemas-operativos) · [Pendientes](../docs/PENDIENTES.md)

![Asignatura](https://img.shields.io/badge/ITT--112--T-Fundamentos%20de%20Redes-1E3A5F)
![Estado: Completado](https://img.shields.io/badge/Estado-Completado-15803D)
![Actividades](https://img.shields.io/badge/Actividades-15%20fichas-0F766E)
![Proyecto](https://img.shields.io/badge/Proyecto-Validado%20en%20simulaci%C3%B3n-15803D)

Fundamentos de Redes · Completado** · [Actividades](actividades/README.md) · [Proyecto final](proyecto-cadena-hotelera/README.md) · [Documentos y evidencias](recursos/README.md) · [Fuentes](referencias/README.md)

## En palabras simples

![En palabras simples · Guía para estudiantes](../assets/readme-banners/en-palabras-simples.svg)

### Equipos y enlaces

- **¿Por qué?** Una red une equipos y servicios que necesitan compartir datos.
- **¿Para qué?** Para entender el recorrido antes de ajustar un equipo.
- **¿Cómo?** Identifica quién envía, por dónde viajan los datos y quién recibe.
- **¿Cuándo usarlo?** Al leer por primera vez un diagrama o una maqueta.

### Direcciones y rutas

- **¿Por qué?** No todos los destinos están en la misma red local.
- **¿Para qué?** Para separar el acceso a un vecino del acceso a otra sede.
- **¿Cómo?** Sigue el tráfico desde el host hasta su puerta de enlace y el siguiente router.
- **¿Cuándo usarlo?** Al conectar oficinas o revisar qué ocurre si falla un enlace.

## Ruta de aprendizaje

**Formación complementaria:** completé **CCNA: Introduction to Networks**, de Cisco Networking Academy. [Ficha de la constancia](https://github.com/jokxer8/jokxer8/blob/main/docs/CERTIFICACIONES.md#ccna-introduction-to-networks). Es evidencia de finalización del curso, no del examen profesional CCNA ni del resultado de estas entregas.

Para revisar una práctica, identifica la topología y el resultado esperado; después abre la entrega o simulador enlazado. Por ejemplo, una prueba de conectividad entre dos equipos demuestra que se alcanzaron en ese escenario, no que todas las rutas o los permisos sean correctos.

| Tramo | Qué practicar | Empieza aquí |
|---|---|---|
| 1 · Reconocer | Hosts, switches, routers, LAN, WAN y medios | [Anatomía](actividades/01-anatomia-visual/README.md) · [Packet Tracer](actividades/02-explorar-packet-tracer/README.md) |
| 2 · Configurar | Consola, IOS, configuración inicial, DHCP | [IOS](actividades/03-navegar-ios/README.md) · [Switch y DHCP](actividades/07-switch-dhcp/README.md) |
| 3 · Direccionar | Binario, hexadecimal, IPv4, subnetting y VLSM | [Conversiones](actividades/08-conversiones/README.md) · [Subredes](actividades/09-subnetting/README.md) |
| 4 · Diagnosticar | Gateway, conectividad local y rutas de ida y retorno | [Gateway](actividades/06-gateway-predeterminado/README.md) · [Rutas estáticas](actividades/10-enrutamiento-estatico/README.md) |
| 5 · Explicar y aplicar | Ethernet, TCP/UDP y una red multisede con RIPv2 | [Capa de enlace](actividades/14-capa-enlace/README.md) · [TCP/UDP](actividades/15-tcp-udp/README.md) · [Proyecto](proyecto-cadena-hotelera/README.md) |

## Simuladores de Packet Tracer

Descarga las [siete redes .pkt de las entregas](simuladores/README.md), incluidos ambos parciales, las prácticas y Cadena Hotelera. Las copias públicas conservan el diseño de la red; los datos de acceso de clase se sustituyeron donde estaban presentes.

## Dónde está cada cosa

| Si quieres… | Empieza aquí |
|---|---|
| Ver lo que se practicó y abrir la entrega | [Fichas en palabras simples](actividades/README.md) · [Tareas y entregas](tareas/README.md) |
| Revisar una evaluación o descargar una simulación | [Parcial 1](parcial-1/README.md) · [Parcial 2](parcial-2/README.md) · [Prácticas de laboratorio](practicas-de-lab/README.md) · [Índice de simuladores](simuladores/README.md) |
| Estudiar un tema o seguir una exposición | [Material de estudio](material-de-estudio/README.md) |
| Inspeccionar un proyecto completo | [Cadena Hotelera: diseño, pruebas e informe](proyecto-cadena-hotelera/README.md) |

El [archivo de la materia](archivo/README.md) contiene el catálogo de procedencia de los 165 archivos y explica cuáles se publicaron, adaptaron o citaron.

## Resultados con evidencia

Para interpretar un resultado, sigue una fila de la [matriz de Cadena Hotelera](proyecto-cadena-hotelera/validacion.md#cómo-leer-una-prueba-sin-confundir-diseño-y-resultado). No extrapoles una prueba a toda la red.

- **Práctica de rutas estáticas:** seis pares de PC con **4 respuestas de 4** en su última prueba registrada en Packet Tracer; hubo pérdidas iniciales y se anotan por separado.
- **Proyecto de Cadena Hotelera:** **5 de 5 escenarios conformes según el informe técnico**: conectividad local, rutas estáticas, RIPv2 y HTTP, IPv6 en una LAN y recuperación de un enlace. No es una instalación real ni una nueva ejecución de las pruebas.

**Estado de la materia en el portafolio: Completado.** No equivale a una certificación CCNA, una nota ni una evaluación en producción. Las fichas distinguen entre evidencias localizadas, archivos sin suficiente contexto y ejemplos didácticos redactados para esta edición. [Qué se incluye y qué se conserva en privado](referencias/README.md).
