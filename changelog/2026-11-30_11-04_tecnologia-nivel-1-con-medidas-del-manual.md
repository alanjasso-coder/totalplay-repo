# Tecnología nivel 1 con las medidas del manual (escritorio)

**Fecha:** 2026-11-30 11:04
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pegó en la página «page designer» de su archivo `WyaiH0YVrlOXPQfnQgemSO` la sección «Caso de uso DESK»
de Tecnología (niveles 1 a 4, copiada de Navegabilidad). Sobre una **copia** del nivel 1 se aplicaron las
medidas de imagen del «Manual PD CLP». El árbol y la arquitectura no cambian; solo los espacios de imagen.

| Módulo | Medida del manual (px) | Antes (px) |
|---|---|---|
| Hero banner | 1088 × 458 (se muestra a 908 × 382) | 908 × 240 |
| Tarjetas promocionales | 268 × 430 | 195 × 240 |
| Subcategorías, tipo card | imagen 128 × 110 | 87 × 87 |
| Einstein (producto) | 188 × 190 | 212 a 215 |
| Einstein (tarjeta banner) | 190 × 301 de archivo (se muestra a 214 × 387–389) | 214 × 397 |
| Tiendas oficiales | 385 × 209 | 257 × 160 |
| Marcas destacadas | 191 × 90 | 176 × 100 |

Imperdibles del buen mes queda como estaba, porque el manual no lo cubre. Cada módulo lleva un rótulo a la
derecha con su componente de Page Designer y su medida, con la misma numeración que la hoja de medidas.

**Cambios de diseño que salen de aplicar las medidas:**
- Las tarjetas de producto bajan unos 40 px de alto, porque la imagen pasa de 212 a 190 px.
- La tarjeta banner de 190 × 301 queda unos 55 px más baja que las tarjetas completas.
- Las imágenes de producto quedan centradas, con margen blanco, como en el manual.

**Corrección de las cards «Promo exclusiva»** (productos destacados y Complementa tu equipo): al achicar la imagen
a 188 × 190 px, la imagen dejó ver el degradado a los lados y el cuerpo de la card se encogió, dejando degradado
vacío abajo. Se devolvió el cuerpo al alto de la fila, se puso un panel blanco detrás de la imagen y la
información vuelve a llenar el resto, como en el original.

**Sombras e imágenes cortadas (revisión a detalle).**
- **Sombras:** en el diseño original, las filas de tarjetas y los módulos recortaban las sombras arriba y abajo
  (unos 60 casos) y escondían el encabezado «Promo exclusiva» de Complementa tu equipo. Ya venía así. En la copia,
  las filas dejan de recortar y los módulos tienen 16 px de aire arriba y abajo. La separación entre módulos sigue
  en 40 px. Queda un recorte de hasta 12 px de sombra en el borde izquierdo de la primera tarjeta, porque el
  módulo recorta el carrusel a los 908 px para que se vea la siguiente tarjeta asomada.
- **Imágenes:** con las proporciones nuevas, las imágenes de relleno (hechas para las medidas anteriores) se
  recortan más: hero 25 % (antes 37 %), tarjetas promocionales 23 % (antes 1 %), tiendas 19 % (7 %), marcas 16 %
  (2 %), subcategorías 14 % (0 %) y tarjeta banner 12 % (4 %). Las imágenes de producto, 1 %.

**Imágenes regeneradas con las proporciones nuevas.** Se generaron 14 imágenes con el generador de Figma (consumen
créditos de IA del archivo): hero (1), tarjetas promocionales (4 visibles), subcategorías (3), tarjetas banner (3) y
tiendas oficiales (3). Las tarjetas y tiendas que quedan fuera del recorte de 908 px no se regeneraron. El recorte
bajó a entre 2 % y 7 % en todas. Los logos de marcas no se regeneran. Las imágenes viven en el archivo de Figma; la
descarga a resolución completa solo está disponible 7 días.

**Encabezado «Promo exclusiva».** Se dejó como una banda fija de 40 px, centrada, sin recorte, para que el texto no
se corte.

**Segunda revisión contra el manual (cards, banner, borde y logos).**
- **Banner de los carruseles:** el manual da 190 × 301 px como tamaño del archivo, pero en todos sus ejemplos el
  banner mide lo mismo que una tarjeta. Pasó de 190 × 301 a 214 px de ancho y el alto de la fila.
- **Tarjetas que parecían cortadas:** la tarjeta no tenía fondo propio (su forma la daban la imagen y el bloque
  de texto). Al angostar la imagen, la tarjeta quedó con la parte de arriba más angosta. Ahora la tarjeta tiene
  fondo blanco, la imagen de 188 × 190 px va con el mismo margen arriba y a los lados (13 px), como en el esquema
  del manual, y el texto se alinea con la imagen.
- **Borde de «Promo exclusiva»:** el borde degradado estaba en el marco del cuerpo y dibujaba una esquina redonda
  debajo del encabezado. Ahora rodea toda la tarjeta, con el encabezado incluido, como la tarjeta «Precio
  especial» del manual.
- **Marcas:** tarjeta blanca de 191 × 90 px y logotipo centrado en el área útil de 159 × 58 px. Dos logos de
  relleno (Volta y nexo) traen un fondo de color en la imagen.

**Hoja de medidas: medida de archivo y ubicación en la versión.** Alan preguntó si el hero de 908 × 382 px es
correcto frente a los 1088 × 458 del manual, y dónde está el banner de 190 × 301 en el tablero.
- **Hero:** 908 × 382 tiene la misma proporción que 1088 × 458 (2.38 : 1). 1088 × 458 es el tamaño del archivo;
  en el tablero la columna mide 908 px y la imagen se escala. En preprod, a 1440 px de ancho, la columna mide unos
  1034 px, así que el banner también se escala ahí.
- **Banner de los carruseles:** es la primera tarjeta (patrocinada) de Lo más visto, Complementa tu equipo y Volver
  a comprar, a 214 × 387–389 px.
- Cada fila de la hoja (`136:42100`) lleva ahora «En la versión (página de la derecha)» y «Dónde está», y los pies
  de los dibujos dicen «(archivo)» donde la medida es del archivo.

**Zona segura del banner de los carruseles.** El lugar del banner en el tablero (214 × 387–389 px, como en el
ejemplo de la página 5 del manual) es más angosto en proporción que el archivo de 190 × 301 px (0.55 contra 0.63).
Al llenar la tarjeta, el archivo pierde unos 12 px por lado (unos 16 px en pantalla). Se eligió dejar el banner del
tamaño de la tarjeta y marcar la zona segura:
- **En los tres banners:** un recuadro punteado blanco con la etiqueta «Zona segura», a 16 px de los bordes y hasta
  8 px antes del título. Los 16 px son la misma seguridad que el manual da a las tarjetas Einstein.
- **En el archivo de 190 × 301 px:** lo importante va dentro de 140 × 241 px (25 px a los lados, 13 px arriba y
  47 px abajo). La fila 6 de la hoja lo dibuja y lo explica en «Zona segura del archivo».
- Queda por confirmar con Nalle si el banner va del tamaño de la tarjeta o a 190 × 301, porque el texto y el dibujo
  del manual no coinciden.

**Capturas del manual junto a cada componente.** A la derecha de cada rótulo de la versión hay una tarjeta «En el
manual · …» (capas «manual · <módulo>») con los recortes del PDF que le tocan, la página de donde salen y qué
muestran. Las medidas se ven en rojo, como en el manual:
- Hero: página 2. Tarjetas promocionales: página 3. Subcategorías: página 4, tipo card (la de esta versión) y
  tipo label.
- Lo más visto: esquema de tarjetas completas con banner y las medidas 188 × 190 y 190 × 301 (página 5).
- Tiendas oficiales y Marcas destacadas: página 10.
- Productos destacados: las dos vistas de tarjeta (página 4), tarjetas completas sin banner (página 5), ejemplos
  reales (página 8) y la vista simple (página 6).
- Complementa tu equipo y Volver a comprar: ejemplos reales con banner (páginas 7 y 9), donde el banner mide lo
  mismo que una tarjeta.
- Imperdibles no lleva tarjeta, porque el manual no lo cubre. No se incluyeron la página 1 ni las capturas de
  configuración de Business Manager.
- Las tarjetas se alinean con su rótulo. Subcategorías y Productos destacados quedan 72 y 90 px más abajo para no
  encimarse con la tarjeta anterior.
- Un primer acomodo en un frame aparte debajo de la hoja de medidas se quitó al pasar las capturas aquí.

**Hero y banner con las medidas exactas del manual.** Alan pidió respetar las medidas tal cual.
- **Hero: 1088 × 458 px.** En una página de 1280 px la columna principal medía 908 px y no cabía. La versión
  pasa a 1460 px de ancho, con columna principal de 1088 px. El panel de filtros sigue en 292 px. Las capas del
  hero (degradado, aro, mensaje y puntos) se reacomodaron al nuevo tamaño, sin cambiar el tamaño del texto.
- **Banner de los carruseles: 190 × 301 px.** Queda arriba en la fila, más bajo y más angosto que las tarjetas
  (214 × 387–389). El título, la etiqueta «Patrocinado» y la zona segura (158 × 225 px; en Volver a comprar, 207 de
  alto porque el título ocupa tres líneas) se reacomodaron. El archivo ya no se recorta.
- **Efectos de la columna más ancha:** los carruseles muestran una tarjeta más. Las tarjetas de Productos
  destacados pasan de 215 a 260 px (siguen 4 por fila); la imagen de 188 × 190 px va centrada y el texto se alinea
  con ella. Las tarjetas de Imperdibles se estiran y el módulo crece 45 px. El pie de página se ajustó al ancho.
- Rótulos y tarjetas «En el manual» se movieron 180 px a la derecha y se realinearon con sus módulos.
- Se actualizaron los textos de los rótulos, las tarjetas del manual, el encabezado de la versión y las filas
  1, 5 y 6 de la hoja (dibujo de la zona segura incluido).
**Niveles 2, 3 y 4 con la misma lógica.** Debajo de la versión del nivel 1 (y = 4210) hay una copia de cada nivel
de la sección «Caso de uso DESK» (que sigue sin cambios), con las reglas del nivel 1: página de 1460 px, columna
principal de 1088 px, encabezado, rótulos y tarjetas «En el manual» clonados del nivel 1.
- Nivel 2 (Computadoras y tablets) `180:45066`, nivel 3 (Accesorios) `183:46237`, nivel 4 (Mouse, teclados y
  webcams) `183:48706`.
- **Carruseles Einstein** (Últimas piezas, Lo más visto, Complementa tu escritorio, También te puede interesar):
  banner de 190 × 301 px con zona segura; tarjetas blancas con imagen de 188 × 190 px y 13 px de margen.
- **Productos destacados:** 4 por fila a 260 px, imagen de 188 × 190 px centrada, y la tarjeta «Promo exclusiva»
  con el borde degradado completo, como en el nivel 1.
- **Tiendas oficiales** 385 × 209 px y **Marcas destacadas** 191 × 90 px con logotipo en 159 × 58 px (nivel 2).
- **Chips de subcategorías** (niveles 2 y 3): se tomaron como el carrusel tipo label del manual. Cada chip mide
  245 × 58 px con texto de 211 × 24 px; los nombres largos se cortan con «…» («Accesorios de cómputo y ta…»).
  Es una interpretación: confirmar con Nalle.
- Imperdibles (nivel 2) se estira con la columna, igual que en el nivel 1.
- En los niveles 3 y 4, las tarjetas de producto eran instancias de componente y se desvincularon (20 por nivel)
  para poder cambiar el espacio de la imagen. El encabezado de cada versión lo dice.

**Ancho de 1280 px, igual que DESK (cambio posterior, revertido más abajo).** Alan pidió que las páginas midan lo mismo que la sección
«Caso de uso DESK», aunque esa página no respeta el hero del manual. Las cuatro versiones con medidas pasaron de
1460 px (columna de 1088 px) a 1280 px (columna de 908 px), y esto reemplaza lo dicho arriba sobre el ancho de 1460.
- **Hero:** el archivo sigue siendo de 1088 × 458 px, pero en la página se ve a 908 × 382 px, con la misma
  proporción. Es lo único que deja de verse a la medida exacta del manual.
- **Tarjetas de producto del grid:** pasan de 260 a 215 px, con la imagen de 188 × 190 px y 13 px de margen.
- Los banners de los carruseles (190 × 301 px), las tarjetas promocionales (268 × 430 px), las tiendas (385 × 209 px),
  los chips (245 × 58 px) y las marcas (191 × 90 px) conservan su medida. Se ven menos tarjetas por fila.
- Se ajustaron el pie de página, la flecha de Imperdibles, los encabezados, los rótulos, las tarjetas «En el manual» y
  los textos de la hoja de medidas (filas 1 y 5).

**Regreso a 1460 px.** Alan pidió después volver a la medida grande en estas cuatro versiones y dejar en 1280 px solo
los CLP predeterminados (escritorio, tablet y móvil). Lo descrito en el párrafo anterior sobre 1280 px quedó sin efecto:
las versiones con medidas del manual vuelven a medir 1460 px, con la columna principal de 1088 px, el hero a su medida
exacta de 1088 × 458 px, las tarjetas del grid de 260 px y los textos de la hoja de medidas, los rótulos y los
encabezados como antes del cambio.

- **Contradicción del manual que sigue abierta:** en sus propios ejemplos, el hero se ve a 3.8 : 1 (página 2) y el
  banner mide lo mismo que una tarjeta, a 0.54 : 1 (páginas 5 a 9). Hay que confirmar con Nalle o TI si las medidas
  del manual son las del archivo o las de pantalla.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «page designer»: frame `140:42100` (la versión), rótulos, encabezado y
  hoja de medidas `136:42100` y tarjetas «manual · <módulo>» con las capturas del manual.
  La sección `133:53999` (copia pegada) y Navegabilidad no se tocaron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Nalle necesita una versión de Tecnología nivel 1 con las medidas reales para vestirla en Page Designer.

**Pendiente:**
- **Tablet y móvil:** no se pegaron y el manual no da medidas para ellos.
- **Niveles 2 a 4:** comparten componentes, pero no se tocaron.
- **Preguntas para Nalle:** texto del hero (dentro de la imagen o superpuesto), altura de la tarjeta banner,
  componente de Imperdibles, densidad y formato de las imágenes.
