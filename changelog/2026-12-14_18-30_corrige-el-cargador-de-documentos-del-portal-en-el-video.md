# Video de fin de año: el cargador de documentos ya no se sale de su caja

**Fecha:** 2026-12-14 18:30
**Tipo:** Corrección
**Requisitos:** Ninguno

## Qué se hizo
Alan vio que, en la pantalla del paso 3 del portal de sellers (Documentos), el componente «N de 6 documentos listos» se salía de su sitio y aparecía sobre la tarjeta verde «Antes de enviar».

- **Causa:** `page4()` de `video-corto-40s/fuente/video.html` tapaba el componente con un rectángulo blanco de 800 px (x 320–1120), pero la tarjeta verde empieza en x 1107 de la captura. Ese rectángulo borraba 13 × 62 px del borde izquierdo de la tarjeta.
- **Arreglo:** el componente (texto, pista y relleno) se dibuja ahora dentro de una caja recortada (x 322–1092, y 382–448) y el relleno se recorta a su pista, con la punta redonda. Nada se pinta fuera.
- **Alcance:** solo ese componente. Cambiaron 90 cuadros del overlay (670–759), todos dentro de la banda del componente (y 395–463); el resto del video es idéntico.
- **Salida:** `video-corto-40s/teaser_v3b_vozF_1080p.mp4` y `…_sinvoz_` (66.5 s, 1920×1080, 30 fps, 1,995 cuadros, −14.1 LUFS). Los `teaser_v3_*` quedan de referencia.
- Voz de la ronda 2: Alan dijo «Fola», pero el historial de la extensión indica **Jori** (Gemini TTS en AI Studio; «Fola» es la voz de otra demo en Vids). Se corrigió a Jori en `paquete-flow-upgrade/pegar/PARTE_E_VOZ_LINEA_06.txt`, el LEEME y la lista de la ronda 3. Las tomas anteriores 01, 02 y 10 se aceleraron 1.18×, 1.09× y 1.09× para caber; las nuevas van a velocidad natural (el montaje recorta los silencios de los extremos).

## Verificado
Recortes de la zona antes y después a 4K: el borde de la tarjeta queda recto. Cuadros del MP4 final en 22.0, 22.4, 22.6, 22.7, 22.8, 23.4 y 24.4 s: el contador sube de 0 a 6, el relleno no sale de la pista y la tarjeta queda intacta. ffprobe del MP4 final.

## Sin verificar
Movimiento a velocidad real. En el cambio de paso (≈22.4 s) el texto del contador se ve doble por un instante, porque el paso anterior se desvanece debajo; es el mismo efecto de siempre y dura unos 0.1 s. Sin 4K.
