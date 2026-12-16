# Video principal v2

**Fecha:** 2026-11-12 17:27
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se armó la v2 del video principal de 60 s, con una sola protagonista. Descubre el Shop de noche en el
auto, compra desde su celular y lo disfruta en casa con su familia.

**Cómo se hizo:**
- **El corte sigue la música de Vids.** El clic en «Comprar ahora» cae en la pausa (40.3 s), la
  familia entra con el clímax (42.5 s) y el logo con el golpe final (52 s).
- **Pantallas:** son las del Figma de Navidad, exportadas a 2x.
- **Valor para las marcas:** la home enseña cinco espacios señalados: «Espacio para marcas»,
  «Espacios patrocinados», «Tiendas oficiales y marcas», «Servicios» y «Entrega en 45 min».
- **Escena 02:** ahora enseña los tres modelos de Anabel: entrega en minutos, catálogo de marcas y
  servicios.
- **La compra:** se busca «pantallas», el producto patrocinado aparece primero y se compra desde su
  ficha.
- **Personas:** generadas en Flow (Veo 3.1 Quality). Del clip de la familia se usa solo la parte sin
  el fallo de la niña que cambia de lugar.

**Correcciones tras la revisión de Alan:**
- **Pausa a los 0:50:** se quitó. El clip de la familia ahora corre en cámara lenta continua hasta el
  logo; antes se congelaba casi 3 s.
- **Mano de más:** se quitó. Del clip del auto solo se usa la parte en la que las manos están bien
  (hasta el segundo 4.3), y el acercamiento al celular es un zoom digital.
- **Tartamudeo:** se corrigió un error de redondeo que repetía un fotograma de cada cuatro en clips y
  fondos.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v2-60s.mp4`, `escenas-v2.jpg` y `musica-60s.m4a`: **nuevos**;
  - `clips-ia/`: clips, imágenes y música de Vids, **nuevos**;
  - `prompts-flow-personas.md`: **nuevo**;
  - `fuente/video.html`, `fuente/render-video.mjs` y las capas del Figma en `fuente/assets/`;
  - `README.md`: la sección v2, cómo se rehace y lo pendiente.

## Por qué

Alan pidió un video lo más real posible, con efecto wow y presencia humana, para el objetivo que
planteó Anabel: que los directores comerciales entiendan qué encuentra un cliente y qué ganan las
marcas, y que salgan orgullosos de que esto exista en Totalplay.
