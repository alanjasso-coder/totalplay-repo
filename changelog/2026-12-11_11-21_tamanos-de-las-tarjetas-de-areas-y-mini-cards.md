# Tienda de Sportium: tamaño de las tarjetas de áreas y de las mini cards

**Fecha:** 2026-12-11 11:21
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan mostró tres capturas: las 4 tarjetas de áreas de la tienda, las tarjetas rojas del nivel 1 y las
mini cards de clases. Pidió que las primeras tuvieran el tamaño de las del nivel 1 y que se revisaran
las mini cards. Se midió todo (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, tienda `1203:14805`):

- **Tarjetas de áreas** (Alberca, Gimnasio, Clases, Canchas; fila `1203:14823`): medían 292 × 240 y
  ocupaban todo el ancho. Las del nivel 1 miden 195 × 240 y la plantilla trae 190 × 240. Ahora miden
  195 × 240 y la fila va centrada, como en la plantilla. El título «Entrena a tu manera» se alineó con la
  primera tarjeta.
  - A ese ancho la flecha quedaba cortada: la plantilla fija el bloque de texto en 166 px, más que el
    ancho útil de la tarjeta. Igual que el nivel 1, ahora el bloque de texto ocupa el ancho disponible.
  - Dos subtítulos se acortaron para que quepan en una línea: «Fuerza, Bike y Cross Training» →
    «Fuerza y Cross Training» y «Más de 80 clases y talleres» → «Más de 80 clases». Los otros dos no cambian.
- **Mini cards** (12, fila `1203:14810`; **esta parte la sustituye la entrada de las 11:31**, que las pasa a 195 × 240): medían 85 × 142, 86 × 142 y 87 × 142, igual que las de la
  plantilla, que están redondeadas a mano. Por eso las fotos eran cuadrados de 85 a 87 px y las
  etiquetas quedaban escalonadas hasta 2 px. Ahora las 12 miden 86.67 × 142, el ancho exacto de una
  columna de la rejilla (12 columnas, 16 px de separación), con la foto cuadrada del mismo ancho.
- Notas de la tienda actualizadas (`1205:15419`, `1205:15420`).

## Archivos modificados

- Figma Navegabilidad: tienda `1203:14805` (filas `1203:14823`, `1203:14810`, título `1304:90`) y
  notas `1205:15413`.
- `docs/roadmap.md`: estado del prototipo.

## Notas

- **195 o 190:** se usó 195 × 240 para que sea idéntico a tu imagen 2. La plantilla trae 190, que son
  exactamente dos columnas de la rejilla; si prefieres eso, es un cambio de 5 px.
- **Otra diferencia con la plantilla, sin cambiar:** el mosaico «Más que un gimnasio» tiene filas de
  240 px y la plantilla las trae de 288 px.
- **Verificación:** capturas de la fila de áreas, del título y de la fila de mini cards. No se usaron
  créditos de IA. Nada commiteado.

## Por qué

Alan pidió respetar el tamaño de las tarjetas del nivel 1 y de la plantilla. Con el mismo tamaño en
las dos pantallas, la tienda y el nivel 1 se leen como parte del mismo sistema.
