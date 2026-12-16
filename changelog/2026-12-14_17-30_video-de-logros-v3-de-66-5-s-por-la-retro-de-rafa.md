# Video de fin de año v3 (66.5 s): apertura, plazos fijos y pedidos rehechos por la retro

**Fecha:** 2026-12-14 17:30
**Tipo:** Funcionalidad
**Requisitos:** Ninguno

## Qué se hizo
Rafa y Alan pidieron tres cambios de imagen y dijeron que no importa pasar de un minuto. El video queda en **66.5 s**
(1,995 cuadros, 1080p, 30 fps, −14.1 LUFS): `video-corto-40s/teaser_v3_vozF_1080p.mp4` y `…_sinvoz_`.

- **Apertura (0–5 s):** el título «RESULTADOS 2026» entra a 2.0 s letra por letra sobre un velo oscuro (antes casi no
  contrastaba) y se queda ~3 s (antes ~1 s). «RESULTADOS» en blanco, «2026» en dorado.
- **Plazos fijos (35–41 s):** tipografía cinética como la tarjeta de sellers: «Plazos fijos» a 210 px sube letra por
  letra, reglas doradas, el subtítulo entra palabra por palabra, pasada de brillo y pulso con la música. Sin tasas ni
  condiciones.
- **Pedidos (46–53.5 s):** primero «+170,000 pedidos en Shop» y «+32,000 pedidos en restaurantes», cada uno grande; se
  juntan en un destello y llega «+200,000 pedidos entregados · en Shop y restaurantes». 170 mil + 32 mil suman 202 mil;
  el total se queda en +200,000 como dice el Word (los dos son «más de»).
- **Línea de tiempo** (`fuente/video.html`, `montaje.py`): las escenas que no cambian se corrieron (+2, +4, +6.5 s) con
  sus cuadros del overlay reutilizados (comprobado contra un render nuevo en 5 cuadros: diferencia máxima 2 de 255).
- **Música** (`fuente/musica_c_v3.py`): misma pista MUS_C; acorde en 5.0, groove en 11.0, repetición de un compás para
  ganar 2 s, sección ligera completa 43.5–53.0, golpe final en 60.5. **Efectos** (`audio_guia.py`, `V3=1`) y **voz**
  (`mezcla_voz.py`, `V3=1`) con los tiempos nuevos.
- **Para la extensión:** `Ronda 3 · lista para la extensión (retro de Rafa).md`; prompts `PARTE_E` (voz de la línea 06 y de
  plazos) y `PARTE_F` (clip de restaurante). Sin cifras ni marcas.
- Reemplaza al borrador `teaser_v3_borrador_vozF_1080p.mp4` (que solo tenía el desglose de pedidos).

## Verificado
ffprobe: 66.500 s, 1920×1080, 30 fps, 1,995 cuadros, AAC 48 kHz. Hoja de contacto de 20 instantes: título legible, plazos
y pedidos sin cruzar caras, cierre del bucle igual al primer cuadro. Niveles: −14.1 LUFS, pico −1.3 dBFS; los golpes de
5.0, 11.0 y 60.5 suben 6–12 dB respecto a lo anterior.

## Sin verificar
No se puede escuchar desde aquí: empalmes de la música (sobre todo la repetición a 39.0 s), voz sobre la música, video
completo en movimiento. La línea 06 sigue con la toma vieja hasta tener la voz nueva. Sin 4K ni C14. Siguen abiertos:
retro de Anabel, definición de «crédito activado» y del +40 %.
