# Video principal v3

**Fecha:** 2026-11-12 20:21
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se armó la v3 del video principal: la v2 con los arreglos que pidió Alan al revisarla.

- **Notch:** los celulares tienen barra de estado y la pantalla empieza debajo de la isla. Antes la
  isla tapaba el botón «Identifícate».
- **Header fijo al hacer scroll:**
  - en el celular quedan fijos el header y el buscador con «Todas»;
  - en la laptop quedan fijos el header, el buscador y la fila de categorías;
  - las paradas del recorrido y el scroll de la ficha se ajustaron para que nada quede debajo del
    header.
- **TV de la familia:** muestra una interfaz Totalplay («Bienvenidos a Totalplay» y una fila
  «Explora»), pegada al marco de la pantalla mientras la cámara se mueve.
  - Se siguieron las 4 esquinas de la pantalla en los 275 fotogramas con dos scripts nuevos,
    `track_tv.py` y `smooth_tv.py`.
  - Es una interfaz inventada, con el logo y la paleta de la app; no copia la real de Totalplay TV.
- **Música:** sigue siendo la de la v2. Se dejó el prompt para pedir en Vids una pista menos clásica y
  más arriesgada, y con ella se ajustarán los cortes.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v3-60s.mp4`, `escenas-v3.jpg` y `prompt-musica-v3.md`: **nuevos**;
  - `fuente/video.html`: barra de estado, headers fijos e interfaz de la TV;
  - `fuente/track_tv.py`, `fuente/smooth_tv.py`, `fuente/assets/tv-corners.json`,
    `fuente/assets/tv-corners.js` y `fuente/assets/vig.png`: **nuevos**;
  - `README.md`: la sección v3, cómo se rehace y lo pendiente.

## Por qué

Alan lo pidió al revisar la v2. La isla tapaba el botón principal; el header fijo es lo que hace
cualquier tienda real al hacer scroll; la TV con la marca Totalplay cierra la historia en casa; y la
música clásica le quitaba energía al video.
