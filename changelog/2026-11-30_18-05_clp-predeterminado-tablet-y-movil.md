# CLP predeterminado de Tecnología: vistas tablet y móvil (niveles 1 a 4)

**Fecha:** 2026-11-30 18:05
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió las vistas tablet y móvil del estado predeterminado del CLP. Se armaron ocho frames en la página «page
designer» del archivo `WyaiH0YVrlOXPQfnQgemSO`, uno por nivel de Tecnología y por formato, debajo de las vistas de
escritorio. Cada uno sale de su vista de escritorio predeterminada (mismos módulos y orden) con la estructura de las
pantallas definitivas de Jess.

| Formato | Y | Nodos (nivel 1, 2, 3, 4) |
|---|---:|---|
| Tablet, 744 px | 15500 | `214:47839`, `214:50841`, `214:53418`, `214:56199` |
| Móvil, 440 px | 24100 | `216:49081`, `216:52076`, `216:54645`, `216:57426` |

**Tablet.** Panel de 158 px con el árbol (filas cortadas con «…») y los filtros, y columna de 506 px. Navbar y pie de
página de la tablet de Jess. Imperdibles muestra 2 productos y la flecha. Los carruseles muestran 2 tarjetas y una
asomada. El grid pasa a 2 columnas con 24 productos y «Ver más» (20 y botón de apoyo en el último nivel).

**Móvil.** Una columna de 392 px y sin panel. En su lugar, la barra de categoría con flecha atrás y 4 pastillas de
filtro sobre el grid (Precio, Marca, Envío y el primer filtro específico: Colores, Memoria en el nivel 2). Navbar y
pie de página del móvil de Jess. Los carruseles se deslizan, sin botones de flecha. Grid de 2 columnas.

Cada frame lleva un encabezado y una nota «qué cambia». El cuadro de supuestos de escritorio (`194:54733`) suma dos
líneas sobre tablet y móvil.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «page designer»: ocho frames nuevos con sus encabezados y notas. Las
  vistas de escritorio, la sección «Caso de uso DESK» y la «Page 1» (Jess) no se tocaron. Los pedazos que se
  tomaron de las pantallas de Jess se copiaron y el contenedor temporal se borró.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Completar el CLP predeterminado en los tres formatos antes de documentarlo para TI.

**Supuestos y pendientes:**
- La imagen de producto del grid móvil mide 162 × 164 px (ancho de la tarjeta menos 26 px): el manual no da medidas
  para móvil.
- En móvil, la cuarta pastilla del nivel 2 es «Memoria» y no «Almacenamiento», para que quepan las cuatro.
- Los textos de la barra de categorías de tablet salen del escritorio y se cortan al borde; falta definir su
  comportamiento en tablet y móvil (Incidencia 1).
- Alan pidió regresar las versiones con medidas del manual a 1460 px y dejar los CLP predeterminados en 1280 px. Se
  hizo así después de armar estas vistas (ver la entrada de las medidas del manual).
