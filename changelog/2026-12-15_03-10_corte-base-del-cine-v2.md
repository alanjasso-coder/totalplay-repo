# Corte base de 120 s del «cine v2» (sin gráficos ni audio)

**Fecha:** 2026-12-15 03:10
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
Con los cinco clips de Flow (A4b, B, B5, C y D) se armó el corte base de 120 s del plano secuencia: `Presentación líderes 2026/Fin de año/cine-v2/corte-base/cine_v2_corte_base_720p.mp4` (H.264, 1280×720, 24 fps, 2880 cuadros, sin audio). Script en `cine-v2/fuente/armar_corte.py` y `logo_patch.py`; revisión en `cine-v2/Corte base (15 dic).md`; plan actualizado (sección 16).

- Se quitó el escaparate repetido de A4b (1.04 s), se estiró A4b 6.35 % y se añadió una retención de 1.2 s para que B arranque exacto en 34 s.
- Tres destellos dorados tapan los fundidos de 9.15, 25.3 y 109.05 s.
- El logo de manzana de la laptop de B1 se cubrió cuadro por cuadro (0.2–3.7 s).
- B, C y D no se estiraron: los cortes caen en 34, 72, 100 y 110 s, donde irán los golpes de música.

## Sin verificar
Solo se revisó con hojas de contacto, ffprobe y `freezedetect`; no se vio en movimiento ni se escuchó. Faltan la capa de gráficos, voces, música, efectos y los tramos a 1080p.
