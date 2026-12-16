# Video principal v7: propuesta de 1 minuto

**Fecha:** 2026-11-13 13:34
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Alan pidió una versión de 60 s que se sienta fluida y no rápida. La v7 es la v6 (71.3 s) en **60.0 s**, con voz y
música. No quita ninguna escena ni ninguna frase.

- **Solo se aceleran los momentos quietos:**
  - las paradas de la laptop y el scroll del celular van a ×1.33;
  - Entrega va a ×1.2 y el listado móvil a ×1.3;
  - la familia va a ×1.73: antes iba en cámara lenta y ahora va casi a tiempo real.
- **Scrolls, escritura, clics y compra van a ×1.** También el auto y el logo.
- **La voz no se acelera.** Cada frase se recolocó y las 17 caben antes de su límite.
- **La música se recortó por compases** (3 + 2 compases, a 105 BPM), sin acelerarla. Su pausa sigue cayendo en el
  clic de compra y el estribillo vuelve con la familia.
- **Revisión:**
  - los saltos más grandes entre fotogramas son los scrolls y el destello, como en la v6;
  - la familia no tiene fotogramas repetidos;
  - la mezcla queda a −16 LUFS.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v7-60s.mp4`, `video-v7-60s-musica.mp4`, `escenas-v7.jpg`, `musica/musica-v7-60s.wav`,
    `musica/mezcla-v7.wav`, `voz/cortes-v7.json`, `voz/voz-v7.wav` y `fuente/plan-v7.py`: **nuevos**;
  - `fuente/video.html`: la v7. La v6 queda como `fuente/video-v6.html`;
  - `fuente/render-video.mjs`: duración por defecto de 60 s;
  - `README.md`: la sección v7.

## Por qué

La retro del 12 nov pidió idealmente 1 min. Alan quería esa duración sin que el video se sienta acelerado.
