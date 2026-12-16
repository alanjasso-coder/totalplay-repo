# Imagen «Top de ventas» en «Lo más visto» del CLP de Tecnología nivel 1

**Fecha:** 2026-12-03 12:25
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Tavi compartió por WhatsApp las imágenes reales para el CLP de Tecnología. Alan las guardó en `img_tpshop/` (18
archivos) y pidió aplicarlas poco a poco, empezando por las que ya encajan sin decidir nada.

**Primera imagen aplicada.** «Top de ventas» (`img_tpshop/banner2.png`, 382 × 602) se puso en la card banner del
carrusel «Lo más visto». Es la pantalla «CLP [Tecnología-Nivel_1] · A · cinco banners de Page Designer» (`675:19895`) del
Figma «Navegabilidad» (`MWkhxOKC4UyTPqy5XH61sA`), página «🖍️ UI caos de uso». La imagen mide el doble del espacio del
manual (190 × 301), así que entra sin recortarse.

- **Imagen:** se cambió en `675:20400` («media wrapper»).
- **Texto:** el título encimado («Más pantalla, más batería, más tú», `675:20403`) se ocultó, porque la imagen ya trae
  su texto.
- **Degradado:** el degradado oscuro de la card se apagó; no se borró. Servía para que se leyera el título que ya no se
  muestra.
- **Flecha:** primero se movió al borde derecho; al final se ocultó (`675:20404`). Ver la segunda imagen.

**Segunda imagen, probada y revertida.** «Tecnología para ti» (`img_tpshop/banner1.png`) se puso en la card banner del
carrusel «Complementa tu equipo» (`675:21199`) del nivel 1, que estaba oculto. Alan aclaró que ese carrusel se ocultó a
propósito porque ya no se va a mostrar, así que se dejó como estaba: oculto, con su imagen original («Protege tu tablet
con estilo»), su título, su degradado y su flecha. La pantalla vuelve a medir 7415 px. La imagen sigue pendiente de
lugar.

En esa prueba, la flecha tapaba el texto de «Tecnología para ti», que es más ancho. Por eso también se ocultó la de
«Top de ventas», y se queda así para que todas las card banners con imagen real se vean iguales.

**Clasificación de las imágenes según la conversación:**

| Grupo | Archivos | Medida | Estado |
|---|---|---|---|
| Banners principales | `principaltecnologia`, `principalteeles_web`, `2teeles_web`, `celulares_web` | 1088 × 364 | Pendiente: el espacio de la pantalla mide 1088 × 458 |
| Categoría | `audio`, `casainteligente`, `computo`, `pantallas`, `telefonia`, `videojuegos` | 268 × 310 | Pendiente: la card mide 268 × 430; además, «Cómputo», «Telefonía» y «Pantallas» no se llaman como en el árbol |
| Tamaños de pantalla | `pantallas 31-` a `pantallas 65+` (6) | 268 × 310 | Pendiente: en el nivel 3 los hijos de Pantallas son chips sin imagen |
| Lifestyle | `banner1` («Tecnología para ti»), `banner2` («Top de ventas») | 382 × 602 | `banner2` aplicada en «Lo más visto» del nivel 1; `banner1` pendiente de lugar |

La imagen de 31 o menos pulgadas muestra una tele con la etiqueta 32", que cae en el rango de 32 a 36.

**Revisión con capturas.** La card de «Top de ventas» se ve completa y su texto se lee sin nada encima.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA`, página «🖍️ UI caos de uso», pantalla `675:19895`: la card banner de «Lo más visto».
  «Complementa tu equipo» quedó igual que estaba.
- También se dejó una nota de prueba de edición (`749:13629`) encima del frame de TV y Video; se puede borrar.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Para sustituir las imágenes de prueba por las reales del Shop, empezando por las que encajan en su espacio sin cambiar la
estructura del CLP.

**Pendiente:**
- Decidir el alto de los banners principales (364 o 458) y dónde van los dos de TV.
- Decidir si las categorías se usan con su medida de 310 y si se piden con los nombres del árbol.
- Decidir si el nivel 3 de Pantallas pasa de chips a tarjetas con imagen.
- Decidir dónde va «Tecnología para ti». Propuesta: la card banner de «También te puede interesar» del nivel 3.
