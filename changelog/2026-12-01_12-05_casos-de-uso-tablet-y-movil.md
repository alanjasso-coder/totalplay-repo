# Casos de uso de componentes en tablet y móvil

**Fecha:** 2026-12-01 12:05
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

En el daily del 1 de diciembre a Alan le tocó llevar a tablet y móvil los casos de uso de los componentes del CLP,
que en el board «Navegabilidad» (página «UI caos de uso») solo existen para escritorio. Alan pidió agregarlos y,
al ver que el board de Navegabilidad está en el plan TP Go (asiento View, con el límite de llamadas de Figma ya
agotado), se armaron en su archivo `WyaiH0YVrlOXPQfnQgemSO`, en la página nueva «casos de uso» (`227:53802`), para
que los pegue en el board.

**Criterio:** seguir las reglas anotadas en el board (mínimos, máximos, centrado y swipe), no las medidas del manual
de Page Designer. Los componentes salen de las pantallas de tablet y móvil de Moda de Jess.

Dos columnas de secciones, una por dispositivo (tablet de 744 px a la izquierda, móvil de 440 px a la derecha), cada
caso con su anotación en el mismo color lavanda del board:

| Sección | Casos | Tablet | Móvil |
|---|---|---|---|
| Facets | cerrado, abierto, mín. 2, máx. 8 con «Ver más», modal de más de 8 y CTAs | `236:40402` | `237:40406` |
| Hero banner | mín. 1 (sin indicadores), máx. 5 | `229:39654` | `229:39685` |
| Título y descripción | niveles 2 y 3 con y sin descripción; niveles 4 y 5 con resultados | `230:39654` | `230:39677` |
| Category discount card | mín. 2 centradas, máx. 5 con swipe | `232:39654` | `232:39728` |
| Mini card | mín. 4 centradas, máx. 12 con swipe | `232:39802` | `232:39893` |
| Category button | mín. 1, mín. recomendado 2, máx. 12 | `232:39984` | `232:40030` |
| Einstein bento (Imperdibles) | carrusel con controlador | `234:39798` | `234:39829` |
| Einstein grid (vertical) | máximo 24, menos de 24, número que no completa la fila | `234:39860` | `234:41672` |

Cada caso va dentro de un marco del ancho del dispositivo, con el componente en su posición real (columna de 506 px
en tablet con panel de 158 px; columna de 392 px en móvil). Cuando la fila excede la columna se ve cortada en el borde
de la pantalla: eso es el swipe. Encima de todo hay una nota de contexto (`238:40413`).

**Decisiones propias, por validar con Jess:**
- Tarjetas de descuento en móvil: pasan de 195 × 240 a 188 × 231 px, porque dos de 195 px (406 px) no caben en la
  columna de 392 px.
- Facets en móvil: no hay panel lateral; el estado cerrado es la barra de pastillas de Moda (Precio, Marca, Envío,
  Tallas) y la caja abierta ocupa los 392 px. El modal mide 392 px con dos columnas y mantiene Cancelar y Listo. Es una
  propuesta, el board solo define el modal de escritorio.
- Indicadores del hero: se pintaron en blanco, porque en la pantalla de Moda son grises y casi no se ven sobre la
  imagen.
- Einstein bento y grid: el board los dibuja sin regla escrita. Las anotaciones describen lo que muestra cada caso
  (por ejemplo, el grid máximo de 24 productos y el botón «Ver todos los resultados» que aparece solo con el máximo) y
  dejan el mínimo y el máximo del bento como pendiente.
- Título y descripción: se acortó el texto de ejemplo para respetar el máximo de dos líneas de la descripción.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`: página «casos de uso» nueva con 16 secciones y una nota de contexto. No se tocaron
  las páginas «Page 1» ni «page designer».
- El board de Navegabilidad (`MWkhxOKC4UyTPqy5XH61sA`) solo se leyó.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Cerrar la parte de casos de uso responsivos de la entrega del CLP (daily del 1 de diciembre: Alan lleva los casos de
uso a tablet y móvil, Jess documenta la lógica por nivel y Beto los componentes).

**Pendiente:**
- Pegar las secciones en el board de Navegabilidad (o conseguir asiento Full en TP Go).
- Revisión de Jess de las decisiones propias de arriba.
- Reglas de mínimo y máximo de los carruseles Einstein (bento y grid) con negocio.
