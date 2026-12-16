# Imágenes reales del Shop en el flujo Experiencias › Deportes › Sportium

**Fecha:** 2026-12-10 18:05
**Tipo:** Diseño
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió vestir las tres pantallas del prototipo con imágenes coherentes con la URL
`totalplayshop.mx/categoria/SF_totalplaymall-servicios-deportes?marca=sportium`. El objetivo era que
el flujo se viera lo más real posible. Para lo que el Shop no tiene, pidió usar el logo y las fotos
de Sportium.

**Cómo se trabajó:**
- **Origen.** Todas las imágenes se bajaron del Shop en vivo el 10 dic 2026 y se subieron al archivo.
  No se generó ninguna.
- **Coherencia.** Cada producto lleva la misma foto en todas las pantallas, como en el Shop. En la
  URL, los productos de Sportium comparten una sola foto, y aquí también.
- **Componentes de librería.** Ninguno se desligó. Solo cambian rellenos y la visibilidad de capas.
- **Limpieza.** Se usó un marco temporal para subir las imágenes que van dentro de instancias. Se
  borró al terminar.

**Hallazgo:** la tienda de Sportium sí está abierta en `/tienda/6412?por=id`. Sin `?por=id` sale
«¡Lo sentimos!». Esa página tiene:
- el logo;
- un carrusel «Promociones de Sportium» con 3 banners de 984 × 552;
- las secciones Inscripciones individuales, Inscripciones grupales, Titulares y Paquetes 2026.

**Experiencias, nivel 1:**
- **Hero.** El Shop no tiene banner para Servicios ni para Experiencias. Va el primer banner de la
  tienda de KidZania, que también sale en Imperdibles y en Tiendas oficiales. Se encendió el
  degradado del propio board («degradado», que estaba oculto) para que se lea «Experiencias».
- **Mini cards.** Las 10 imágenes del bloque «Experiencias que debes vivir» de la home. La de
  Deportes es la de Acuáticos, como en el Shop.
- **Tiendas oficiales.** Las tarjetas de la home de Cinépolis, Cinemex, Bioparque, KidZania y
  Acuario Michin.
- **Productos.** Imperdibles (4), Lo más vendido (5) y Productos destacados (20), con su foto de
  catálogo.

**Deportes, nivel 2:**
- **Productos.** Los 13 de Sportium llevan su foto única. Los 7 de Gotchamanía llevan sus 3 fotos.
- **Tiendas oficiales.** Ni Sportium ni Gotchamanía tienen tarjeta en la home. Cada una lleva el
  primer banner de su tienda.

**Tienda Sportium:**
- **Hero.** Lleva los 3 banners del carrusel, en fila y en su orden: «Invierte en ti», «Inscríbete
  por $1,400» y los pasos de compra. Así caben completos en el alto de 240. El texto «Elige tu
  paquete» quedó oculto, porque ya viene en el tercer banner. El marco del hero ahora recorta su
  contenido.
- **Logo.** El logo real ocupa el marcador del logotipo en la barra de la tienda. El texto
  «Logotipo de Sportium» se ocultó.
- **Productos.** Las 14 tarjetas llevan la foto de Sportium.

**Notas:** las de las tres pantallas dicen de dónde sale cada imagen. En la tienda se corrigieron
la fuente (`?por=id`), el hero y el logo.

## Qué se modificó

Figma «Navegabilidad» (`MWkhxOKC4UyTPqy5XH61sA`), página «🖍️ UI caos de uso», frame «Sportium»
(`1179:32799`):
- **Nivel 1** `1190:13688`: imágenes, degradado `1190:14063` visible, nota `1195:14258` con una
  viñeta nueva (`1212:15176`).
- **Nivel 2** `1193:14011`: imágenes, nota `1195:14271` con una viñeta nueva (`1212:15177`).
- **Tienda** `1203:14805`:
  - imágenes, logo y 3 rectángulos nuevos en el hero (`1210:15176`, `1210:15177`, `1210:15178`);
  - texto del hero `1203:14807` oculto;
  - nota `1205:15413` con una viñeta nueva (`1212:15178`).
- **Sin tocar:** el board `679:27113` y la plantilla de tienda pegada (`1191:14293`).

En el repo:
- `docs/roadmap.md` y `CLAUDE.md`: el prototipo ya lleva imágenes reales.
- `changelog/2026-12-10_17-31_flujo-experiencias-en-navegabilidad.md`: el pendiente de imágenes
  apunta a esta entrada.

## Por qué

Con marcadores grises no se podía juzgar el flujo. Con las fotos y los banners del Shop, el
prototipo enseña lo que el usuario ve de verdad. También muestra dos cosas que vale la pena
revisar:
- En la URL filtrada, los 13 productos de Sportium llevan la misma foto, así que las tarjetas
  solo se distinguen por el nombre.
- Los banners de las tiendas (984 × 552) no encajan en el hero de 1280 × 240 de la plantilla, salvo
  en fila.
