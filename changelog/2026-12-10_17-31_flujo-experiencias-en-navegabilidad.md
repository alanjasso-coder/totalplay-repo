# Flujo Experiencias › Deportes › Sportium rehecho sobre el board de Navegabilidad

**Fecha:** 2026-12-10 17:31
**Tipo:** Diseño
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió rehacer el flujo de la entrada `2026-12-10_16-53` sobre el board «CLP
[Tecnología-Nivel_1-4-TV y Video] · medidas PD_TPGO» (`679:27113`) de Navegabilidad. Primero se
analizó el board a fondo: qué es de librería y qué es local, sus reglas y sus fallos. Luego se
construyó dentro del frame vacío «Sportium» que Alan indicó, debajo del board. Para la tienda,
Alan pegó en ese mismo frame la plantilla «Store page [look_and_feel] DESK».

**Alcance (sin cambios):**
- Experiencias nivel 1 › Deportes nivel 2 › tienda Sportium. Termina en la tienda.
- Solo escritorio, a 1280.
- Sportium solo se lee en su tienda, nunca en el nivel 1.

**Cómo se trabajó:**
- **Copias.** Cada pantalla es una copia de la original, y ninguna original se tocó: los niveles 1 y
  2 del board y la plantilla de tienda que pegó Alan.
- **Componentes de librería.** Ninguno se desligó ni se rehízo. Solo cambian textos, propiedades,
  variantes y rellenos. Donde faltaban piezas se copió una instancia existente.
- **Datos.** Todo sale del Shop en vivo, consultado el 10 dic 2026: el nivel 1 de Servicios,
  Deportes y la home.
- **Bloques sin datos.** Se ocultan, no se borran, según las reglas del frame `545:21185`.
- **Imágenes.** Son marcadores grises.

**Pantallas:**
- **Experiencias, nivel 1** (sobre el nivel 1 del board):
  - Hero con «Experiencias» dentro y sin indicadores.
  - Las 10 subcategorías en pestañas, árbol y mini cards de librería; las mini cards van en dos
    filas de 5.
  - Filtros Marcas, Sucursal y Piezas.
  - «Imperdibles en Experiencias»: 3 de Cuicuilco con 25% OFF y Nacho Cano con 2x1.
  - «Lo más vendido», Tiendas oficiales (Cinépolis, Cinemex, Bioparque, Kidzania, Acuario Michin) y
    20 productos destacados con su precio de lista.
- **Deportes, nivel 2** (sobre el nivel 2 del board):
  - Título «Deportes» sin descripción.
  - Botón de categoría «Gotchamania», centrado.
  - Filtros Marcas (Sportium, Gotchamanía) y Sucursal (8 y «Ver más sucursales»).
  - Tiendas oficiales Sportium y Gotchamanía.
  - 20 de los 27 productos reales.
- **Tienda Sportium** (sobre la plantilla que pegó Alan):
  - Migas Inicio › Sportium.
  - Hero en gris con el texto de la ficha de producto: «Elige tu paquete» y «Realiza el pago de la
    inscripción + paquete».
  - Barra de la tienda con el logotipo como marcador, las 4 secciones como pestañas y «Buscar en
    Sportium».
  - Carruseles «Inscripciones 2026» (2), «Titulares 2026» (6 de 8) y «Paquetes 2026» (6 de 8), con
    tarjetas de librería en su variante basic.

**Ajustes a lo que traían el board y la plantilla, para revisar:**
- **Mini cards del nivel 1.** La fila pasó a dos renglones de 5, centrados, para que se lean los
  nombres.
- **Títulos.** «Lo más visto» pasó a «Lo más vendido», como en el Shop, e «Imperdibles del buen
  mes» a «Imperdibles en Experiencias».
- **Tarjetas de tienda del nivel 2.** En el board no mostraban la etiqueta con el nombre. Se
  restablecieron al componente de librería.
- **Pestañas que quedaban «activas».** Tecnología en la barra principal y la segunda pestaña de la
  tienda conservaban el color y el grosor del estado activo. Se igualaron a sus hermanas, porque
  Experiencias no está en la barra principal y la portada de la tienda no tiene sección activa.
- **Tienda:**
  - El texto del hero estaba detrás del banner y se puso al frente.
  - Las pestañas van sin «2026» para que quepa el buscador.
  - Las inscripciones individual y grupal son dos secciones en el Shop y aquí van en un solo
    carrusel.
  - Las tarjetas special y sponsored de la plantilla pasaron a basic: Sportium no tiene promociones
    ni patrocinios.
- **Alto de las tarjetas de producto.** Las tarjetas locales del board se ajustan a su contenido.
  Las de librería de la tienda miden 206 × 306, como el resto de la plantilla.

**Datos que cambiaron durante el día:**
- Papalote ya no tiene 20% OFF.
- Deportes tiene 27 productos reales y uno de prueba.
- La tienda 6412 sale como cerrada desde la tarde. Sus secciones son las que mostraba en la mañana,
  y los productos y precios salen de la categoría Deportes.

**Pendiente:**
- **Ligas del prototipo.** No se pudieron poner. Figma solo acepta como destino un frame que esté
  directo en la página o en una sección, y «Sportium» es un frame. Falta que Alan decida si se
  convierte en sección.
- Las imágenes. Resuelto el mismo día: ver `2026-12-10_18-05_imagenes-reales-flujo-sportium.md`.
- Un componente para el filtro de precio (mínimo y máximo), que el board no trae.
- «Ver todos los resultados»: el nivel 1 tiene 598 productos y el board no lo trae.

## Qué se modificó

- Figma «Navegabilidad» (`MWkhxOKC4UyTPqy5XH61sA`), página «🖍️ UI caos de uso» (`440:67318`), frame
  «Sportium» (`1179:32799`):
  - copias nuevas: nivel 1 `1190:13688`, nivel 2 `1193:14011` y tienda `1203:14805`;
  - una nota debajo de cada una: `1195:14258`, `1195:14271` y `1205:15413`;
  - sin tocar: el board `679:27113` y la plantilla de tienda pegada (`1191:14293`).
- `changelog/2026-12-10_16-53_flujo-experiencias-sobre-plantillas.md`: nota de que se rehízo aquí.
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Por qué

El board de Navegabilidad tiene las medidas de Page Designer (columna de 908 y cuadrícula de 4) y
es la base que el equipo usa para las páginas de categoría. Alan pidió que Experiencias saliera de
ahí, con lo ya acordado y respetando todos los componentes de la librería, para poder llevarlo a TI
sin rehacerlo.
