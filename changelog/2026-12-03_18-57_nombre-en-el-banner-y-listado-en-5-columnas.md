# Nombre de la categoría en el banner del nivel 1 y listado en 5 columnas

**Fecha:** 2026-12-03 18:57
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió seguir con lo que faltaba del bloque 2 del doc «Inconsistencias · CLP»: las dos correcciones que se dejaron
pendientes en `2026-12-03_18-47_correcciones-del-doc-de-inconsistencias-en-nuestros-clp.md`.

**1. Nombre de la categoría dentro del banner principal del nivel 1.**
- **Regla del doc:** en el nivel 1, el nombre de la categoría va dentro del banner principal, sin encabezado aparte.
- **Qué pasaba:** nuestros CLP no tenían encabezado aparte, pero «Tecnología» no aparecía en ningún lado. El mensaje del
  banner estaba oculto porque la imagen de Tavi trae su propio texto: «Tu mundo, más conectado».
- **Qué se agregó:** una capa de texto «nombre-categoria» con «Tecnología» arriba del texto de la imagen, alineada a su
  izquierda. Va en Montserrat SemiBold blanca, de 24 px en el manual y 20 px en nuestras medidas.
- **Dónde:** en los banners del nivel 1 de las dos versiones: `851:13397` en `675:20267` y `851:13398` en `679:27486`.
- **Lo ideal:** que el banner definitivo de Tavi ya traiga el nombre. Entonces la capa se quita.

**2. Listado de productos en 5 columnas (solo en el CLP del manual).**
- **Regla del doc:** el listado va en 5 columnas en desktop, como en Tecnología. En el board de referencia de
  Computadoras y tablets (1440) son 5 tarjetas de unos 203 px. Ese board solo se leyó: no se tocó.
- **Qué se cambió:** en los niveles 1 a 4 del manual, el listado pasó de 4 a 5 columnas. Las tarjetas miden 204.8 px y el
  espacio entre ellas se queda en 16.
  - **Niveles 1 y 2 (20 productos):** quedan 4 filas completas. Se borró la fila que quedó vacía (`675:21073` y
    `675:15822`).
  - **Niveles 3 y 4 (16 productos):** quedan 3 filas de 5 y una de 1. Es el caso «Número que no completa el row» de los
    casos de uso. Se dejaron los 16 productos para que coincidan con «1 a 16 de 22 resultados» del nivel 4.
- **Card «Promo exclusiva»:** se volvió a alinear con sus vecinas (`675:20647`, `675:15396`, `675:16640`, `675:18006`).
  La franja sigue de 36 px.
- **Altos de pantalla:**

  | Nivel | Antes | Después | Por qué |
  |---|---|---|---|
  | 1 | 7447 | 7078 | Tiene una fila menos |
  | 2 | 4763 | 4313 | Tiene una fila menos y el listado ahora se ajusta a su contenido |
  | 3 | 3312 | 3330 | La primera fila crece 18 px |
  | 4 | 3194 | 3212 | La primera fila crece 18 px |

- **Nuestras medidas sigue en 4 columnas.** El caso de uso del manager para esa medida (einstein-grid «Máximo», columna de
  908) usa 4 tarjetas de 215. El doc pide 5 columnas en desktop de 1440, y nuestras medidas es de 1280.

Las tres secciones de referencia no se tocaron.

**Revisión con capturas.** Se revisaron los banners del nivel 1 de las dos versiones y los listados de los niveles 2 y 3
del manual.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso»:
  - **Banners del nivel 1:** `675:20267` y `679:27486`.
  - **Listados del manual:** `675:20634`, `675:15383`, `675:16627` y `675:17993`.

## Por qué

Para cerrar en nuestros CLP los puntos del bloque 2 del doc que les aplican.

**Pendiente:**
- Decidir si los niveles 3 y 4 se completan a 20 productos o se quedan con la última fila de 1.
- Que Tavi entregue el banner del nivel 1 con «Tecnología» incluido.
- Confirmar con el manager del design system cuántas columnas lleva el listado en nuestras medidas.
