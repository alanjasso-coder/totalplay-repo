# Revisión de preprod: categorías contra lo solicitado

**Fecha:** 2026-11-27 15:59
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alex pidió, vía Jorge Castillo, revisar si las categorías implementadas en preprod concuerdan con lo solicitado y
si la liberación afecta otras secciones, antes de las 17:30. Jorge no tiene trazabilidad de cómo se solicitó.

**Cómo se revisó** (solo lectura):
- Se pidió la página de preprod de cada categoría del Excel (3,459, de 4 en 4) y se leyó título, productos,
  árbol, barra, facets y enlaces.
- Se comparó preprod con producción en la home, ficha de producto, tienda, colección, búsqueda y 89 categorías
  de los 4 niveles. Fueron unas 95 páginas públicas de producción, no un rastreo completo.
- La referencia fue el Excel del árbol, el diseño de Jess y la sesión del 27 nov. No se tuvo la solicitud original.

**Qué se encontró:**
- **Otras secciones:** sin diferencias, salvo la **barra secundaria** (nueva en las categorías con productos) y
  una categoría de nivel 4 (*iPhone*, en Fundas para celulares) que en producción no existe.
- **Barra secundaria:** muestra la categoría y sus hermanas. El diseño y la sesión piden el nivel 1 consultado
  más sus subcategorías, configurables por negocio y fijas en los 4 niveles.
- **Excel contra preprod:** de 3,459 categorías, 1,808 tienen productos, 1,490 existen sin productos y 161 no
  existen. De nivel 1, 8 de 29 no existen (Hot Sale, Navidad, Florerías, Licorería, Marcas destacadas,
  Instrumentos musicales, Productos internacionales, Accesorios y herramientas).
- **Moda:** «Ropa» de nivel 3 no tiene productos y no aparece en el árbol, así que sus 64 subcategorías de nivel 4
  (con productos) quedan sin enlace desde su padre.
- **Diferencias de datos:** 129 nombres distintos (46 «Inactiva»), 11 categorías de la tienda que el Excel no
  tiene, 4 ids del Excel con espacio raro y 31 grupos de hermanas duplicadas.

## Qué se modificó

- `portal-web/paginas-de-categoria/Revisión de preprod - categorías contra lo solicitado (27 nov).md`: informe.
- `portal-web/paginas-de-categoria/revision-preprod-2026-11-27.csv`: una fila por categoría del Excel.
- Ningún archivo de la tienda ni de Figma.

## Por qué

Responder a Alex antes de las 17:30 con evidencia de qué cambió y qué no concuerda.

**Pendiente:**
- **Lista de ids o ticket de lo liberado:** hace falta para cerrar qué categorías incluía la liberación.
- **Confirmar la regla de la barra:** diseño (nivel 1 + subcategorías) o hermanas.
- **Excel:** actualizar nombres corregidos y las 11 categorías nuevas, una vez confirmado.
- **Producción:** no se rastreó completa, a propósito.
