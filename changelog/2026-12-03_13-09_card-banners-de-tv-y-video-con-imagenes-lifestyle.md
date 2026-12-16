# Card banners de TV y video con imágenes lifestyle (niveles 2 a 4)

**Fecha:** 2026-12-03 13:09
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió llenar las card banners de las pantallas de TV y video con medidas del manual. Una lleva «Tecnología para ti»
(`img_tpshop/banner1.png`), que no tenía espacio. Las otras dos se crearon nuevas, con la línea gráfica de las
imágenes lifestyle de Tavi.

| Pantalla | Carrusel | Card banner | Imagen |
|---|---|---|---|
| Nivel 2 · TV y video (`675:14755`) | «Últimas piezas a super precios» | `675:15193`, antes «Tu cine en casa» | `banner1` («Tecnología para ti»), sin cambios |
| Nivel 3 · Pantallas (`675:16092`) | «Lo más visto» | `675:16483`, antes «Más pulgadas, más emoción» | Nueva: `banner_mas_pulgadas_382x602` |
| Nivel 4 · 55 a 64 pulgadas (`675:17542`) | «Lo más visto» | `675:17849`, antes «Cada detalle en 4K» | Nueva: `banner_detalle_4k_382x602` |

**Las dos imágenes nuevas:**
- **Línea gráfica de Tavi:**
  - Foto de estilo de vida con pared azul eléctrico y una línea de luz neón cian.
  - Piso gris brillante y regalos con moño azul.
  - Texto blanco centrado abajo, en Montserrat SemiBold de 26 px, con sombra suave.
- **Texto:** el mismo que ya tenía cada card. «Más pulgadas, más emoción» va en dos líneas para que quepa con el mismo
  tamaño de letra.
- **Contenido:** sigue el de la imagen que había.
  - En el nivel 3, dos amigos festejan un partido en una pantalla grande.
  - En el nivel 4, un joven ve una pantalla de 55" con un colibrí.
- **Origen:** se generaron con la IA de imágenes de Figma (2 generaciones), se recortaron a 382 × 602 (el doble de
  190 × 301) y se les puso el texto.
- **Archivos:** quedan en `img_tpshop/adaptadas/`.

**Ajustes en las tres cards**, igual que en «Top de ventas» del nivel 1:
- Se ocultaron el título encimado y la flecha, porque las imágenes traen su propio texto.
- Los degradados de la card quedaron apagados, no borrados.
- La «Zona segura» se conserva como estaba.

Se borraron los marcos temporales que dejaron la generación y la subida en la página «00-cover».

**Revisión con capturas.** Las tres cards se ven completas y su texto se lee.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso»: las tres card banners de la tabla.
- `img_tpshop/adaptadas/banner_mas_pulgadas_382x602.png` y `banner_detalle_4k_382x602.png` (nuevas).

## Por qué

«Tecnología para ti» necesitaba un espacio visible, y las card banners de TV y video tenían imágenes de prueba.

**Pendiente:**
- **Texto fuera de la zona segura:** en las tres cards el texto queda debajo, igual que en las imágenes de Tavi. En el
  nivel 3, la línea punteada cruza «Más pulgadas,».
- **Validar con Tavi:**
  - Las dos imágenes generadas por IA, o pedirle las definitivas.
  - Que «Tecnología para ti» vaya en el nivel 2 de TV y video, aunque la foto muestre audífonos y celular.
