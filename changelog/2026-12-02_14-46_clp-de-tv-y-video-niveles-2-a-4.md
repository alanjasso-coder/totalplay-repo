# CLP de TV y Video › Pantallas › 55 a 64 Pulgadas: niveles 2 a 4 (escritorio)

**Fecha:** 2026-12-02 14:46
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió armar el CLP de la ruta Tecnología › TV y Video › Pantallas con lo que hay en producción (categorías,
árbol, facets e imágenes) y con las medidas del manual, respetando la lógica del árbol y de los facets. El nivel 1
(Tecnología) ya existía.

Se armaron tres vistas de escritorio en la página «page designer» del archivo `WyaiH0YVrlOXPQfnQgemSO`, en y = 4210, a
la derecha de las versiones de Computadoras y tablets. Cada una es copia del nivel equivalente con medidas del manual
(1460 px de página, columna de 1088 px), que no se tocó.

| Vista | Nodo | Base |
|---|---|---|
| Nivel 2 · TV y Video | `269:50000` | `180:45066` (Computadoras y tablets) |
| Nivel 3 · Pantallas | `269:51361` | `183:46237` (Accesorios) |
| Nivel 4 · 55 a 64 Pulgadas (último nivel) | `269:52835` | `183:48706` (Mouse, teclados y webcams) |

**Fuente:** cuatro lecturas de solo lectura de `www.totalplayshop.mx` el 2 de diciembre (Tecnología y las tres
categorías de la ruta) y el Excel del árbol de Naye. De ahí salen los nombres de las categorías, sus hijos, los
facets de precio y marca, 60 productos con su precio, precio de lista e imagen, y los logos de marcas destacadas.

**Árbol.** Los ancestros llevan ‹, el nivel actual va en negrita y los hijos van debajo. Solo llevan flecha › los
hijos que tienen otro nivel. Nivel 2: Pantallas, Reproductores de Video, Muebles y soportes para TV, y Accesorios TV y
Video. Nivel 3: los 6 rangos de pulgadas, sin flecha porque son el último nivel. Nivel 4: 55 a 64 Pulgadas, sin
hijos. Los nombres conservan la capitalización de producción («TV y Video», «31 o Menos Pulgadas»).

**Facets.** Precio, Marcas y Envío, luego los facets propios de la categoría y al final Descuento. Cada facet tiene de
2 a 8 opciones y lleva «Ver más» cuando hay más.
- Precio y Marcas salen de los facets de producción.
- Tamaño, Resolución, Sistema operativo, Conectividad y Tipo de pantalla salen de los nombres de los productos reales.
- No se usó «Comprar por Color» de producción porque solo trae «Negro».
- Nivel 4: se quitó Resolución porque todos los productos son 4K y un filtro con una opción no sirve. Se quitó «Uso»,
  que venía de mouse y teclados. Quedan siete facets.

**Módulos y contenido.**
- Barra de categorías bajo el header con las 9 de Tecnología, en el orden de producción.
- Chips con los hijos, en los niveles 2 y 3.
- Fotos de producto reales del CDN del Shop (480 × 480). No se repite ningún producto en la misma página.
- Tiendas oficiales (nivel 2): Samsung, Steren, Fussion, Telmov y HP, con las imágenes de Naye a 385 × 209, sin el
  texto encima.
- Marcas destacadas (nivel 2): Samsung, LG, Hisense, TCL y Xiaomi, con los logos del Shop.
- «Complementa tu escritorio» pasa a «Complementa tu pantalla» (soportes, antenas, cables).
- Los 7 banners de los carruseles (190 × 301) son fotos generadas con IA, sin texto ni marcas: producción no tiene
  imágenes de Page Designer para estas categorías.
- Se ocultaron los puntos de color de las tarjetas, porque los productos de esta ruta no traen variantes de color.

Cada vista lleva un encabezado con la fuente y los supuestos.

**Supuestos** (por confirmar con Jess):
- El nivel 4 es una propuesta: 55 a 64 Pulgadas es uno de los 6 rangos de Pantallas.
- El contador del nivel 4 («de 22 resultados») es el total que mostraba producción el 2 de diciembre.
- Xiaomi entra como quinta marca destacada porque JVC y Aiwa, con más productos, no tienen logo en el Shop.
- Los nombres de producto se limpiaron de claves de seller (por ejemplo, «alb», «ort», «syp»).

**Revisión con capturas.** El árbol, los facets, las tabs, las tarjetas y las imágenes están en su lugar. Hay dos
recortes que también están en los frames de origen, porque son carruseles con flechas: la 5.ª tarjeta de cada
carrusel y los chips que no caben. En el nivel 2, «Categoría» mide 24 px y en los niveles 3 y 4 mide 18 px; también
viene así del origen.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «page designer»: tres frames nuevos con sus encabezados (`269:51358`,
  `269:52832`, `269:54262`). Los frames de origen no se tocaron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Para tener una segunda ruta completa de Tecnología con contenido real, aparte de Computadoras y tablets, y comprobar
que la estructura del CLP aguanta otra categoría con su propio árbol y sus propios facets.

**Pendiente:**
- Confirmar los supuestos con Jess.
- Tablet y móvil de esta ruta.
- Fotos definitivas para los banners, si Page Designer va a tener imágenes propias de estas categorías.
