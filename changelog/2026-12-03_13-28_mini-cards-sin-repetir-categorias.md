# Mini cards sin repetir las categorías del carrusel de arriba

**Fecha:** 2026-12-03 13:28
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió cambiar las mini cards de Audio y Computadoras y tablets del nivel 1 de Tecnología, porque repetían
categorías que ya tienen card grande en el carrusel de arriba. Se cambió en los dos CLP: el del manual y el de nuestras
medidas.

Del árbol de Tecnología, las únicas que no tienen card grande son Casa inteligente, Fotografía e Instrumentos
musicales. Esas tres forman ahora la fila, en ese orden y en las dos versiones.

| Mini card | Promoción | Imagen |
|---|---|---|
| Casa inteligente | 25% OFF | La de Tavi, sin cambios |
| Fotografía | 20% OFF, la que tenía antes | Nueva: cámara sin espejo |
| Instrumentos musicales | 15% OFF, la que tenía antes | Nueva: guitarra eléctrica y teclado |

**Imágenes nuevas:**
- Tavi no mandó imagen para Fotografía ni para Instrumentos musicales. Se generaron con la IA de imágenes de Figma (2
  generaciones), con el estilo de sus imágenes de categoría: fondo azul con ondas de luz cian y el producto al centro.
- **Archivos:** en `img_tpshop/adaptadas/` (`fotografia_mini_256x220`, `instrumentos_mini_256x220`) y en
  `img_tpshop/adaptadas/pdtpgo/` (`fotografia_mini_174x174`, `instrumentos_mini_174x174`).

**Nodos:**
- **CLP del manual:** las mini cards de Audio (`769:13415`) y Computadoras y tablets (`769:13420`) pasaron a ser
  Fotografía e Instrumentos musicales. Se cambiaron nombre, imagen y promoción.
- **CLP de nuestras medidas:**
  - Se volvieron a mostrar las mini cards originales de Fotografía (`679:27522`) e Instrumentos musicales (`679:27530`),
    con las imágenes nuevas, y se movieron después de Casa inteligente.
  - Se borraron las copias de Audio y Computadoras y tablets (`779:13468`, `779:13473`), que se habían creado en esta misma
    sesión.

Se borraron los marcos temporales de la generación y la subida en la página «00-cover».

**Revisión con capturas.** Las dos filas se ven completas, centradas y con la misma promoción en las dos versiones.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso»: las filas de subcategorías secundarias
  `675:20302` (manual) y `679:27521` (nuestras medidas).
- `img_tpshop/adaptadas/`: las 4 imágenes nuevas. Las de Audio y Cómputo quedan en la carpeta, aunque ya no se usan en
  las mini cards.

## Por qué

Para que la fila de subcategorías secundarias muestre categorías que no están en el carrusel de arriba.

**Pendiente:** validar con Tavi las dos imágenes generadas por IA, o pedirle las definitivas.
