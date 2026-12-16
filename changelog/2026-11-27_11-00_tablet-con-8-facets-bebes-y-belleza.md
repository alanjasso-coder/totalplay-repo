# Tablet con 8 facets (Bebés y Belleza)

**Fecha:** 2026-11-27 11:00
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**Revisión de los boards.** Hay dos secciones nuevas de escritorio en Figma `WyaiH0YVrlOXPQfnQgemSO`:
«Caso de uso DESK 8 facets» (Bebés, `111:29841`) y «Caso de uso DESK 8 facets belleza» (`111:36021`).
Pasaron de 6 a **8 facets por página**. Se agregaron «Descuento» en todas y uno más según la categoría. Las
tablet existentes seguían con 6, así que no tenían los facets nuevos.

| Página | Facets (8) |
|---|---|
| Bebés · nivel 1 | Precio · Marcas · Envío · Edad · **Género** · Colores · Material · **Descuento** |
| Bebés · nivel 2 (Comida y lactancia) | Precio · Marcas · Envío · Etapa · Material · **Libre de BPA** · **Apto para** · **Descuento** |
| Bebés · nivel 3 (Biberones) | Precio · Marcas · Envío · Capacidad · Material · **Flujo de tetina** · **Edad** · **Descuento** |
| Belleza · nivel 1 | Precio · Marcas · Envío · Tipo de piel · **Beneficio** · Público · Características · **Descuento** |
| Belleza · nivel 2 (Maquillaje) | Precio · Marcas · Envío · Tono de piel · Acabado · **Tipo de piel** · **Libre de** · **Descuento** |
| Belleza · nivel 3 (Rostro) | Precio · Marcas · Envío · Tono de piel · Acabado · Cobertura · **Tipo de piel** · **Descuento** |

En negrita, lo que no estaba en la versión de 6.

**Tablet.** Se crearon dos secciones nuevas, debajo de cada board de escritorio, con los 3 niveles de cada
categoría:
- «Caso de uso TABLET 8 facets» (Bebés, `114:33186`): `114:33187`, `114:35060` y `114:36869`.
- «Caso de uso TABLET 8 facets belleza» (`114:38442`): `114:38443`, `114:40298` y `114:42107`.

Cada frame es una copia de la tablet vigente, con el menú lateral reconstruido: los mismos 8 facets, con sus
valores y su «Ver más…», leídos de los frames de escritorio. Las tablet existentes no se tocaron.

**Ajustes en la tablet nueva:**
- **Etiquetas:** ninguna sale del panel de 158 px; se midieron las 6 páginas.
- **Anchos:** la plantilla traía una lista de opciones con ancho fijo de 276 px en los filtros que estaban
  ocultos, así que al activarlos se salían del panel (era Marcas en todas). Se dejó a ancho completo, como en
  la corrección del 26 nov.
- **Un cambio de texto:** «Dermatológicamente probado» pasó a «Probado por dermatólogos» en Características
  de Belleza nivel 1. La palabra mide 156 px y la caja tiene 114 px, así que se habría partido a media
  palabra.
- **Altura:** el menú lateral queda de 2,100 a 2,900 px y sigue siendo más corto que el contenido, así que no
  se movió ningún footer.

## Qué se encontró en los boards de escritorio y no se tocó

- **Bebés nivel 2:** la fila de chips tiene un elemento de más, una fila de 908 px con las etiquetas de Moda
  (Ropa, Zapatos, Bolsas…) pegada dentro. No se ve, porque el contenedor la recorta. Conviene borrarla.
- **Belleza nivel 1:** el bento tiene los nombres largos del Shop («Perfume Para Dama Kenzo Flower
  L'absolute…»), que se cortan. Se corrigieron en las páginas anteriores de escritorio el 27 nov. Y el filtro
  de Características dice «Dermatológicamente probado».
- **Bebés nivel 2:** «Libre de BPA (Sí/No)» y «Material» repiten la información, porque Material ya incluye
  «Plástico libre de BPA».

## Qué se modificó

- Figma: dos secciones nuevas con 6 frames tablet. Los boards de escritorio no se modificaron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió contar los facets de los boards de escritorio y que la tablet los tenga.

**Pendiente:**
- **Móvil:** sigue con 4 píldoras (Precio, Marca, Envío y una propia del nivel). Con 8 facets habría que
  ampliarlas.
- **Realidad del Shop:** de estos facets, solo Marca y Precio existen hoy en el Shop. Envío, Descuento, Género,
  Edad, Etapa, etc. son propuestas que TI tendría que capturar en el catálogo.
