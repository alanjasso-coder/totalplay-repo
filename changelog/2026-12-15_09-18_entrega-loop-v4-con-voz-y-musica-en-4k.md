# Entrega del loop v4 en 4K con voz y música

**Fecha:** 2026-12-15 09:18
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo

Se aplicó superresolución neuronal 2× al loop corto v4 terminado. Se conservó la edición del máster y se copió su pista AAC con narración femenina, música y efectos de sonido.

## Qué se modificó

- [Loop completo en 4K](<../Presentación líderes 2026/Fin de año/video-corto-40s/loop_video_cena_vozF_4K.mp4>).
- Se documentó el archivo 4K en la hoja de montaje del video corto.

## Por qué

La pieza de Resultados 2026 necesitaba una copia 4K para reproducirse en loop con su mezcla original.

## Verificación

- MP4 H.264 de 3840 × 2160, 30 fps, 1995 cuadros y 66.5 segundos. Las marcas de tiempo de todos los cuadros coinciden con la v4.
- Los 3119 paquetes AAC coinciden bit a bit, incluidos sus tiempos y la configuración del códec.
- La diferencia media de luminancia entre primer y último cuadro es 0.3951/255. La v4 marcó 0.4226/255 con la misma medición.
- Se compararon los 1995 cuadros reducidos a 1080p con el máster. SSIM medio 0.97893, mínimo 0.95300. También se compararon cuadros de apertura, portal de sellers, plazos fijos, pedidos, socios y cierre.
- SHA-256: `17560e45d67cdd2cd998900a70cd3e7bdb757eb984ec3c085a0e6ea8e8e2c80b`.
