# Tienda de Sportium: la media card de la plantilla sustituye al panel de Inscripciones

**Fecha:** 2026-12-11 10:58
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan preguntó si el acomodo de «Inscripciones 2026» (dos tarjetas y un panel rojo ancho en la misma
fila) existía en el layout. No existe: la plantilla trae filas de tarjetas de 206 px, con a lo mucho
una media card de 206 px al inicio, y el panel lo había agregado yo para llenar el espacio. Se
reemplazó (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, tienda `1203:14805`, fila `1203:15758`):

- **Media card de la plantilla** (`1203:15759`, «media wrapper», estaba oculta): ahora se ve, mide 206 × 306
  como las tarjetas, con radio 16, imagen nueva y el degradado rojo de abajo oscuro del nivel 1.
  Título «Inscripción + paquete» y flecha blanca. Se ocultó su marcador «imagen ó video».
- **Imagen nueva:** regalo navideño con una caja roja con listón dorado, toalla, botella, cronómetro y
  tenis, en el mismo estilo (bokeh rojo, estela dorada, piso brillante, tercio inferior oscuro).
- **Panel ancho «Cómo funciona el pago»** (`1310:7`): oculto, no borrado, por si se quiere recuperar.
- Notas de la tienda actualizadas (`1212:15178`, `1205:15424`).

## Archivos modificados

- Figma Navegabilidad: tienda `1203:14805` (fila de Inscripciones y notas `1205:15413`).
- `img_tpshop/experiencias/deportes/tienda/media_inscripcion-mas-paquete.png` y su `README.md`.
- `docs/roadmap.md`: estado del prototipo.

## Notas

- **Se usaron créditos de IA de Figma:** 1 imagen. La tienda suma 26 generadas.
- **Las condiciones de pago ya no están a la vista.** Quedan en las notas y, en parte, en los 3 pasos
  del banner «Inscríbete por $1,400». Si se quiere mostrarlas, tendrían que ir en un bloque que la
  plantilla ya tenga (por ejemplo el texto del hero).
- **Verificación:** capturas de la fila antes y después de poner la flecha blanca. Nada commiteado.

## Por qué

Alan pidió respetar el layout de la plantilla. Un panel ancho junto a las tarjetas no estaba en él y no
caía en la rejilla de 12 columnas; la media card sí es un elemento de la plantilla en ese lugar.
