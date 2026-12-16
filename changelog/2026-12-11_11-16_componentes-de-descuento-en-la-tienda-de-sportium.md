# Tienda de Sportium: componentes que comunican el descuento

**Fecha:** 2026-12-11 11:16
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió implementar los componentes que comunican el descuento. Antes los había quitado porque
Sportium no tiene descuentos con porcentaje ni precio anterior. Lo que sí tiene el Shop es una
promoción por producto («Paga 10 meses de servicio y recibe 2 meses sin costo»; en anualidades, «paga 9 y
recibe 3»), con vigencia al 31 de diciembre de 2026. Con ese dato real se activaron los dos
componentes de descuento de la plantilla (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, tienda `1203:14805`):

- **Etiqueta de promoción de la librería** en las `product-card` visibles de Titulares, Paquetes
  (11 tarjetas) y en el bloque «tarjeta grande + cuadrícula» (5 marcos, con el componente `label` de la
  plantilla). Dice «2 meses sin costo» o «3 meses sin costo», según el nombre de cada producto en el
  Shop. Las dos tarjetas de inscripción no la llevan: el Shop no les marca promoción. El espacio de
  precio anterior sigue apagado.
- **Bloque «Promociones vigentes hasta el 31 de diciembre»** (`1203:15168`, estaba oculto): las 8
  tarjetas de descuento de la plantilla, con la cabecera amarilla de la plantilla (clonada, sin las
  flechas de carrusel porque caben las 8). Hay una tarjeta por cada familia de plan del Shop:
  - Anualidad «a», «b» y Desierto/Premium: «3 meses sin costo».
  - Fin de semana «a» y «b»: «2 meses sin costo».
  - Mayor 65 años «a», «b» y Desierto/Premium: «2 meses sin costo».
  - Va después de «Más planes para elegir» y antes del bloque de clubes, que bajó. La tienda mide
    5806 px de alto.
- **Imágenes:** 8 nuevas generadas con IA, una por tarjeta, guardadas en
  `img_tpshop/experiencias/deportes/tienda/promo_*.png`. La tienda suma 34 imágenes generadas.
- Notas de la tienda actualizadas (orden de la plantilla, tarjetas, bloque nuevo, conteo de imágenes).

## Archivos modificados

- Figma Navegabilidad: tienda `1203:14805` (11 + 5 etiquetas, bloque `1203:15168` con cabecera y 8 tarjetas)
  y notas `1205:15413`.
- `img_tpshop/experiencias/deportes/tienda/promo_*.png` (8) y su `README.md`.
- `docs/roadmap.md`: estado del prototipo.

## Notas

- **Se usaron créditos de IA de Figma:** 8 imágenes.
- **No hay porcentajes ni precio anterior.** El Shop no trae precio de lista ni un porcentaje de
  descuento. Calcular uno a partir de los meses gratis sería inventar el dato. Si Sportium entrega el
  precio de lista, el espacio de precio anterior de la tarjeta ya existe y solo hay que encenderlo.
- **El subtítulo de dos tarjetas está abreviado** («Desierto/Premium» en vez de «Desierto y Premium
  Plus») para que quepa en una línea de la tarjeta de librería, que no se tocó.
- **La vigencia** («hasta el 31 de diciembre») sale de las especificaciones de la ficha del Shop del 11 dic.
  Si cambia, hay que actualizar la cabecera.
- **Verificación:** capturas del carrusel de Titulares, del bloque «tarjeta grande + cuadrícula» y del
  bloque nuevo. Inventario de imágenes de la tienda: 53 distintas, ninguna repetida, ninguna del
  nivel 1. No se navegó el prototipo (no hay ligas). Nada commiteado.

## Por qué

Alan pidió comunicar el descuento con los componentes que ya trae la plantilla. Se usó solo lo que el
Shop dice de cada producto, para que la tienda del prototipo no prometa algo que el portal no muestra.
