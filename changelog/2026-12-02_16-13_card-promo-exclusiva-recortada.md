# Card «Promo exclusiva» recortada en el carrusel «Complementa tu equipo» (escritorio 1280)

**Fecha:** 2026-12-02 16:13
**Tipo:** Corrección
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan vio que la card super promo «Mica de cristal templado» no se veía bien: no aparecía la franja «Promo exclusiva»,
faltaba el borde inferior y la card era más ancha que las demás.

**Causa.** La franja de la promo sobresale 35 px por encima de la card. El carrusel recortaba su contenido
(`clipsContent`), así que la franja quedaba oculta. Además, la card medía 230 × 413 y sus vecinas 214 × 397, por eso el
carrusel también le cortaba los últimos 16 px de abajo.

**Corrección.** Se aplicó en las dos copias que tenían el problema:

| Frame | Card | Carrusel |
|---|---|---|
| CLP [Tecnología-Nivel_1] de «Caso de uso DESK» | `133:55266` | `133:55228` |
| CLP [Tecnología-Nivel_1] (1280) | `138:63147` | `138:63109` |

- La card queda a 214 × 397, como sus vecinas. La imagen pasa a 212 × 212 y el botón + queda a 8 px del borde.
- El carrusel ya no recorta. El módulo que lo contiene mide lo mismo (908 px) y sigue recortando, así que las tarjetas
  que se ven al desplazar siguen ocultas. La franja queda a 5 px bajo el título del módulo, igual que en la rejilla de
  productos destacados.

Se revisaron las demás cards super promo de la página. En el resto la franja ya se veía completa y la card medía lo
mismo que sus vecinas: rejillas de Computadoras y tablets, versiones con medidas del manual, CLP predeterminado (donde
la franja está oculta) y las rutas de TV y Video.

**Revisión con capturas.** En los dos carruseles se ven completos la franja, el borde degradado y la base de la card.
La cuarta card («Base ajustable para laptop») ya no se corta.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «page designer»: las dos cards y sus carruseles de la tabla.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

La card de la promo es la que más debe destacar en el carrusel, y era justo la que se veía rota.

**Pendiente:**
- En la versión con medidas del manual (`140:43366`), la card promo de este mismo carrusel mide 230 de ancho y sus
  vecinas 214. No se corta, pero sobresale 16 px. Queda por decidir si se iguala.
