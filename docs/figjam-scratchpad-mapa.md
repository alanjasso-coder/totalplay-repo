# Mapa del FigJam «Scratchpad del sprint»

**Estado:** **aplicado** el 2026-12-16 y **ajustado por Alan** ese mismo día (analizado a las 18:40) · **Tablero:** [Scratchpad del sprint](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint) · **Respaldo del orden original:** [`figjam-scratchpad-layout-original.json`](./figjam-scratchpad-layout-original.json)

**Para qué sirve:** el tablero juntaba el trabajo de tres épocas en un solo lienzo y era difícil de recorrer. Este documento dice a qué zona quedó cada sección, con qué nombre, qué cambió después y cómo se deshace. Sigue la misma lógica que el repo ([`estructura-del-repo.md`](./estructura-del-repo.md)): primero qué es cada cosa (vigente, histórico, en pausa, referencia) y, dentro de lo vigente, la etapa del recorrido de compra, con los mismos números que `portal-web/`.

## Qué se hizo primero (Claude)

- Se movieron las **65 secciones de primer nivel** a **11 contenedores de zona** (secciones grandes, de color, con título y estado) y se renombraron con el prefijo de su zona (`NN · nombre`), corrigiendo erratas.
- Los **351 elementos sueltos** (fuera de toda sección) se movieron **con la sección a la que pertenecen** (la que los conecta o la más cercana), en 51 cúmulos, para no dejarlos huérfanos.
- El contenedor **00 · ÍNDICE** lleva la lista de zonas con enlace a cada una y las reglas de nombres.
- Tras leer el texto de las secciones dudosas se corrigieron tres asignaciones: las 6 secciones del login de octubre son **hallazgos** del portal (30, no 80), «diagramas» es el **perfilamiento progresivo** de la app (90) y la «sección sin nombre y vacía» era una **tarjeta de un plan**, «1. Decisiones y acceso» (90). La columna «Qué contiene» no cuenta los nodos de texto, por eso una sección puede decir «vacía» y tener texto.
- Confianza de la asignación de zona (hoy, 67 secciones): **24 Alta, 38 Media, 5 Baja**. Sale del nombre, de la posición y de los textos que se leyeron; no se revisó el contenido completo de cada sección.

## Qué cambió Alan después

Se leyó el tablero otra vez el 2026-12-16 a las 18:40 y se comparó con lo que había dejado Claude:

- **Todo quedó dentro de los contenedores.** De 427 elementos de primer nivel pasaron a **17**: los 11 contenedores y 6 elementos sueltos (ver «Por arreglar»). Las secciones, los stickies y los conectores ya cuelgan de su zona.
- **Todo el conjunto se corrió 55,744 px a la izquierda** (el índice ya no empieza en x = 0), sin cambiar la disposición, salvo **70 · Experiencias y salud, que pasó de la derecha de la fila superior a debajo de 10**.
- **Re-creó cinco secciones y el contenedor 70** (copiar y pegar da ID nuevo; los IDs viejos ya no existen):

| Antes | Ahora | Sección |
|---|---|---|
| `1:449` | `1019:16855` | 90 · login/registro_Cliente nuevo / no Totalplay |
| `1:569` | `1019:16973` | 90 · Login/LEGACY |
| `77:4761` | `1019:15227` | DU · Matriz perfiles × momentos V1 |
| `122:8878` | `1019:15243` | DU · NOTION backlog (copia) |
| `972:14826` | `1019:18509` | 70 · Mapa de actores · Salud |
| `1024:15093` | `1019:18506` | 70 · EXPERIENCIAS Y SALUD (contenedor) |

- **Pasó a 90 · En pausa el login de octubre:** «login/registro_Cliente nuevo / no Totalplay» y «Login/LEGACY». Era la duda «¿histórico o vigente?» del mapa anterior: la respuesta fue **en pausa**.
- **«Registro»** (la sección casi vacía que se marcó para revisar) **ya no aparece** en ninguna zona; lo más probable es que se borrara.
- **Los 36 conectores estirados ya no existen con esos IDs** y no queda ningún conector largo (salvo los 2 de 7.4 mil px de DU v3, que son normales). El problema visual quedó resuelto, pero **desaparecieron también los dos conectores que unían «NOTION backlog» con el diagrama «deseado» WEB** entre zonas.
- **Ninguna de las 59 secciones que conservan su ID cambió de nombre.**

## Por arreglar

1. **Dos secciones de 60 quedaron fuera del contenedor.** «Onboarding Sellers» (`439:11113`) y «Inventario de información a solicitar» (`564:21755`), con 2 stickies y 2 conectores, siguen sueltas en x ≈ 151 mil, a 95 mil px de su zona. Se ven como un racimo aparte en el borde derecho del lienzo. Hay que arrastrarlas a 60.
2. **Copias duplicadas** (cada una pudo ser un accidente al pegar; confirmar cuál queda):
   - `1019:17438` · 90 · Login/LEGACY: Copia de «Login/LEGACY» DENTRO del contenedor 30, pero con nombre «90 ·». Hay otra en 90 (1019:16973): decidir cuál queda.
   - `1019:17615` · 80 · hallazgos · rendimiento: Copia de «hallazgos · rendimiento» en 80; el original sigue en 30 (228:9109).
   - `1019:17623` · 90 · Check out: Copia de «Check out» en 90; el original sigue en 40 (397:11633).
3. **Jerarquía enredada en 60.** La sección «Lo que recordamos» (`676:13954`), una tira de 36,100 × 280 px dentro de «v5 · diagrama de sellers», tiene ahora **121 hijos directos (en el original, 22)**. 34 vienen de «sesión dev 6/11/26», que se quedó con 2 de sus 36, y 47 de «v5», que pasó de 93 a 46. Los IDs se conservan y a la vista la zona se ve bien, pero si alguien mueve o borra esa tira se lleva el contenido de otras secciones. Conviene devolver cada elemento a su sección.
4. **Enlaces con ID viejo.** Dentro del repo ya se corrigieron dos (`docs/perfilamiento-progresivo.md` y `docs/roadmap.md`). **Los enlaces que estén en Jira, Notion o Figma a `1:449`, `1:569`, `77:4761`, `122:8878` o `972:14826` ya no abren**; hay que reemplazarlos por el ID nuevo de la tabla de arriba.

## Cómo quedó

Tres filas, de izquierda a derecha y de arriba abajo:

1. **Fila superior, lo vigente:** 00 Índice, 01, 10 (con 70 debajo), 30, 40 y 60.
2. **Fila del medio, lo que ya pasó o está por decidir:** 80 Histórico, RF Referencia y DU Duplicados.
3. **Fila de abajo:** 90 En pausa, que es lo más grande (27 secciones) y no es lo que se está trabajando.

| Zona | Qué va | Estado | Secciones |
|---|---|---|---:|
| **00 · Índice** | Mapa del tablero con la lista de zonas enlazada y las reglas de nombres. Es el contenedor de arriba a la izquierda. | nueva | 0 |
| **01 · Planeación semanal** | Una sección por semana: accionables, preguntas y preparación de sesiones. | vigente | 1 |
| **10 · Catálogo y categorías** | CLP, PLP, Page Designer y correcciones de categorías. | vigente | 2 |
| **30 · Acceso y cuenta** | Login, registro, Mi cuenta, auditoría de acceso y hallazgos del login. | vigente | 9 |
| **40 · Checkout y pago** | Checkout, pruebas de compra, Préstamo Totalplay y plazos fijos. | vigente | 4 |
| **60 · Sellers** | Registro y onboarding de sellers: flujo vigente (v5), inventario y sesiones con TI. | vigente | 5 |
| **70 · Experiencias y salud** | Experiencias (antes Servicios) y taller de salud. | vigente | 1 |
| **80 · Histórico del portal** | Trabajo del portal que ya pasó o se estacionó: análisis del ecosistema. | histórico | 10 |
| **RF · Referencia** | Material de apoyo que no es un entregable: moodboard, banners, herramientas. | referencia | 4 |
| **DU · Duplicados y versiones anteriores** | Copias y versiones viejas. Nada se borra hasta confirmarlo. | pendiente de decidir | 4 |
| **90 · En pausa** | Rediseño de la app y Web Commerce: perfiles, flujos progresivos, backlog de workshops. | en pausa | 27 |

Total: **67 secciones** (59 con su ID de origen, 5 re-creadas y 3 nuevas). Color de cada contenedor: amarillo (01), azul (10), violeta (30), naranja (40), verde (60), turquesa (70), gris (80 y RF), rojo claro (DU) y rosa (90).

## Mapa sección por sección

Columnas: **ID** (enlaza a la sección) · **Nombre antes** · **Nombre ahora** · **Qué contiene** · **Antes**: posición en el lienzo original, en miles de px (x, y) · **Confianza** · **Nota**.

### 01 · Planeación semanal (1)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [936:14775](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=936-14775) | week 7 a 11 | 01 · week 7 a 11 | 11 stickies, 6 figuras | 84, 103 | Alta | Plan de la semana del 7 al 11 dic (ya pasó). Falta la sección de la semana del 14 al 18. |

### 10 · Catálogo y categorías (2)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [926:14763](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=926-14763) | page designer/sesion Nalle | 10 · page designer/sesion Nalle | 2 stickies, 1 figura, 9 anidadas | 72, 102 | Alta | Sesión sobre Page Designer y el front de TI. |
| [1004:15030](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1004-15030) | correcciones CLP | 10 · correcciones CLP | 1 sticky | 86, 108 | Alta |  |

### 30 · Acceso y cuenta (9)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [246:10244](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=246-10244) | login/registro | 30 · hallazgos · login/registro | 8 stickies, 13 figuras | 95, 4 | Media | Hallazgos de la auditoría del login y registro del portal (stickies sobre contraseña, OTP, avatar, geolocalización). Es la evidencia de la que parte el rediseño del acceso. |
| [1:313](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-313) | diagrama "deseado" WEB | 30 · diagrama "deseado" WEB | 36 stickies, 42 figuras | -13, 5 | Media | Diagrama del equipo de Marketplace sobre login y compra web. |
| [232:10072](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=232-10072) | registro | 30 · hallazgos · registro | 8 stickies, 21 figuras | 95, 8 | Media | Hallazgos del paso de registro (teléfono, contraseña, breadcrumbs, responsive). |
| [228:9108](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9108) | naming | 30 · hallazgos · naming | 1 sticky, 20 figuras | 86, 11 | Media | Un solo sticky: «inconsistencias de conceptos». |
| [228:9111](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9111) | selección | 30 · hallazgos · selección | 1 sticky, 3 figuras | 93, 11 | Media | Casi sin contenido: un sticky sobre el botón CTA. |
| [228:9110](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9110) | login | 30 · hallazgos · login | 9 stickies, 24 figuras | 95, 11 | Media | Hallazgos del login (captura automática del código, contraseña, copys de identificación). |
| [228:9109](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=228-9109) | rendimiento | 30 · hallazgos · rendimiento | 6 figuras | 101, 11 | Baja | Sin texto: no se sabe qué hay en ella. El nombre dice «rendimiento». |
| [962:14898](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=962-14898) | Auditoria DIC 2026 | 30 · Auditoria DIC 2026 | 8 figuras | 77, 105 | Baja | Sin texto: solo 8 figuras vacías. Por el nombre y la posición (junto a «prestamo totalplay» y «week 7 a 11») es la auditoría de diciembre; se asume que es la del login. |
| [1019:17438](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-17438) | (copia nueva) | 90 · Login/LEGACY | 6 stickies, 27 figuras | — | Baja | Copia de «Login/LEGACY» DENTRO del contenedor 30, pero con nombre «90 ·». Hay otra en 90 (1019:16973): decidir cuál queda. |

### 40 · Checkout y pago (4)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [318:8795](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=318-8795) | prueba de compra TPGO san jeronimo. nuevo cliente | 40 · prueba de compra TPGO San Jerónimo · nuevo cliente | 27 stickies, 57 figuras | 96, 21 | Alta | No es copia de la otra prueba: es otro perfil (nuevo cliente). |
| [418:12467](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=418-12467) | prueba de compra TPGO san jeronimo. cliente telco | 40 · prueba de compra TPGO San Jerónimo · cliente Telco | 20 stickies, 76 figuras, 1 anidada | 96, 24 | Alta | No es copia de la otra prueba: es otro perfil (cliente Telco). |
| [397:11633](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=397-11633) | Check out | 40 · Check out | 418 tablas, 10 anidadas | 96, 33 | Alta | Plan de checkout (418 tablas). |
| [1012:15035](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1012-15035) | prestamo totalplay | 40 · prestamo totalplay | 15 stickies | 90, 105 | Media | Decidir: el discovery de crédito vive en 30 en el repo y plazos fijos en 40. Aquí se propone 40 porque habla de pagos y financiamiento. |

### 60 · Sellers (5)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [439:11113](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=439-11113) | Onboarding Sellers | 60 · Onboarding Sellers | 20 stickies, 7 figuras | 115, 37 | Alta | **Quedó FUERA del contenedor 60**, suelta en x≈151 mil: se quedó atrás al mover la zona. |
| [524:20843](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=524-20843) | project sellers | 60 · project sellers | 149 stickies, 354 figuras, 14 anidadas | 77, 46 | Alta | La más grande del tablero: contiene 14 secciones anidadas. |
| [564:21755](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=564-21755) | Inventario de información a solicitar | 60 · Inventario de información a solicitar | 71 figuras | 77, 81 | Media | **Quedó FUERA del contenedor 60**, suelta en x≈151 mil: se quedó atrás al mover la zona. |
| [676:13929](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=676-13929) | v5 | 60 · v5 · diagrama de sellers | 198 figuras, 6 anidadas | 77, 90 | Alta | Versión vigente del diagrama de sellers (5 nov). |
| [706:15316](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=706-15316) | sesión dev 6/11/26 | 60 · sesión dev 6/11/26 | 16 stickies, 17 figuras | 77, 95 | Alta |  |

### 70 · Experiencias y salud (1)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1019:18509](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-18509) | Mapa de actores · Salud | 70 · Mapa de actores · Salud | 38 stickies, 1 figura | 77, 107 | Media | Re-creada junto con su contenedor 70: ID nuevo, antes 972:14826. |

### 80 · Histórico del portal (10)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [356:10330](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=356-10330) | mi totalplay | 80 · mi totalplay | 3 stickies, 49 figuras, 11 anidadas | 96, 38 | Media | Ídem. |
| [369:10976](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=369-10976) | totalplay shop | 80 · totalplay shop | 7 figuras | 104, 38 | Media | Ídem. |
| [368:10693](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10693) | Totalplay Shop hoy | 80 · Totalplay Shop hoy | 5 figuras | 88, 38 | Media | Ídem. |
| [368:10733](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10733) | Mi Totalplay · tu espacio de cuenta | 80 · Mi Totalplay · tu espacio de cuenta | 13 figuras, 3 anidadas | 93, 39 | Media | Ídem. |
| [368:10703](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10703) | Mi Totalplay hoy (mitotalplay.com.mx) | 80 · Mi Totalplay hoy (mitotalplay.com.mx) | 3 figuras | 89, 39 | Media | Ídem. |
| [368:10727](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10727) | Totalplay Shop · comprar | 80 · Totalplay Shop · comprar | 3 figuras | 91, 39 | Media | Ídem. |
| [368:10709](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10709) | App Totalplay rediseñada | 80 · App Totalplay rediseñada | 3 figuras | 88, 39 | Media | Ídem. |
| [370:11339](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=370-11339) | Totalplay app | 80 · Totalplay app | 3 stickies, 17 figuras | 104, 39 | Media | Parte del análisis del ecosistema que dirección estacionó el 22 oct. |
| [368:10721](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=368-10721) | totalplay.com.mx · conocer y contratar | 80 · totalplay.com.mx · conocer y contratar | 3 figuras | 90, 40 | Media | Ídem. |
| [1019:17615](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-17615) | (copia nueva) | 80 · hallazgos · rendimiento | 6 figuras | — | Baja | Copia de «hallazgos · rendimiento» en 80; el original sigue en 30 (228:9109). |

### RF · Referencia (4)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1:631](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-631) | MCP FIGMA/DS | RF · MCP FIGMA/DS | 9 stickies, 2 figuras | 17, -10 | Media | Notas de una sesión sobre Claude Code, el MCP de Figma y el design system (lo logrado, horarios, Supabase, chatbot). |
| [246:10243](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=246-10243) | moodboard | RF · moodboard | 5 figuras | 108, 11 | Media |  |
| [1:27](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-27) | plataforma de genstióm centralizada | RF · plataforma de gestión centralizada | 2 stickies, 43 tablas, 17 figuras | 5, 12 | Media | Comparativo de herramientas de gestión (Trello, Leantime, Plane). |
| [255:10469](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=255-10469) | referecnia img banner totalplay | RF · referencia de imágenes de banner | 7 figuras | 107, 14 | Media | Nombre con errata. |

### DU · Duplicados y versiones anteriores (4)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1019:15227](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-15227) | Matriz perfiles × momentos | DU · Matriz perfiles × momentos V1 | 484 tablas | 49, -4 | Media | Versión anterior; la vigente es la V2. Re-creada: ID nuevo, antes 77:4761. |
| [1019:15243](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-15243) | NOTION backlog | DU · NOTION backlog (copia) | 53 stickies, 47 figuras, 3 anidadas | 48, 13 | Media | Confirmar cuál de las dos copias se conserva. Re-creada: ID nuevo, antes 122:8878. |
| [542:20932](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=542-20932) | v3 | DU · v3 · diagrama de sellers | 5 stickies, 159 figuras, 9 anidadas | 77, 76 | Media | Versión anterior del diagrama de sellers; la vigente es v5. |
| [564:21979](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=564-21979) | v4 | DU · v4 · diagrama de sellers | 146 figuras, 6 anidadas | 77, 86 | Media | Versión anterior del diagrama de sellers; la vigente es v5. |

### 90 · En pausa (27)

| ID | Nombre antes | Nombre ahora | Qué contiene | Antes | Conf. | Nota |
|---|---|---|---|---|---|---|
| [1:733](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-733) | Perifiles | 90 · Perfiles | 12 figuras | -19, -11 | Alta | Nombre con errata. |
| [1:669](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-669) | Sesión Christian | 90 · Sesión Christian | 17 stickies, 45 figuras | -12, -11 | Media | Preguntas para Christian sobre perfiles del rediseño. |
| [1019:16973](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-16973) | Login/LEGACY | 90 · Login/LEGACY | 6 stickies, 27 figuras | -12, -3 | Media | Alan la pasó a 90. Re-creada: ID nuevo, antes 1:569. Hay otra copia dentro de 30 (1019:17438). |
| [1019:16855](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-16855) | login/registro_Cliente nuevo / no Totalplay | 90 · login/registro_Cliente nuevo / no Totalplay | 1 sticky, 58 figuras | -12, 1 | Media | Alan la pasó a 90 (login de octubre en pausa). Re-creada: ID nuevo, antes 1:449. |
| [1:446](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-446) | F3 de Web Commerce | 90 · F3 de Web Commerce | 2 figuras | -18, 2 | Alta |  |
| [1:401](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-401) | IA flow | 90 · IA flow | 21 figuras | -18, 5 | Alta | Flujo del carrito universal multi-seller del PRD de Web Commerce. |
| [1:170](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-170) | (sin nombre) | 90 · 1. Decisiones y acceso | vacía | 6, 5 | Media | Tarjeta «1. Decisiones y acceso» de un plan (Qué se hace / Termina cuando), junto a «plan estrategico». Está sin nombre en el tablero, pero no está vacía. |
| [1:175](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-175) | NOTION backlog | 90 · NOTION backlog | 53 stickies, 47 figuras, 3 anidadas | -4, 6 | Media | Backlog de 135 items de los workshops. Se propone conservar esta copia. |
| [1:110](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-110) | plan estrategico | 90 · plan estrategico | 2 stickies, 5 figuras, 12 anidadas | 5, 6 | Media | Plan del design system: auditoría, refinamiento, componentes y capa para IA. |
| [2:1714](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=2-1714) | Flujo base: perfiles y experiencia | 90 · Flujo base: perfiles y experiencia | 90 figuras | 18, 8 | Alta |  |
| [2:3138](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=2-3138) | Prototipo | 90 · Prototipo | 4 stickies, 120 figuras, 4 anidadas | 27, 8 | Media |  |
| [1:78](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-78) | Perfiles/usuarios | 90 · Perfiles/usuarios | 1 sticky, 33 tablas, 6 figuras | 14, 8 | Alta |  |
| [1:88](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1-88) | questions_weekly_planning | 90 · questions_weekly_planning | 14 stickies, 6 figuras | 5, 8 | Media | Preguntas del plan semanal del rediseño (octubre). |
| [131:9658](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=131-9658) | diagramas | 90 · diagramas (perfilamiento progresivo) | 1 sticky, 338 figuras, 4 anidadas | 63, 9 | Media | Diagrama del perfilamiento progresivo de la app (etapas de 0 «Explora libre» a 5 «Queda como…»). 338 figuras y 4 secciones anidadas. |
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
| [1019:17623](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1019-17623) | (copia nueva) | 90 · Check out | 418 tablas, 10 anidadas | — | Baja | Copia de «Check out» en 90; el original sigue en 40 (397:11633). |

## Límites conocidos

- **No se guardó una versión con nombre** del archivo antes de ordenar: `save_file_version` no funciona con FigJam. Quedan el historial automático de versiones y el respaldo del repo.
- **No se avisó a Jess**, que también escribe en el tablero. Avísale que las secciones cambiaron de lugar y que cinco tienen ID nuevo.
- La sección **356:10330** («80 · mi totalplay») tenía 2 hijos más que en el primer volcado. El total de primer nivel no cambió, así que no fue el movimiento: alguien la editó mientras tanto.
- La asignación de zona de las secciones de confianza **Baja** sale del nombre y de la posición, sin leer su contenido.

## Por confirmar con Alan

1. **Préstamo Totalplay (40 o 30).** El discovery de crédito vive en `30-acceso-y-cuenta` y plazos fijos en `40-checkout-y-pago`. Quedó en 40.
2. **Auditoria DIC 2026 (30).** Son 8 figuras vacías, sin texto. Por el nombre y la posición se asumió que es la auditoría del login.
3. **NOTION backlog.** Hay dos copias: una en 90 y otra en DU con «(copia)». ¿Cuál se conserva?
4. **«hallazgos · rendimiento»** está sin texto y ahora duplicada (30 y 80). ¿Se borra?
5. **Versiones anteriores en DU** (v3 y v4 de sellers, Matriz V1): ¿se quedan o se archivan fuera del tablero?
6. **«RF · MCP FIGMA/DS»:** son notas de una sesión sobre Claude Code y el MCP de Figma. ¿Son referencia o van con otro tema?
7. **Planeación semanal (01):** solo existe la semana del 7 al 11 dic. Falta la del 14 al 18.

## Cómo se deshace

1. El respaldo `figjam-scratchpad-layout-original.json` guarda, de cada uno de los 416 elementos de primer nivel originales, su posición y nombre, más las unidades que se movieron. Esas posiciones son **absolutas del lienzo original**: hoy el lienzo está corrido 55,744 px a la izquierda y los elementos cuelgan de los contenedores.
2. Por script solo sirve para las secciones que conservan su ID. Las cinco re-creadas y los elementos que cuelgan de ellas tienen ID nuevo; el JSON lleva la tabla de equivalencias.
3. La alternativa más simple es el **historial de versiones de FigJam**, que permite volver a un punto anterior al 2026-12-16 (se pierde lo que se haya editado después).

## Cómo mantenerlo

- Sección nueva: se llama `NN · nombre` y se coloca dentro del contenedor de su zona.
- Para cambiar una sección de zona, se **arrastra** (no se copia y pega), para conservar su ID y que los enlaces sigan abriendo.
- Lo que no tenga zona clara se deja en DU hasta decidirlo, no se borra.
- Si cambia la lógica de las zonas, se actualiza el contenedor **00 · ÍNDICE** y este documento.
