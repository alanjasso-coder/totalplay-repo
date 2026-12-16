# Mapa del FigJam «Scratchpad del sprint»

**Estado:** propuesta, **sin aplicar** al tablero · **Fecha:** 2026-12-16 · **Tablero:** [Scratchpad del sprint](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint)

**Para qué sirve:** el tablero junta el trabajo de tres épocas en un solo lienzo y es difícil de recorrer. Este documento dice a qué zona iría cada sección y con qué nombre, para revisarlo **antes** de mover nada. Sigue la misma lógica que el repo ([`estructura-del-repo.md`](./estructura-del-repo.md)): primero qué es cada cosa (vigente, histórico, en pausa, referencia) y, dentro de lo vigente, la etapa del recorrido de compra, con los mismos números que `portal-web/`.

## Cómo se hizo y qué límites tiene

- El 2026-12-16 se descargó el tablero completo con el acceso de Figma. Pesa unos 1.3 millones de caracteres, así que se analizó su **estructura**: nombre, ID, posición, tamaño y conteo de elementos de cada sección, más los primeros textos de algunas.
- **No se leyó el contenido completo de cada sección.** La zona propuesta sale del nombre, de la posición y de lo que ya sabe el repo. Donde hay duda, la confianza es **Baja** y está listada en «Por confirmar».
- Son **65 secciones de primer nivel** (160 contando las anidadas, que se mueven con su sección madre). Confianza: **26 Alta, 28 Media, 11 Baja**.
- Al **mover** una sección su ID se conserva, así que los enlaces que ya existen en docs, Jira y Figma siguen funcionando. Copiar y pegar sí crea un ID nuevo: por eso el plan es mover, no copiar.

## Lo que hay hoy

- **Tres épocas mezcladas.** El rediseño de la app (octubre, en pausa) está a la izquierda y al centro; el login y los sellers de octubre y noviembre, a la derecha; el trabajo de diciembre (CLP, préstamo, salud, auditoría), en la esquina inferior derecha, a más de 100 mil px del origen.
- **Duplicados y versiones:** «NOTION backlog» dos veces, «Matriz perfiles × momentos» con su V2, y los diagramas de sellers v3, v4 y v5.
- **Nombres con errata o inconsistentes:** «Perifiles», «genstióm», «referecnia», mayúsculas mezcladas y una sección sin nombre y vacía.
- **156 stickies, 90 conectores y unas 90 figuras sueltos**, fuera de toda sección (ver «Elementos sueltos»).
- Las dos pruebas de compra de TPGO **no son duplicadas**: una es de nuevo cliente y la otra de cliente Telco.

## Zonas propuestas

| Zona | Qué va | Estado | Secciones |
|---|---|---|---:|
| **00 · Índice** | Mapa del tablero con enlaces a cada zona, leyenda y reglas de nombres. Queda donde abre el tablero. | nueva | 0 |
| **01 · Planeación semanal** | Una sección por semana: accionables, preguntas y preparación de sesiones. | vigente | 1 |
| **10 · Catálogo y categorías** | CLP, PLP, Page Designer y correcciones de categorías. | vigente | 2 |
| **30 · Acceso y cuenta** | Login, registro, Mi cuenta y auditoría de acceso. | vigente | 5 |
| **40 · Checkout y pago** | Checkout, pruebas de compra, Préstamo Totalplay y plazos fijos. | vigente | 4 |
| **60 · Sellers** | Registro y onboarding de sellers: flujo vigente, inventario y sesiones con TI. | vigente | 5 |
| **70 · Experiencias y salud** | Experiencias (antes Servicios) y taller de salud. | vigente | 1 |
| **80 · Histórico del portal** | Trabajo del portal que ya pasó o se estacionó: login de octubre, análisis del ecosistema. | histórico | 15 |
| **90 · En pausa** | Rediseño de la app y Web Commerce: perfiles, flujos progresivos, backlog de workshops. | en pausa | 23 |
| **RF · Referencia** | Material de apoyo que no es un entregable: moodboard, banners, herramientas. | referencia | 4 |
| **DU · Duplicados y versiones anteriores** | Copias y versiones viejas. Nada se borra hasta que Alan lo confirme. | pendiente de decidir | 4 |
| **PC · Por clasificar** | Lo que no tiene dueño claro: secciones vacías y stickies sueltos. | pendiente de decidir | 1 |

**Disposición sugerida:** fila superior con lo vigente, de izquierda a derecha en el orden de la tabla (00, 01, 10, 30, 40, 60, 70); debajo, 80, RF, DU y PC; y al final, 90 En pausa. El índice **00** queda en el punto donde abre el tablero, para que lo primero que se vea sea el mapa y lo vigente justo al lado.

## Mapa sección por sección

Columnas: **ID** (enlaza a la sección) · **Nombre hoy** · **Nombre propuesto** · **Qué contiene** · **Posición** en miles de px (x, y) · **Confianza** · **Nota**.

### 01 · Planeación semanal (1)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [936:14775](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=936-14775) | week 7 a 11 | 01 · week 7 a 11 | 11 stickies, 6 figuras | 84, 103 | Alta | Plan de la semana del 7 al 11 dic (ya pasó). Falta la sección de la semana del 14 al 18. |

### 10 · Catálogo y categorías (2)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [926:14763](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=926-14763) | page designer/sesion Nalle | 10 · page designer/sesion Nalle | 2 stickies, 1 figura, 9 anidadas | 72, 102 | Alta | Sesión sobre Page Designer y el front de TI. |
| [1004:15030](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1004-15030) | correcciones CLP | 10 · correcciones CLP | 1 sticky | 86, 108 | Alta |  |

### 30 · Acceso y cuenta (5)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1:569](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-569) | Login/LEGACY | 30 · Login/LEGACY | 6 stickies, 27 figuras | -12, -3 | Media | Captura del login actual en producción («legacy»). |
| [1:567](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-567) | Registro | 30 · Registro | 1 figura | -6, -3 | Baja | Casi vacía: una sola figura. Revisar si sobra. |
| [1:449](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-449) | login/registro_Cliente nuevo / no Totalplay | 30 · login/registro_Cliente nuevo / no Totalplay | 1 sticky, 58 figuras | -12, 1 | Media |  |
| [1:313](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-313) | diagrama "deseado" WEB | 30 · diagrama "deseado" WEB | 36 stickies, 42 figuras | -13, 5 | Media | Diagrama del equipo de Marketplace sobre login y compra web. |
| [962:14898](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=962-14898) | Auditoria DIC 2026 | 30 · Auditoria DIC 2026 | 8 figuras | 77, 105 | Baja | Sin texto legible (solo tablas y figuras). Si es la auditoría del login de diciembre va aquí; si es otra, moverla. |

### 40 · Checkout y pago (4)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [318:8795](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=318-8795) | prueba de compra TPGO san jeronimo. nuevo cliente | 40 · prueba de compra TPGO San Jerónimo · nuevo cliente | 27 stickies, 57 figuras | 96, 21 | Alta | No es copia de la otra prueba: es otro perfil (nuevo cliente). |
| [418:12467](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=418-12467) | prueba de compra TPGO san jeronimo. cliente telco | 40 · prueba de compra TPGO San Jerónimo · cliente Telco | 20 stickies, 76 figuras, 1 anidada | 96, 24 | Alta | No es copia de la otra prueba: es otro perfil (cliente Telco). |
| [397:11633](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=397-11633) | Check out | 40 · Check out | 418 tablas, 10 anidadas | 96, 33 | Alta | Plan de checkout (418 tablas). |
| [1012:15035](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1012-15035) | prestamo totalplay | 40 · prestamo totalplay | 15 stickies | 90, 105 | Media | Decidir: el discovery de crédito vive en 30 en el repo y plazos fijos en 40. Aquí se propone 40 porque habla de pagos y financiamiento. |

### 60 · Sellers (5)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [439:11113](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=439-11113) | Onboarding Sellers | 60 · Onboarding Sellers | 20 stickies, 7 figuras | 115, 37 | Alta |  |
| [524:20843](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=524-20843) | project sellers | 60 · project sellers | 149 stickies, 354 figuras, 14 anidadas | 77, 46 | Alta | La más grande del tablero: contiene 14 secciones anidadas. |
| [564:21755](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=564-21755) | Inventario de información a solicitar | 60 · Inventario de información a solicitar | 71 figuras | 77, 81 | Media |  |
| [676:13929](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=676-13929) | v5 | 60 · v5 · diagrama de sellers | 198 figuras, 6 anidadas | 77, 90 | Alta | Versión vigente del diagrama de sellers (5 nov). |
| [706:15316](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=706-15316) | sesión dev 6/11/26 | 60 · sesión dev 6/11/26 | 16 stickies, 17 figuras | 77, 95 | Alta |  |

### 70 · Experiencias y salud (1)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [972:14826](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=972-14826) | Mapa de actores · Salud | 70 · Mapa de actores · Salud | 38 stickies, 1 figura | 77, 107 | Alta |  |

### 80 · Histórico del portal (15)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [246:10244](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=246-10244) | login/registro | 80 · login/registro | 8 stickies, 13 figuras | 95, 4 | Baja | Grupo del login de octubre (login, registro, selección, naming, rendimiento). Confirmar si es histórico o sigue vigente. |
| [232:10072](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=232-10072) | registro | 80 · registro | 8 stickies, 21 figuras | 95, 8 | Baja | Mismo grupo. |
| [228:9108](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9108) | naming | 80 · naming | 1 sticky, 20 figuras | 86, 11 | Baja | Mismo grupo. Habla de inconsistencias de conceptos. |
| [228:9111](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9111) | selección | 80 · selección | 1 sticky, 3 figuras | 93, 11 | Baja | Mismo grupo. |
| [228:9110](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9110) | login | 80 · login | 9 stickies, 24 figuras | 95, 11 | Baja | Mismo grupo. |
| [228:9109](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9109) | rendimiento | 80 · rendimiento | 6 figuras | 101, 11 | Baja | Mismo grupo. Sin texto legible. |
| [356:10330](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=356-10330) | mi totalplay | 80 · mi totalplay | 3 stickies, 49 figuras, 11 anidadas | 96, 38 | Media | Ídem. |
| [369:10976](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=369-10976) | totalplay shop | 80 · totalplay shop | 7 figuras | 104, 38 | Media | Ídem. |
| [368:10693](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10693) | Totalplay Shop hoy | 80 · Totalplay Shop hoy | 5 figuras | 88, 38 | Media | Ídem. |
| [368:10733](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10733) | Mi Totalplay · tu espacio de cuenta | 80 · Mi Totalplay · tu espacio de cuenta | 13 figuras, 3 anidadas | 93, 39 | Media | Ídem. |
| [368:10703](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10703) | Mi Totalplay hoy (mitotalplay.com.mx) | 80 · Mi Totalplay hoy (mitotalplay.com.mx) | 3 figuras | 89, 39 | Media | Ídem. |
| [368:10727](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10727) | Totalplay Shop · comprar | 80 · Totalplay Shop · comprar | 3 figuras | 91, 39 | Media | Ídem. |
| [368:10709](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10709) | App Totalplay rediseñada | 80 · App Totalplay rediseñada | 3 figuras | 88, 39 | Media | Ídem. |
| [370:11339](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=370-11339) | Totalplay app | 80 · Totalplay app | 3 stickies, 17 figuras | 104, 39 | Media | Parte del análisis del ecosistema que dirección estacionó el 22 oct. |
| [368:10721](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10721) | totalplay.com.mx · conocer y contratar | 80 · totalplay.com.mx · conocer y contratar | 3 figuras | 90, 40 | Media | Ídem. |

### 90 · En pausa (23)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1:733](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-733) | Perifiles | 90 · Perfiles | 12 figuras | -19, -11 | Alta | Nombre con errata. |
| [1:669](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-669) | Sesión Christian | 90 · Sesión Christian | 17 stickies, 45 figuras | -12, -11 | Media | Preguntas para Christian sobre perfiles del rediseño. |
| [1:446](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-446) | F3 de Web Commerce | 90 · F3 de Web Commerce | 2 figuras | -18, 2 | Alta |  |
| [1:401](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-401) | IA flow | 90 · IA flow | 21 figuras | -18, 5 | Alta | Flujo del carrito universal multi-seller del PRD de Web Commerce. |
| [1:175](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-175) | NOTION backlog | 90 · NOTION backlog | 53 stickies, 47 figuras, 3 anidadas | -4, 6 | Media | Backlog de 135 items de los workshops. Se propone conservar esta copia. |
| [1:110](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-110) | plan estrategico | 90 · plan estrategico | 2 stickies, 5 figuras, 12 anidadas | 5, 6 | Media | Plan del design system: auditoría, refinamiento, componentes y capa para IA. |
| [2:1714](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=2-1714) | Flujo base: perfiles y experiencia | 90 · Flujo base: perfiles y experiencia | 90 figuras | 18, 8 | Alta |  |
| [2:3138](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=2-3138) | Prototipo | 90 · Prototipo | 4 stickies, 120 figuras, 4 anidadas | 27, 8 | Media |  |
| [1:78](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-78) | Perfiles/usuarios | 90 · Perfiles/usuarios | 1 sticky, 33 tablas, 6 figuras | 14, 8 | Alta |  |
| [1:88](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-88) | questions_weekly_planning | 90 · questions_weekly_planning | 14 stickies, 6 figuras | 5, 8 | Media | Preguntas del plan semanal del rediseño (octubre). |
| [131:9658](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=131-9658) | diagramas | 90 · diagramas | 1 sticky, 338 figuras, 4 anidadas | 63, 9 | Baja | 338 figuras y 4 secciones anidadas, junto a las matrices de perfiles. Confirmar de qué es. |
| [1:52](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-52) | REPOSITORIO GITHUB | 90 · REPOSITORIO GITHUB | 5 stickies, 11 tablas, 12 figuras | 5, 10 | Media | Explica el repositorio maestro del design system; ligado a archivo/repositorio-maestro-borrador. |
| [81:7200](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=81-7200) | Matriz perfiles × momentos V2 | 90 · Matriz perfiles × momentos V2 | 1 sticky, 347 tablas, 23 figuras | 48, 10 | Alta | Versión vigente de la matriz. |
| [6:2119](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=6-2119) | Mapa de perfiles × etapas | 90 · Mapa de perfiles × etapas | 63 figuras | 18, 12 | Alta |  |
| [9:2362](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=9-2362) | Diagrama web del equipo de producto: perfiles y entrada al flujo | 90 · Diagrama web del equipo de producto: perfiles y entrada al flujo | 98 figuras | 18, 15 | Media |  |
| [10:2831](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=10-2831) | Cruce: diagrama de la app frente a diagrama web | 90 · Cruce: diagrama de la app frente a diagrama web | 124 tablas, 4 figuras | 18, 21 | Alta |  |
| [12:3082](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=12-3082) | Propuesta de flujo progresivo (borrador para discutir) | 90 · Propuesta de flujo progresivo (borrador para discutir) | 91 tablas, 6 figuras | 18, 23 | Alta |  |
| [13:3302](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=13-3302) | Flujo web ajustado: resumen de cambios y job to be done por perfil | 90 · Flujo web ajustado: resumen de cambios y job to be done por perfil | 76 tablas, 4 figuras | 18, 26 | Alta |  |
| [14:3460](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=14-3460) | Flujo ajustado · Explorador | 90 · Flujo ajustado · Explorador | 20 figuras | 18, 29 | Alta |  |
| [15:3557](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=15-3557) | Flujo ajustado · Registrado sin contrato | 90 · Flujo ajustado · Registrado sin contrato | 25 figuras | 18, 31 | Alta |  |
| [15:3739](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=15-3739) | Flujo ajustado · Registrado con contrato | 90 · Flujo ajustado · Registrado con contrato | 25 figuras | 18, 33 | Alta |  |
| [15:3941](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=15-3941) | Flujo ajustado · Préstamo Totalplay | 90 · Flujo ajustado · Préstamo Totalplay | 26 figuras | 18, 35 | Alta |  |
| [173:12383](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=173-12383) | Explorador registrado · qué le falta y dónde se le pide | 90 · Explorador registrado · qué le falta y dónde se le pide | 74 figuras | 64, 67 | Media |  |

### RF · Referencia (4)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1:631](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-631) | MCP FIGMA/DS | RF · MCP FIGMA/DS | 9 stickies, 2 figuras | 17, -10 | Baja | Mezcla notas de MCP de Figma con otros temas. Confirmar. |
| [246:10243](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=246-10243) | moodboard | RF · moodboard | 5 figuras | 108, 11 | Media |  |
| [1:27](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-27) | plataforma de genstióm centralizada | RF · plataforma de gestión centralizada | 2 stickies, 43 tablas, 17 figuras | 5, 12 | Media | Comparativo de herramientas de gestión (Trello, Leantime, Plane). |
| [255:10469](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=255-10469) | referecnia img banner totalplay | RF · referencia de imágenes de banner | 7 figuras | 107, 14 | Media | Nombre con errata. |

### DU · Duplicados y versiones anteriores (4)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [77:4761](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=77-4761) | Matriz perfiles × momentos | DU · Matriz perfiles × momentos V1 | 484 tablas | 49, -4 | Media | Versión anterior; la vigente es la V2. |
| [122:8878](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=122-8878) | NOTION backlog | DU · NOTION backlog (copia) | 53 stickies, 47 figuras, 3 anidadas | 48, 13 | Baja | Mismos conteos que la otra copia (53 stickies, 47 figuras, 3 anidadas). Confirmar cuál se conserva. |
| [542:20932](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=542-20932) | v3 | DU · v3 · diagrama de sellers | 5 stickies, 159 figuras, 9 anidadas | 77, 76 | Media | Versión anterior del diagrama de sellers; la vigente es v5. |
| [564:21979](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=564-21979) | v4 | DU · v4 · diagrama de sellers | 146 figuras, 6 anidadas | 77, 86 | Media | Versión anterior del diagrama de sellers; la vigente es v5. |

### PC · Por clasificar (1)

| ID | Nombre hoy | Nombre propuesto | Qué contiene | Posición | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1:170](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-170) | (sin nombre) | PC · (vacía) | vacía | 6, 5 | Alta | Sin nombre y sin contenido (600 × 242 px). Candidata a borrar, con confirmación. |

## Por confirmar con Alan

Las secciones de confianza **Baja** y las decisiones que cambian la zona:

1. **Préstamo Totalplay (40 o 30).** El discovery de crédito vive en `30-acceso-y-cuenta` y plazos fijos en `40-checkout-y-pago`. Se propone 40.
2. **Login de octubre (6 secciones, zona 80).** ¿Son históricas o siguen vigentes para la auditoría de login?
3. **Auditoria DIC 2026 (zona 30).** Sin texto legible; ¿es la auditoría del login?
4. **NOTION backlog.** ¿Cuál de las dos copias se conserva? Se propone la de la izquierda.
5. **diagramas** y **MCP FIGMA/DS.** No se pudo saber de qué son por su contenido.
6. **Sección sin nombre** y **«Registro»** casi vacía: ¿se borran?
7. **Versiones anteriores** (v3, v4, Matriz V1): ¿se quedan en DU o se archivan fuera del tablero?

## Elementos sueltos

Fuera de toda sección hay **156 stickies**, 90 conectores, unas 90 figuras y algunos textos, tablas y marcos. Los stickies se concentran junto al login de octubre (unos 34) y junto al trabajo de diciembre (unos 27). Propuesta: moverlos a **PC · Por clasificar**, y que cada quien los pase a su zona o los descarte. Los conectores sueltos conviene revisarlos primero: pueden unir secciones y romper flechas al moverlas.

## Cómo se aplicaría

1. Alan revisa este mapa y corrige las zonas y los nombres.
2. Se **guarda una versión** del archivo con el nombre «antes de ordenar» (el historial de versiones permite volver).
3. Se avisa a Jess, que también escribe en el tablero.
4. Se crean los títulos de zona y se **mueven** las secciones (sin copiar ni borrar). Los conectores sueltos se revisan antes.
5. Se renombran las secciones con el nombre propuesto.
6. Se arma el índice 00 con enlaces a cada zona.
7. Lo que quede en DU y PC se confirma con Alan antes de borrar nada.
8. Este documento pasa a **aplicado** y se anota en `changelog/`.

> Quien lo aplique, ya sea Alan a mano o Claude con acceso a Figma, no debe mover nada antes del paso 2.
