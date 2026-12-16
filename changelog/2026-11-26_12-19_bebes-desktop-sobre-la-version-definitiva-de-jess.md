# Bebés en escritorio rehecho sobre la versión definitiva de Jess

**Fecha:** 2026-11-26 12:19
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**El encargo:** Jess dejó la versión definitiva de escritorio de las páginas de categoría, con Moda como
ejemplo. Está en Figma `WyaiH0YVrlOXPQfnQgemSO`, sección «Caso de uso DESK Jess MODA» (`49:18366`). Alan
pidió rehacer Bebés sobre ella, con la lógica de Bebés.

**Lo que cambió en la versión definitiva respecto a la anterior:**
- **Cuatro niveles:** Moda › Mujer › Ropa › Abrigos. El último funciona como página de resultados.
- **Filtros en todos los niveles, también en el 1:** Precio, Marcas, Envío, Tallas, Colores y Material.
  Antes el nivel 1 no llevaba filtros.
- **Las mismas pestañas en todos los niveles:** la categoría y algunas de sus subcategorías.
- **Encabezado nuevo desde el nivel 2:**
  - en los niveles 2 y 3, título y descripción;
  - en el último nivel, título y una caja «1 a 48 de N resultados para "…"», que reemplaza la barra
    «Resultados para…».
- **Árbol del menú lateral:** muestra los padres con flecha de regreso, la categoría actual y sus hijas, con
  flecha a la derecha.
- **Contenido en columna:** en el nivel 2, los chips y «Imperdibles» van en la columna de contenido, al
  lado del menú. Los chips también aparecen en el nivel 3.
- **Controles de carrusel:** flechas sobre las tarjetas de promoción y a un costado de «Imperdibles».
- **Carruseles de abajo del nivel 1:** quedan alineados con la columna (x 340).

**Cómo se pasó a Bebés.** El árbol del Excel de Bebés llega a 3 niveles en la ruta de Alan: Biberones y
tetinas no tiene hijas. Solo «Cuarto del bebé › Seguridad para bebés» tiene un nivel 4. Por eso Bebés queda
en 3 páginas, y la última usa el diseño del último nivel de Jess (página de resultados):

| Bebés | Diseño de Jess que usa | Frame |
|---|---|---|
| 1 · Bebés | Nivel 1 | `51:18513` |
| 2 · Comida para bebé y lactancia | Nivel 2 | `51:20328` |
| 3 · Biberones y tetinas | Nivel 4 (último nivel) | `51:21789` |

**Contenido.** Es el mismo de la versión anterior de Bebés: productos reales del Shop, precios, fotos, banner
con texto editable, tiendas, marcas y patrocinados. Encima, lo propio de la versión definitiva:
- **Pestañas en los 3 niveles:** Bebés, Pañales y toallitas, Carriolas, Comida y lactancia, Cuarto del bebé
  y Ropa y zapatos.
- **Árbol del Excel:**
  - nivel 1: las 11 subcategorías de Bebés (se suma Zapatos);
  - nivel 2: las 15 hijas de Comida para bebé y lactancia;
  - nivel 3: ‹ Bebés › Comida para bebé y lactancia › Biberones y tetinas.
- **Encabezados:**
  - nivel 2: «Comida para bebé y lactancia», con una descripción;
  - nivel 3: «Biberones y tetinas · 1 a 48 de 472 resultados». Los 472 productos son los que marca el
    Shop el 26 nov.
- **Filtros adaptados a Bebés:**
  - **Precio y Envío:** como los de Jess.
  - **Marcas:** las del Shop. En el nivel 1, una selección de marcas de bebé; en los niveles 2 y 3, las de
    su página.
  - **Tallas:** pasa a «Edad» en el nivel 1, a «Etapa» en el 2 y a «Capacidad» en el 3.
  - **Colores y Material:** con valores de bebé (plástico libre de BPA, silicón, vidrio…).
  - **Enlaces «Ver más»:** cada uno nombra su filtro. En la de Jess todos decían «Ver más marcas».
- **Chips del nivel 2:** las 8 hijas que ya tenía Bebés, alineadas a la izquierda y con desplazamiento
  horizontal, porque son más largas que las de Moda.

**Ajustes sobre la versión de Jess:**
- **Patrocinado del nivel 1:** en la cuadrícula del nivel 1 de Jess estaba en 4.º lugar; se pasó al 3.º. Es
  la regla, y así está en sus niveles 2 a 4.
- **Menú principal:** «Tecnología» aparecía activa y se desactivó, como en el resto de las páginas de
  categoría.
- **Banner del nivel 1:** se usó el de Bebés con texto editable. El de Jess es solo una imagen.

**Versión anterior.** Los tres frames anteriores de Bebés no se borraron. Están en la sección «Caso de uso
DESK · Bebés versión anterior (25 nov)» (`51:18512`), arriba de la de escritorio, y son la fuente del
contenido. Se pueden borrar cuando el equipo lo apruebe.

**Revisión contra los comentarios de Jess en Slack (26 nov, 12:04–12:27):**

| Comentario de Jess | Estado en Bebés desktop |
|---|---|
| La flecha del bento de «Imperdibles», porque puede tener hasta 20 productos | Ya estaba: es su componente `Frame 2147224777`, en los niveles 1 y 2 |
| El bento muestra 4 productos en escritorio | 4 productos en los niveles 1 y 2 |
| El bento marca más jerarquía que el resto | Igual que en Moda: contenedor coral con título grande y tarjetas de 209 px |
| No hace falta un nivel 4 | Bebés se queda en 3 niveles. Se descartó la ruta de Cuarto del bebé |
| Más cajas de filtro, acordes con la categoría, no solo las dos de antes | 6 cajas en cada nivel, adaptadas a Bebés |
| Los espacios entre bloques tienen que seguir la jerarquía acordada | Mismos espacios que en Moda. Se corrigió una diferencia en el nivel 2: entre el encabezado y el contenido quedaban 64 px porque la descripción ocupa una línea y la de Jess dos. Se subió el contenido para dejar 40 px, como en Moda |

**Color de los chips según la categoría (comentario de Jess en Slack, 26 nov).** Jess pidió que los
chips de subcategoría, los botones que funcionan como filtro, usen un color acorde con la categoría que
ilustran. Así se muestra que el componente es versátil.
- **Color de Bebés:** azul aqua profundo `#007085`, el blue-900 de la paleta, con texto blanco `#fcfcfc`.
- **Por qué ese color:**
  - es de la familia del cian del Shop;
  - es tranquilo y neutral para bebé;
  - se distingue del rojo de Moda (`#B42318`) y del magenta y el morado de las otras categorías.
- **Contraste:** 5.6:1, que cumple AA para texto normal. El blue-800 (`#008ea8`) se descartó porque no
  llega (3.8:1).
- **Dónde se aplicó:** a los 8 chips del nivel 2 de Bebés en escritorio (`51:20328`), tablet (`15:4679`) y
  móvil (`27:6402`).
- **Belleza:** queda pendiente para cuando Bebés esté estable.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»:
  - sección `1:3348`: tres frames nuevos (`51:18513`, `51:20328` y `51:21789`);
  - sección nueva `51:18512` con los frames anteriores (`1:3349`, `1:4879` y `1:5981`).
- La sección de Jess no se modificó.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Jess cerró la versión definitiva de escritorio y Alan pidió alinear Bebés con ella.

**Pendiente:**
- **Bebés tablet y móvil:** salieron de la versión anterior de escritorio. No tienen filtros en el nivel 1
  ni los encabezados nuevos.
- **Belleza escritorio, tablet y móvil:** siguen la versión anterior de Jess.
- **Filtros a validar con el equipo:** Edad, Etapa, Capacidad y los valores de Colores y Material son
  propuestas de diseño. En Bebés, el Shop solo tiene Color y Talla.
