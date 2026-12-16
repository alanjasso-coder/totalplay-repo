# Video principal v5

**Fecha:** 2026-11-13 11:12
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se armó la v5 del video principal con los cambios que pidió Alan al revisar la v4. Dura 74 s y va sin
música: el sonido se resuelve después.

- **Segundos 10 a 13:** salen las tarjetas de los tres modelos. Queda solo «Todo lo que buscas en un
  solo lugar.», centrado y más grande.
- **Más tiempo en cada texto:**
  - el del logo pasa de 2.9 a 4 s;
  - «Todo lo que buscas…» pasa de 2.5 a 3.9 s;
  - los del celular pasan de 4.9 y 4.3 s a 5.2 y 7.2 s.
- **Más tiempo en cada insight de la laptop:** cada uno dura 3–4.4 s (antes 0.9–2.3 s). Los carruseles
  se deslizan más veces: tiendas una, marcas dos y Entrega en 45 min tres.
- **Buscador del celular:** al escribir «pantallas» aparecen las coincidencias. Es el mismo desplegable
  de la laptop adaptado al móvil, con cuatro búsquedas, dos productos y «Ver todos los resultados».
- **Tarjeta «Samsung Week»:**
  - En el Figma no es un GIF: lleva un **video** como relleno, y la API de Figma solo entrega su portada.
  - La tarjeta ya está montada en la home de escritorio y en la móvil, con el degradado y el título del
    Figma.
  - Mientras no llegue el archivo de video, enseña la portada fija.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v5-74s.mp4` y `escenas-v5.jpg`: **nuevos**;
  - `fuente/video.html`: la v5. La v4 queda como `fuente/video-v4.html`;
  - `fuente/render-video.mjs`: la duración ya no es fija; se pasa con `DUR`;
  - `fuente/assets/sw-poster.png` y `fuente/assets/sw-fg.png`: **nuevos**;
  - `README.md`: la sección v5, cómo se rehace y lo pendiente.

## Por qué

Alan pidió que el espectador tenga tiempo de leer cada texto y de entender cada espacio que se señala.
Lo que más le importa a la audiencia de directores comerciales son los espacios para marcas.
