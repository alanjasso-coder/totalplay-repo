# Video principal v9: la voz manda

**Fecha:** 2026-11-13 18:13
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Alan dijo que en la v8 lo que dice la chica no tiene lógica ni conexión, y que sus pausas no son lógicas. Se armó la v9,
de **36 s**.

- **Guion en oraciones completas,** con un hilo claro: el problema, descubrir el Shop, buscar y encontrar, comprar en el
  celular y disfrutarlo en casa. Alan regeneró la voz de ella (`ella-v9.wav`); la de marca es la de la v8.
- **La imagen sigue a la voz:**
  - la voz solo se parte entre oraciones o en comas, con pausas de 0.5 a 0.85 s;
  - cada espacio de la laptop y cada paso del celular aparece cuando ella lo nombra;
  - «en un clic» cae en el clic de «Comprar ahora».
- **La música se recortó en tiempos fuertes** para el golpe del logo, la entrada de la laptop, el clic, la familia y
  el cierre.
- **Menos texto:** sale «Tu tienda, siempre contigo.», porque la voz ya lo dice.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v9-36s.mp4`, `video-v9-36s-final.mp4`, `escenas-v9.jpg`, `voz/guion-voz-v9.md`, `voz/ella-v9.wav`,
    `voz/cortes-v9.json`, `voz/voz-v9.wav`, `musica/musica-v9.wav`, `musica/mezcla-v9.wav` y `fuente/plan-v9.py`:
    **nuevos**;
  - `fuente/video.html`: la v9. La v8 queda como `fuente/video-v8.html`;
  - `fuente/render-video.mjs`: duración por defecto de 36 s;
  - `README.md`: la sección v9.

## Por qué

La voz es el hilo conductor del video; si se corta a media idea, el mensaje se pierde.
