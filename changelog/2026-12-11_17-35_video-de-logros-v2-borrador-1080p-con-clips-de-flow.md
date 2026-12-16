# Video de fin de año: borrador v2 de 60 s en 1080p con los clips de Flow y la música de Lyria

**Fecha:** 2026-12-11 17:35
**Tipo:** Funcionalidad
**Requisitos:** Ninguno

## Qué se hizo
Claude en Chrome devolvió 13 clips de Flow (C01–C13, 1080p, 24 fps, 8 s; C04 con dos tomas) y dos pistas de Lyria
(«The December Peak» y «Midwinter Gala», 120.00 BPM exactos). Con eso se armó el borrador v2 de 60 s.

- **Montaje** (`video-corto-40s/fuente/montaje.py`): compone cuadro por cuadro 30 fps. Fondo = tramos de los clips
  (velocidad, 24→30 fps con mezcla de cuadros, disolvencias de 0.6 s en C05 y C11) + capa de gráficos con alfa +
  grano fino. Para C04 se usó la toma sin texto (`cda9b63d`): la otra mostraba «MÉXICO» hacia los 6 s.
- **Capa de gráficos** (`video.html?overlay=1`, `OVERLAY=1` en `render.mjs`): fondo transparente; solo cifras, logos,
  pantallas del portal, títulos y cierre. Las posiciones se reacomodaron para no cruzar caras ni objetos de los clips.
- **Música** (`fuente/musica_editar.py`): cada pista se corta a 60 s sobre la rejilla de compases; la de «Peak» salta
  9 s en 42.0 s (elegido por similitud armónica) y deja su golpe final en 54.0 s. Efectos de impacto y de aterrizaje
  de cifras del `audio_guia.py` (nuevo modo `SFX_ONLY=1`) a −14 dB por debajo de la música. Normalizado a −14 LUFS,
  pico −1.5 dBFS.
- **Voz guía provisional** (voz de macOS, solo para probar tiempos; la música baja 5 dB bajo cada línea). No llegó
  ninguna voz de Flow/Vids.
- **Cierre del bucle:** el último medio segundo se funde con el primer cuadro.
- **Salidas** (en `video-corto-40s/`): `teaser_v2_A_peak_sinvoz_1080p.mp4`, `teaser_v2_A_peak_vozguia_1080p.mp4`,
  `teaser_v2_B_gala_sinvoz_1080p.mp4` (mismo video, 60.000 s, 1,800 cuadros; cambia el audio). Mezclas en
  `fuente/audio/`.
- **Hoja de montaje v2:** nueva sección 0 con el estado y los segmentos reales.

## Verificado
ffprobe de las tres salidas: 60.000 s, 1920×1080, 30 fps. Contact sheets de 16 instantes y de 10 cuadros clave
(entrada, cifras, cierre). El cuadro 59.9 y el 0 se ven iguales. Loudness medido con ebur128: −15.0 LUFS la mezcla con
voz guía, −14.1/−14.2 las otras dos; pico −1.5 dBFS.

## Sin verificar
No se vio ni se oyó el video completo en movimiento (solo cuadros y niveles por segundo). El empalme de la música
se eligió por análisis, no a oído; el de «Gala» tiene baja similitud armónica. No se renderizó 4K. Las tomas con
personas (C01, C11, C13) no se revisaron a velocidad real. Falta la voz definitiva, el visto bueno de Rafa, el
permiso de Alex para su cuenta y la aprobación de marca para los logos de los socios.
