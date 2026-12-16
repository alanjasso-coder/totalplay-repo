# Tienda de Sportium: las 12 mini cards pasan a 195 × 240

**Fecha:** 2026-12-11 11:31
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan volvió a mostrar las mini cards de «Más de 80 clases y talleres» y dijo que no cumplían con el
tamaño que había pedido (el de las tarjetas del nivel 1, su imagen 2). En la entrada de las 11:21 solo
las había igualado entre sí (86.67 px). Ahora (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, tienda
`1203:14805`, fila `1203:14810`):

- Las 12 mini cards miden **195 × 240**, igual que las tarjetas del nivel 1 y las de áreas de la tienda.
  Es el mismo componente `card-category` de la librería, solo cambió su tamaño.
- Con ese ancho caben 6 en la pantalla, así que la fila es un **carrusel de una sola fila**, como los
  de Titulares y Paquetes: de la sexta en adelante queda fuera del marco. A la cabecera «Más de 80 clases
  y talleres» se le añadieron las flechas de carrusel, copiadas de la de Titulares.
- Todo lo que va debajo bajó 98 px, porque la fila pasó de 142 a 240 px. La tienda mide 5904 px de alto.
- Notas de la tienda actualizadas (`1205:15420`).

## Archivos modificados

- Figma Navegabilidad: tienda `1203:14805` (fila `1203:14810`, título `1304:99`, y todo lo que va
  debajo) y notas `1205:15413`.
- `docs/roadmap.md`: estado del prototipo.

## Notas

- **La foto es cuadrada (195 × 195).** El componente bloquea su proporción y no se puede cambiar sin
  tocar la librería, así que la etiqueta va debajo y quedan unos 21 px libres hasta los 240 px de la
  tarjeta, como en la plantilla.
- **Las esquinas siguen en 4 px,** las del componente. Las tarjetas de áreas y las del nivel 1 las
  tienen en 16 px.
- **Se pierde vista:** de las 12 clases, 6 se ven sin deslizar. Antes se veían todas en una fila de 87 px.
- **Verificación:** captura de la fila y de la cabecera. No se usaron créditos de IA. Nada commiteado.

## Por qué

Alan pidió respetar el tamaño de las tarjetas del nivel 1 en toda la tienda, y en la conversación ya
había pedido antes crecer las mini cards del nivel 1 a ese tamaño.
