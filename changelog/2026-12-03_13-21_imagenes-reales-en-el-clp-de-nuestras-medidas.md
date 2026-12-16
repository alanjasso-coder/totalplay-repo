# Imágenes reales en el CLP de TV y video con nuestras medidas, y card promo corregida

**Fecha:** 2026-12-03 13:21
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**1. Card «Promo exclusiva» de «Productos destacados».** Alan vio que la franja de la promo tapaba el título del módulo y
que la card no se alineaba con sus vecinas. Se corrigió en las pantallas con medidas del manual (niveles 1 a 4) y en las
de nuestras medidas (niveles 1 a 4).

- **Franja:** pasa de 40 a 36 px de alto, como en nuestras medidas. Queda a 7 px bajo el título.
- **Card:** su parte blanca empieza a la misma altura que sus vecinas y termina con ellas.
- **Medidas del manual, niveles 2 a 4:** era donde la franja tapaba el título (`675:15396`, `675:16640`, `675:18006`).
- **Medidas del manual, nivel 1 (`675:20647`):** la franja tocaba el título; se ajustó igual.
- **Nuestras medidas (`679:22826`, `679:23938`, `679:24787`, `679:27860`):** solo estaban 1 px fuera de lugar.

**2. Lo mismo que en el CLP del manual, en el CLP con nuestras medidas** («CLP [Tecnología-Nivel_1-4-TV y Video] ·
medidas PD_TPGO», `679:27113`). Las imágenes se adaptaron a cada espacio sin cambiar sus medidas, y se colocaron en el
mismo acomodo que en el manual.

| Espacio | Medida | Nodo | Imagen |
|---|---|---|---|
| Hero | 908 × 240 | `679:27486` | `principaltecnologia` |
| Banner nuevo, después de subcategorías secundarias | 908 × 240 | `779:13408` «banner-2-celulares» | `celulares_web` |
| Banner nuevo, después de marcas destacadas | 908 × 240 | `779:13428` «banner-4-pantallas» | `principalteeles_web` |
| Banner nuevo, después de productos destacados | 908 × 240 | `779:13448` «banner-5-pantallas-hogar» | `2teeles_web` |
| Cards de subcategoría | 195 × 240 | `679:27514`…`27517`, `679:27520` | `telefonia`, `computo`, `pantallas`, `audio`, `videojuegos` |
| Mini card Casa inteligente | 87 × 87 | `679:27527` | Producto de `casainteligente` |
| Mini cards nuevas Audio y Computadoras y tablets | 87 × 87 | `779:13468`, `779:13473` | Producto de `audio` y de `computo`, con «2x1» y «12 MSI» |
| Card banner de «Lo más visto», nivel 1 | 214 × 397 | `679:27619` | `banner2` («Top de ventas») |
| Card banner, nivel 2 | 214 × 397 | `679:22626` | `banner1` («Tecnología para ti») |
| Card banner, nivel 3 | 214 × 397 | `679:23913` | «Más pulgadas, más emoción» (generada) |
| Card banner, nivel 4 | 214 × 397 | `679:24762` | «Cada detalle en 4K» (generada) |

**Cómo se adaptaron:**
- **Banners:** se escalaron al ancho (908) y se recortaron 32 px arriba y abajo. No hay que extender el fondo y no se
  corta ni el texto ni el producto.
- **Cards de subcategoría:** se escalaron al ancho (195). La imagen sube 14 px para que su texto quede arriba de la
  promoción, y abajo se extiende el fondo azul.
- **Mini cards:** es el producto recortado en cuadrado, sin el texto, al doble de tamaño (174 × 174).
- **Card banners:** al doble de tamaño (428 × 794). La imagen se escaló 1.12 y se extendió el fondo 40 px arriba y 80 abajo.

**Ajustes en los espacios**, los mismos que en el manual:
- **Hero y banners nuevos:**
  - La capa «foto» ahora cubre todo el banner; antes medía 680 de ancho y estaba a la derecha.
  - Se ocultaron el degradado, el contorno de campaña y el mensaje. Los puntos del carrusel se conservan.
  - Los tres banners nuevos son copias del hero, con su misma medida.
- **Cards de subcategoría:** se ocultó el nombre. El degradado oscuro solo cubre la parte de abajo, igual que en el
  manual.
- **Mini cards:** la fila queda como en el manual: Casa inteligente, Audio y Computadoras y tablets. Fotografía e
  Instrumentos musicales se ocultaron, no se borraron.
- **Card banners:** se ocultaron el título encimado y la flecha, y se apagaron los degradados.

La pantalla del nivel 1 pasa de 5254 a 6094 px de alto por los tres banners nuevos, y sigue cabiendo en su contenedor.
Se borraron los 16 marcos temporales de la subida en la página «00-cover».

**Revisión con capturas.** El nivel 1 completo y las tres card banners de los niveles 2 a 4 se ven completos, sin texto
cortado ni encimado.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso»: los nodos de las tablas.
- `img_tpshop/adaptadas/pdtpgo/`: las 16 imágenes adaptadas a nuestras medidas (nuevas).

## Por qué

Para que las dos versiones del CLP, la del manual y la de nuestras medidas, se puedan comparar con las mismas imágenes
reales.

**Pendiente:**
- Lo mismo que en el CLP del manual:
  - Las dos imágenes generadas por IA esperan la validación de Tavi.
  - Los nombres de las imágenes de categoría no coinciden con el árbol.
  - La imagen de 31 pulgadas muestra una tele de 32".
