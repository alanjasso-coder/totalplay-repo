# Video de fin de año v4: línea 06 sin «México» y voz en plazos fijos

**Fecha:** 2026-12-14 19:10
**Tipo:** Funcionalidad
**Requisitos:** Ninguno

## Qué se hizo
Llegaron a Descargas las 8 tomas de la ronda 3 (voz Jori, Gemini TTS en AI Studio, 24 kHz mono, a velocidad natural). Alan pidió elegir las que no nombran México.

- **Descartadas:** `06A` («…a todo México… es para todos»).
- **Línea 06 → `06C_b` «Una tienda abierta para todos.»** (30.30–32.63 s). Es la que dice «abierto a todos» sin nombrar un país y coincide con la etiqueta «Abierto al público» de la escena. Alternativa lista: `06B` «Abrimos las puertas… a todos.» (habla 2.20 s la a, 2.56 s la b).
- **Plazos fijos → `PFA_b` «Nuevas formas de comprar.»** (36.45–38.15 s), entra con el subtítulo de la escena. Antes no había voz entre 33 y 51 s.
- Elegí la lectura «b» (más expresiva) por el perfil, **no a oído**: la «a» es la contenida y se cambia en un minuto.
- Tomas en `paquete-flow-upgrade/entrada/voz/tomas_ronda3/` (originales) y `tomas_v4/` (las 10 de siempre + las nuevas). `fuente/mezcla_voz.py` acepta `V3=1 V4=1` (y `V4_06`, `V4_PFA` para cambiar de toma).
- Salida: `video-corto-40s/teaser_v4_vozF_1080p.mp4`. La imagen es idéntica a la v3b; el audio solo cambia en 30.3–32.7 s y 36.4–38.5 s (comprobado contra la mezcla anterior). La versión sin voz no cambia (`teaser_v3b_sinvoz_1080p.mp4`).

## Verificado
Duración del habla de las 6 tomas candidatas dentro de su máximo (2.2–2.56 s de 2.6; 2.25–2.34 s de 2.4; 1.62–1.71 s de 1.8). ffprobe del MP4: 66.5 s, 1,995 cuadros, −14.1 LUFS, pico −1.3 dBFS.

## Sin verificar
No se escuchó nada: el texto exacto de cada toma, la prosodia a/b, el ritmo frente a las tomas viejas (01, 02 y 10 se aceleraron; las nuevas no) y la mezcla sobre la música. La voz sobre la cama queda +5.3 dB en la 06 y +6.0 dB en plazos (el criterio era ≥ 6 dB). El subtítulo en pantalla dice «alternativas» y la voz «formas»: no se tocó la imagen.
