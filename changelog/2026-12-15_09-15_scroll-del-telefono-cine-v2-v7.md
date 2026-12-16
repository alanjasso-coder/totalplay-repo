# Scroll animado en el teléfono del «cine v2» (v7)

**Fecha:** 2026-12-15 09:15
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo
Alan pidió que la pantalla del teléfono (la que llena el cuadro de 64.2 a 66.4 s) haga scroll y no se quede estática. Se capturó la home móvil completa de totalplayshop.mx (solo lectura de la página pública: sin sesión, sin clics ni envíos) y el compositor desplaza una ventana por esa captura:

- Teléfono de la mano: encabezado a la vista hasta 62.0 s y tres gestos de dedo (62.0–63.1, 63.7–64.6 y 65.2–66.2 s) que pasan del banner a las tarjetas de promo y a las categorías, con frenado suave, deriva lenta entre gestos y desenfoque de movimiento vertical.
- Teléfono vertical sobre el mapa (66.5–67.7 s) y teléfono de C2 bajo el aro (81.4–84.6 s): también hacen scroll.
- Se conserva el banner de Ninja que Alan ya había visto: el carrusel de la home rota entre banners, así que se congelaron sus temporizadores en la captura y se repitió hasta que la parte alta coincidió píxel a píxel con la textura anterior.
- Se limpió y re-renderizó la capa de textos de la v6 (había PNG viejos que dejaban un fantasma del panel «Homologamos» a 40.8 s) y se acortó el rótulo de la escena 05 (panel 36.0–40.0 s, rótulo inferior 40.9–45.7 s). La mezcla v6 con audio se rehízo sobre ese render.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `video-corto-40s/fuente/render_movil_largo.mjs`, `video-corto-40s/fuente/assets/pantallas/movil_h_largo.png` y `movil_v_largo.png`, `cine-v2/fuente/componer_pantallas_v7.py`, `cine-v2/graficos/cine_v2_graficos_faseB_v7_1080p.mp4`, `cine-v2/mezcla/cine_v2_v7_completo_A_1080p.mp4` y `_B_`.
- Modificados: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v7»), `Cine v2 · plan del video (guion largo en plano secuencia).md` (§17), `cine-v2/graficos/cine_v2_graficos_faseB_v6_1080p.mp4` y `cine-v2/mezcla/cine_v2_v6_completo_A/B_1080p.mp4` (re-renderizados con los textos corregidos), `video-corto-40s/fuente/cine_v2.html` (ventanas de la escena 05).
- Intactos: v5, voces, música, efectos.

## Por qué
Una pantalla de teléfono que llena el cuadro durante 2 s y no se mueve se lee como una imagen pegada; con scroll se lee como un sitio vivo, que es lo que se quiere mostrar («abierto al público»).

## Sin verificar
No se ha visto en movimiento ni se ha escuchado. Probado en cuadros sueltos (61.5–67.9 s). Siguen estáticos la tableta y el teléfono pequeños de la mesa (34.6–38.9 s) y las pantallas del portal de sellers. El scroll muestra contenido real del Shop del 14 de diciembre, que cambia con los días.
