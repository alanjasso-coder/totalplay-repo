# Capa de gráficos del corte base del «cine v2»

**Fecha:** 2026-12-15 04:40
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
Sobre el corte base de 120 s se construyó la capa de gráficos: `Presentación líderes 2026/Fin de año/cine-v2/graficos/cine_v2_graficos_faseB_v5_1080p.mp4` (1920×1080, 24 fps, sin audio). Detalle en `cine-v2/Gráficos (15 dic).md`; plan actualizado (sección 17).

- **Textos, cifras y logos** del guion largo en un lienzo HTML transparente (`video-corto-40s/fuente/cine_v2.html`, renderizado con `render_cine_v2.mjs`): 1.1 millones de productos, +1,000 sellers, +40 %, plazos fijos, +250,000 créditos, +200,000 pedidos, los seis logos de socios y el cierre de 2027.
- **Pantallas en escena con seguimiento** (`cine-v2/fuente/componer_pantallas.py`, `armar_quads.py`, `rastreo/`): home del Shop y alta de sellers sobre la laptop (35.8–57.8 s) y banner del home en el teléfono (61–67.5 s), con perspectiva y movimiento de cámara.
- Destello cálido en el corte de 66.0 s, donde el teléfono pasa de horizontal a vertical.

- **Pantallas de autogestión ilustrativas** (Catálogo, Pedidos, Facturas, Pagos; `video-corto-40s/fuente/portal_autogestion.html`) y la **tableta de la mesa** con el home del Shop (v3).

- **Más pantallas (v4–v5):** home móvil real del Shop (`render_movil.mjs`, captura de la página pública) en el teléfono de la mano y el del mapa; teléfono y tableta pequeña de la mesa, laptop de B4 y teléfono de C2 (bajo el aro, mezcla «pantalla»). Cuadriláteros: `armar_quads2.py`.

## Cifras abiertas
Definición de «crédito activado» (+250,000), base del +40 % y 200 mil contra 202 mil pedidos. Cambiar una cifra es editar `STATS` y volver a renderizar la capa.

## Sin verificar
Solo se revisó con hojas de contacto, cuadros sueltos y ffprobe; no se vio en movimiento ni hay audio. Las pantallas de autogestión son ilustrativas (no reales). Quedan con los óvalos la segunda laptop de la mesa (de espaldas), el fantasma de 57.6–58.0 s y 60.1–60.4 s; el banner del teléfono (promo del día de la captura) no coincide con el de la laptop. Faltan voces, música, efectos y los tramos a 1080p.
