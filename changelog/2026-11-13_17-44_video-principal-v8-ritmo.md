# Video principal v8: más ritmo

**Fecha:** 2026-11-13 17:44
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

La retro dijo que el video es muy lento y va a aburrir. Con las decisiones de Alan (puede durar menos, la búsqueda
de la laptop se queda, las dos voces se regeneran) se armó la v8, de **45.8 s**.

- **Corte al compás:** cada sección dura 1, 1.5 o 2 compases de la música (2.29 s a 105 BPM) y los cambios de
  escena caen en los golpes. Entre los espacios de la laptop hay cortes directos.
- **Menos texto:**
  - sale el subtítulo del logo;
  - «Descubre, explora y encuentra más.» solo acompaña al buscador.
- **La música se recortó por compases** para que su estructura siga al video:
  - golpe en el logo;
  - banda completa con la laptop;
  - pausa en el clic;
  - estribillo con la familia;
  - final de la pista en el cierre.
- **El guion de voz es nuevo,** más corto y animado, para regenerar las dos voces en AI Studio.
- **La v8 se entrega con música y sin voz,** para revisar el ritmo mientras llegan las voces.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v8-46s.mp4`, `video-v8-46s-musica-sin-voz.mp4`, `escenas-v8.jpg`, `musica/musica-v8.wav`,
    `musica/mezcla-v8-sin-voz.wav`, `voz/guion-voz-v8.md` y `fuente/plan-v8.py`: **nuevos**;
  - `fuente/video.html`: la v8. La v7 queda como `fuente/video-v7.html`;
  - `fuente/render-video.mjs`: duración por defecto de 45.8 s;
  - `README.md`: la sección v8.

## Por qué

La retro del 13 nov: el video se siente lento y va a aburrir a los directores.
