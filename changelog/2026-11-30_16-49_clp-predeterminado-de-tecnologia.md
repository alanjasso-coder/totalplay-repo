# CLP predeterminado de Tecnología: niveles 1 a 4 (escritorio)

**Fecha:** 2026-11-30 16:49
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

En la sesión del 27 de noviembre se pidió al equipo de diseño un CLP predeterminado: la versión que se ve cuando nadie
ha configurado la categoría en Page Designer (sin ella, la navegación marca error). El 30 de noviembre Jess dio el
criterio: armarlo solo con lo que **no depende de una imagen** (carruseles Einstein, marcas, grid de productos, otros
carruseles, y el árbol con los filtros).

Se armaron cuatro vistas de escritorio, una por cada nivel de Tecnología, en la página «page designer» del archivo
`WyaiH0YVrlOXPQfnQgemSO`, debajo de los niveles con medidas del manual (y = 9500), con el ancho de «Caso de uso DESK»
(1280 px, columna de 908 px). Primero se hicieron tres (1, intermedio y último) agrupando los niveles 2 y 3 como
«intermedio», porque el 27 se habló de un predeterminado para todos los niveles menos el primero y el último. Alan
pidió una vista por nivel y se agregó el nivel 3.

| Vista | Nodo | Base |
|---|---|---|
| Nivel 1 | `203:47654` | Nivel 1 de Tecnología |
| Nivel 2 | `203:49836` | Nivel 2 (Computadoras y tablets) |
| Nivel 3 | `203:51602` | Nivel 3 (Accesorios de cómputo y tablets) |
| Nivel 4, último nivel | `203:53617` | Nivel 4 (Mouse, teclados y webcams) |

**Rehechas con la lógica de «Caso de uso DESK».** Alan pidió basar las vistas en esa sección: cada nivel conserva su
encabezado, su árbol, sus filtros y sus módulos en el mismo orden, y solo se quita lo que necesita una imagen. La
primera versión se apartaba de esa lógica en cuatro cosas, ya corregidas: había quitado los chips de los niveles 2 y 3
y Imperdibles de los niveles 1 y 2, había puesto marcas en el nivel 3 y había agregado dos carruseles al nivel 2.
Además, el grid del nivel 3 había quedado en 20 productos y ahora llega a 24. Los nodos de la tabla son los de esta
segunda versión.

**Ancho de 1280 px, igual que DESK.** Las dos primeras versiones medían 1460 px (columna de 1088 px) para que cupiera
el hero del manual, que aquí no se usa. Alan pidió el ancho de DESK, que no respeta ese banner. Medido en DESK:
1280 px de página = 32 + panel de 292 + 16 + columna de 908 + 32; carruseles con tarjetas de 214 px; grid de 4
tarjetas de 215 px; pie de página de 1216 px de contenido. Las cuatro vistas se pasaron a esas medidas (mismos nodos).
Las tarjetas de producto conservan la imagen de 188 × 190 px con 13 px de margen, que en una tarjeta de 214 o 215 px
es el esquema del manual. Se ajustaron los márgenes del texto del grid, la flecha de Imperdibles, el pie de página,
los encabezados y las notas. Las versiones con medidas del manual se pasaron a 1280 px y luego volvieron a 1460 px por pedido de Alan; solo los CLP predeterminados quedan en 1280 px.

Cada vista lleva un encabezado y una nota por módulo («automático» o «configurable»). A la izquierda, en
`194:54733`, está el cuadro de criterio y supuestos.

**Entra:** árbol con filtros, chips de subcategorías (niveles 2 y 3), Imperdibles (niveles 1 y 2), carruseles
Einstein sin tarjeta banner, marcas destacadas (niveles 1 y 2), grid
de productos (24 con «Ver más»; 20 por carga con el botón «Ver todos los resultados» en el último nivel) y los otros
carruseles.

**No entra (necesita una imagen):** hero, tarjetas promocionales, banner de los carruseles, tiendas oficiales y las
subcategorías con imagen del nivel 1.

**Supuestos marcados en el cuadro** (por confirmar con Jess y el equipo):
- Chips de subcategorías (niveles 2 y 3): se quedan, como en DESK, en un color neutro provisional (`#4B5563`). Jess
  no los mencionó.
- Imperdibles (niveles 1 y 2): se queda. En la sesión del 27, según la transcripción, dijeron que es de lo que nadie
  configura.
- Patrocinados y «Promo exclusiva» quedan fuera: son configuración comercial y su convivencia con Einstein sigue
  abierta desde el 27.
- La descripción del encabezado es configurable y, si no hay, se oculta.
- Cuatro vistas, una por nivel, aunque Jess habla de una sola.
- Marcas destacadas solo en los niveles 1 y 2, como en DESK.
- Último nivel: contador «1 a 20» (sesión del 27) en lugar de «1 a 48».
- Las filas repetidas del grid son relleno para llegar a 24 (20 en el último nivel).

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «page designer»: cuatro frames nuevos, sus encabezados, notas y el cuadro de
  supuestos. Las versiones con medidas del manual y la sección «Caso de uso DESK» no se tocaron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Responder a lo pedido el 27 con un diseño concreto para que Jess, Beto y Naye lo revisen antes de documentarlo.

**Pendiente:**
- Confirmar los supuestos con Jess.
- Qué muestra por defecto la barra de categorías bajo el header (Incidencia 1).
- Facets por categoría, color neutro por defecto y el caso de Einstein con pocas recomendaciones.
- Aprobación de Anabel antes de documentar.
- Tablet y móvil.
