# Insumos y plan del video corto de fin de año (40 s)

**Fecha:** 2026-12-11 13:52
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
Se retomó el video de logros de la fiesta de fin de año, que el README daba por cancelado o en
pausa (daily del 7 dic). Rafa pidió dos piezas: un largo que sustituye el speech de logros del
evento y un corto, y Alan decidió que todo se genere con IA y que el corto lleve voz en off.

- Se guardaron en la carpeta `Presentación líderes 2026/Fin de año/` los master prompts de los dos
  videos, la lámina del storyboard y las transcripciones de las dos llamadas del 11 dic.
- Se agregaron los logos de los socios: los cuatro que pasó Rafa (Tu Mejor opción, Telmov, The
  Fragrance y NocNoc) y los de Samsung (sitio oficial de Samsung México) y Cinépolis (Wikimedia
  Commons), con su nota de fuentes.
- Se documentó el video corto de 40 s, que también es el teaser: storyboard, libreto de voz, música,
  arte, comparación contra la documentación, estado de los insumos y pendientes.
- Alan confirmó que el prototipo que quiere Alex es el de **alta fidelidad** («Portal de sellers»,
  página «02 HiFi › Happy Path»). Se exportaron sus 22 pantallas de escritorio a 2× a
  `pantallas-sellers-alta-fidelidad/` (paso 1: 6, paso 2: 7, paso 3: 9).
- Se limpiaron los cuatro logos de Rafa: trazado vectorial desde el JPG de 320 × 320, SVG y PNG
  transparente de 4096 px en `logos-limpios/`, junto con los de Samsung y Cinépolis. La flor de The
  Fragrance es una aproximación en tintas planas.
- Se redactó el prompt para que Claude en Chrome (cuenta de Alex con AI Pro) opere Flow, Veo, Vids y
  Lyria: inventario de créditos, 7 clips, voz en off y música, sin cifras ni marcas en los prompts.
  Archivo: `Presentación líderes 2026/Fin de año/Prompt para Claude en Chrome (Flow, Veo, Vids, Lyria).md`.
- Se escribió la check list del video de 40 s (`Check list del video de 40 s.md`): criterio de «wow»,
  puertas por fase, hoja de sincronía música-imagen-voz y revisión técnica. Se fijó la música a
  **120 BPM en 4/4** (20 compases): los 10 cortes caen en el tiempo 1 o 3. Se actualizaron el prompt
  de Flow y el documento del video con ese tempo.
- **Versión v0 (animático solo con Claude)** de los 40 s: `Presentación líderes 2026/Fin de año/video-corto-40s/teaser_v0_animatico_1080p.mp4`
  (1080p, 30 fps, 40.000 s, loop). Lleva las 10 escenas con las cifras, los 6 logos de socios, las pantallas
  del prototipo de alta fidelidad, el mapa y los textos, más una música guía sintetizada a 120 BPM
  (−14.0 LUFS, pico −1.4 dBFS) con los golpes en 3.0, 6.5, 13.0, 27.0 y 36.0 s. El último cuadro coincide
  con el primero. Está hecho con un motor HTML/canvas determinista (`seek(t)`), así que se puede
  re-renderizar a 4K sin cambios. Carpeta de trabajo: `video-corto-40s/fuente/` (`video.html`,
  `render.mjs`, `audio_guia.py`, `assets/`).
- Todos los productos del video salen de https://www.totalplayshop.mx/ (a petición de Alan): se bajaron
  las 374 fotos de producto de la portada a 900 × 900 px, se descartaron medicamentos, personas y
  menores, portadas de discos y libros, boletos y combos con precio, fotos con etiqueta promocional,
  dispositivos de otra tienda (Alexa/Echo) y repetidos, y quedaron 256. Se usan en el mosaico de
  «1.1 millones». Lista con nombre y URL de cada foto en `fuente/assets/productos/FUENTES.md`.
- La ventana del navegador (17–19 s) muestra ahora el **flujo del prototipo de Figma** (Alan lo pidió): la
  home de escritorio de `marketplace-UX/UI-refinement`, página `08-home-prototype`, con el encabezado fijo
  y el contenido desplazándose por «Tiendas oficiales», «Marcas destacadas» y «Navidad en Totalplay Shop».
  Se recortaron solo las secciones sin banners con porcentajes ni precios (antes salía el «45 % OFF» y
  rompía la regla de no mostrar descuentos). El mapa de México entra ahora cuando la ventana ya se encogió.
- **Pantallas de sellers (9.3–13 s) con interacción simulada**, a petición de Alan («la transición no se ve real»):
  cursor que se mueve con arco, clic con onda, correo que se escribe, casilla que se marca, botón que se hunde
  y muestra un spinner, barra de carga superior y cambio de paso (el contenido sale a la izquierda y el nuevo
  entra por la derecha; encabezado y barra lateral se funden). Recorre Crear cuenta → Cuéntanos cómo vendes
  (elige «Productos» y se habilita «Continuar») → Tus documentos están listos (la barra llena de 0 a 6 de 6).
  Las pantallas son las de alta fidelidad de `pantallas-sellers-alta-fidelidad/`; se quitó la de «Sube tus
  documentos». Para dar tiempo, la red de escaparates y el contador +1,000 se adelantaron (aterriza a los 8.9 s)
  y el portátil crece de 1060 a 1200 px de ancho; las pantallas se ven enteras, sin zoom.
- **Mosaico de «1.1 millones» (3–7 s) rehecho:** cuadrícula 3D inclinada de tarjetas con las fotos reales del Shop,
  columnas que ruedan en sentido alterno, aparición en onda desde el centro (cada tarjeta entra con rebote y giro),
  brillo glossy, borde dorado y un destello que cruza el mosaico; el velo oscuro detrás del contador se refuerza.
- Provisional en la v0: fondo de la posada (clip C01 de Flow), contorno de México dibujado a mano,
  sin voz y con música sintetizada (la final la genera Lyria).
- Se corrigió el PNG de Cinépolis de `logos-limpios/`: la versión anterior salió casi vacía al
  rasterizar el SVG y se sustituyó por el render de Chrome (4080 × 911 px, transparente).

## Qué se modificó
- `Presentación líderes 2026/Fin de año/Video corto 40 s (guion y storyboard).md` (nuevo).
- `Presentación líderes 2026/Fin de año/logo-samsung-*.png`, `logo-samsung-*-vectorial.ai`,
  `logo-cinepolis.svg` y `logos-fuentes.md` (nuevos).
- `Presentación líderes 2026/Fin de año/PHOTO-2026-12-11-*.jpg` (los cuatro logos de Rafa, sin modificar).
- `Presentación líderes 2026/Fin de año/logos-limpios/` y `pantallas-sellers-alta-fidelidad/` (nuevas).
- `logos-fuentes.md` y el documento del video de 40 s: estado de los insumos al día.
- `Presentación líderes 2026/Fin de año/video-corto-40s/` (nueva: v0 en MP4 y carpeta `fuente/`) y `Check list del video de 40 s.md` (fase 2 marcada).
- `logos-limpios/logo-cinepolis-4096.png` (reemplazado: el anterior estaba casi vacío).
- `video-corto-40s/fuente/assets/productos/` (sustituida por 256 fotos del Shop + `FUENTES.md`).
- No se tocó `Presentación líderes 2026/README.md`: sigue diciendo que el video está en pausa.

## Por qué
Rafa espera un teaser de unos 30 s hoy y el video completo después. Antes de generar nada hace
falta fijar el guion, la voz y la música, y saber qué insumos faltan: la referencia original de «La
magia de Shop», las pantallas de autogestión del portal, la limpieza de cuatro logos y el acceso a
Flow.
