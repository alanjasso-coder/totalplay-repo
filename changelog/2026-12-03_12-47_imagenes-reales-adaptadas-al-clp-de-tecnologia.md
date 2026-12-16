# Imágenes reales adaptadas a los espacios fijos del CLP de Tecnología nivel 1

**Fecha:** 2026-12-03 12:47
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió respetar los espacios que ya tiene el CLP con medidas del manual, en sus 4 niveles. Las imágenes reales de
Tavi (`img_tpshop/`) se adaptan a esos espacios, con cambios ligeros, en el lugar que indica el chat.

**Decisiones de Alan:**
- El carrusel «Complementa tu equipo» del nivel 1 se queda oculto: ya no se va a mostrar.
- El carrusel «También te puede interesar» también se va a ocultar.

**Cómo se adaptaron.** Se extendió el fondo de cada imagen: se prolongan sus bordes con desenfoque y la unión se
difumina. Así no se recorta ni el texto ni el producto. Los archivos adaptados están en `img_tpshop/adaptadas/`.

| Imagen original | Medida original | Adaptada | Espacio del nivel 1 |
|---|---|---|---|
| `principaltecnologia` | 1088 × 364 | 1088 × 458 (+47 px arriba y abajo) | Hero (`675:20267`) |
| `celulares_web` | 1088 × 364 | 1088 × 458 | Banner 2, antes Videojuegos (`675:20327`, ahora «banner-2-celulares») |
| `principalteeles_web` | 1088 × 364 | 1088 × 458 | Banner 4, antes Computadoras y tablets (`675:20614`, ahora «banner-4-pantallas») |
| `2teeles_web` | 1088 × 364 | 1088 × 458 | Banner 5, antes Accesorios (`675:21179`, ahora «banner-5-pantallas-hogar») |
| `telefonia` | 268 × 310 | 268 × 430 (+40 arriba, +80 abajo) | Card «Celulares y telefonía» (`675:20295`) |
| `computo` | 268 × 310 | 268 × 430 | Card «Computadoras y tablets» (`675:20296`) |
| `pantallas` | 268 × 310 | 268 × 430 | Card «TV y video» (`675:20297`) |
| `audio` | 268 × 310 | 268 × 430 | Card «Audio» (`675:20298`) |
| `videojuegos` | 268 × 310 | 268 × 430 | Card «Videojuegos» (`675:20301`) |
| `casainteligente` | 268 × 310 | Recorte del producto, sin el texto, a 256 × 220 | Mini card «Casa inteligente» (`675:20308`) |

El banner 3 («Tiendas oficiales») conserva su imagen, porque no llegó una real para ese espacio.

**Mini cards de Audio y Computadoras y tablets.** Alan pidió agregar Audio y Cómputo a la fila de subcategorías
secundarias, aunque ya tienen card grande. Se agregaron dos mini cards después de Instrumentos musicales: Audio
(`769:13415`) y Computadoras y tablets (`769:13420`, con el nombre del árbol).
- **Imagen:** el producto recortado de `audio` y de `computo`, sin el texto, a 256 × 220 (`img_tpshop/adaptadas/`).
- **Promoción:** la misma que su card grande, «2x1» y «12 MSI». La etiqueta se ajusta al ancho del texto.
- **Fila:** ahora tiene 5 mini cards y sigue centrada.

**Ajustes en los espacios:**
- **Banners:**
  - Se ocultaron el mensaje, el degradado y el contorno de campaña, porque las imágenes traen su propio texto.
  - Se quitó el espejo horizontal que tenía la capa «foto». Con el espejo, el texto de las imágenes salía al revés.
  - Los puntos del carrusel se conservan.
- **Cards de subcategoría:**
  - Se ocultó el nombre del info-banner, porque la imagen ya lo trae.
  - Se conservan la promoción («18 MSI», «12 MSI», «30% OFF», «2x1», «15% OFF») y la flecha.
  - El degradado oscuro ahora solo cubre la parte de abajo, donde está la promoción.
- **Mini card de Casa inteligente:**
  - Se conserva su etiqueta «25% OFF» y su nombre debajo.

**Revisión con capturas.** El hero, los banners 2, 4 y 5, el carrusel de subcategorías y las mini cards se ven completos,
sin texto cortado ni repetido. En el banner de Celulares, la extensión de abajo prolonga las muñecas con desenfoque.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso», pantalla `675:19895`: los nodos de la
  tabla.
- `img_tpshop/adaptadas/`: las 12 imágenes adaptadas, contando las dos mini cards.

## Por qué

Para usar las imágenes reales del Shop sin cambiar los espacios del CLP con medidas del manual.

**Pendiente:**
- ~~«Tecnología para ti» (`banner1`) no tiene espacio~~. Resuelto: va en la card banner del nivel 2 de TV y video (ver
  `2026-12-03_13-09_card-banners-de-tv-y-video-con-imagenes-lifestyle.md`).
- Los 6 tamaños de pantalla no tienen espacio con imagen: en el nivel 3 los hijos de Pantallas son chips.
- **Nombres en las imágenes:** «Telefonía», «Cómputo» y «Pantallas» no se llaman como en el árbol («Celulares y
  telefonía», «Computadoras y tablets», «TV y video»).
- **31 o menos pulgadas:** la imagen muestra una tele de 32".
