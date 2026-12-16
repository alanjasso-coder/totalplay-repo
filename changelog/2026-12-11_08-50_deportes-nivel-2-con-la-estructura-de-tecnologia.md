# Experiencias › Deportes · Nivel 2 con la estructura del CLP de Tecnología

**Fecha:** 2026-12-11 08:50
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan señaló que el nivel 2 de Deportes (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, frame
`1193:14011`) no estaba alineado y pidió igualarlo al CLP «Tecnología › Computadoras y tablets»
(`1254:36911`, ya pegado en el mismo frame): texto introductorio y banner con carrusel. Se eligió
la estructura completa. Solo cambian contenido, visibilidad y tamaños de los bloques; ningún
componente de la librería se separó ni se reconstruyó.

| Bloque | Antes | Ahora |
|---|---|---|
| Encabezado | Solo el título | Título e introducción (propuesta) |
| Chips | Gotchamania, centrado, ancho fijo | Sportium y Gotchamania a la izquierda, ancho según el texto, con flechas |
| Imperdibles | Oculto | «Imperdibles en Deportes», 4 productos reales |
| Carrusel | Oculto | «Para empezar a moverte»: tarjeta de apoyo y 3 productos |
| Tiendas oficiales | Igual | Igual |
| Marcas destacadas | Oculto | Logos de Sportium y Gotchamanía |
| Productos destacados | Igual | Igual |

- **Datos:** salen de las 28 publicaciones de Deportes en el Shop. Los 7 productos que no estaban
  en Productos destacados se repartieron entre Imperdibles y el carrusel. Se descartó «Deportes
  Prueba 1», que es de prueba.
- **Sin descuentos:** ningún producto de Deportes trae descuento, precio anterior ni Préstamo.
  Esas líneas van ocultas, igual que en Productos destacados.
- **Imágenes:** las fotos son las del Shop. Los logos de Sportium y Gotchamanía son los del vendedor
  en el Shop, recortados. La tarjeta de apoyo usa la foto de Gotchamanía recortada a la derecha para
  que se lea el logo del parque.
- **Espacio en el frame:** el nivel 2 creció de 3025 a 4221 px. La nota del nivel 2 y el CLP de
  Tecnología bajaron para no solaparse, y el frame «Sportium» pasó a 10065 px de alto.
- La nota del nivel 2 se reescribió con estos cambios.

## Archivos modificados

- Figma Navegabilidad, nivel 2 `1193:14011`: encabezado, chips, tres bloques, nota `1195:14271`.
- Figma Navegabilidad: posición del CLP de Tecnología `1254:36911` y alto del frame `1179:32799`.
- `img_tpshop/experiencias/logo_sportium.png` y `logo_gotchamania.jpg` (nuevos).
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Decisiones que cambié:** la nota anterior decía «sin descripción», «solo Gotchamania» y «centrado
  y sin flechas». Se cambiaron por lo que pidió Alan al igualar la estructura. El chip de Sportium se
  añadió porque el árbol lateral ya lo lista y en Tecnología los chips repiten el árbol.
- **«Últimas piezas a super precios» → «Para empezar a moverte»:** no hay datos de existencias y
  el título original sería urgencia falsa.
- **Texto introductorio:** es propuesta mía a partir de los productos del Shop; falta validarlo.
- **Repetición de fotos:** los 13 productos de Sportium comparten una sola foto en el Shop, así que
  se repite también aquí.
- **Verificación:** capturas del nivel 2 completo, del bloque de Imperdibles y del carrusel. No se
  revisó el prototipo.
- **Créditos de IA:** este cambio no usó créditos de IA de Figma.

## Por qué

El nivel 2 de Deportes se había armado sobre el board de TV y Video y dejaba ocultos los bloques
sin datos, así que se veía vacío y desalineado frente al CLP de Tecnología. Con los productos
reales que sobraban se puede llenar la misma estructura sin inventar descuentos.
