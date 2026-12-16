# Filtros del menú lateral acoplados al panel (Bebés y Belleza)

**Fecha:** 2026-11-26 18:57
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**El problema (lo señaló Alan con una captura):** en los filtros del menú lateral, el texto se salía del
panel y se cortaba en el borde. Por ejemplo, «Plástico libre de B…» y «Acero inoxidable» en Material.

**La causa:** la lista de opciones de cada filtro mide 276 px de ancho fijo. Ese ancho es el de escritorio
(292 px menos el relleno). El menú lateral de tablet mide 158 px, así que la lista quedaba más ancha que su
caja, con 134 px de sobra, y el panel recortaba lo que sobraba. Pasaba en las 6 páginas de tablet y en todos
los filtros. Solo se notaba en las etiquetas largas. El ancho fijo viene de las plantillas de Jess, que tienen
el mismo desfase en su tablet.

**Qué se cambió:**
- **Lista de opciones:** ahora ocupa el ancho del panel, en los 6 filtros de cada página.
- **Filas, etiquetas y botones «Ver más…»:** también ocupan el ancho disponible. Si no caben en una línea,
  pasan a la siguiente: «Plástico libre / de BPA», «Acero / inoxidable», «Ver más / materiales».
- **Escritorio:** se aplicó lo mismo en sus 6 páginas. Las etiquetas ya cabían, pero tenían una caja 12 px
  más ancha que el espacio útil, así que ahora no pueden desbordarse si cambia el texto. El resultado visual
  es el mismo.
- **Revisión:** se midió cada etiqueta de las 12 páginas, 6 de escritorio y 6 de tablet. Ninguna sale ya del
  panel.
- **Móvil:** sin cambios. Los filtros son píldoras y todas sus etiquetas caben.

**Un cambio de texto, para que no se parta una palabra.** En tablet, la palabra «Dermatológicamente» mide
156 px y la etiqueta tiene 114 px, así que se habría partido a media palabra. «Dermatológicamente probado»
pasó a «Probado por dermatólogos» en el filtro Características del nivel 1 de Belleza, en escritorio y en
tablet, para que digan lo mismo.

**Lo que no se encontró:** en la captura de Alan aparece un filtro «Descuento» debajo de Material. Ningún
frame del archivo tiene un texto «Descuento» como filtro. Se buscó en toda la página. Si lo agregó alguien
por su cuenta, hay que decir en qué frame para revisarlo también.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`: filtros del menú lateral de las 12 páginas de escritorio y tablet de Bebés
  y Belleza.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió corregir las malas aplicaciones del texto en los filtros y que se acoplen al panel, tal como los
de Jess.

**Pendiente:**
- **Plantillas de Jess:** su tablet tiene el mismo ancho fijo. Conviene avisarle, porque se verá con sus
  propias etiquetas largas.
- **«Descuento»:** saber en qué frame está.
