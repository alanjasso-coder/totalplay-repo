# Pantallas del «cine v2» rehechas: entrar a la pantalla (v6)

**Fecha:** 2026-12-15 08:30
**Tipo:** Fix
**Requisitos:** Ninguno

## Qué se hizo
Alan reportó que los mockups de pantallas del video «se veían fatales» (6 cuadros: óvalos vacíos antes de la interfaz, panel de texto encima de la laptop, Pedidos con una franja gris, doble laptop en el relevo de 57.8 s y teléfono con interfaz nítida sobre video suave). Se rehízo solo la capa de pantallas, sin generar nada nuevo en Flow:

- **Entrar a la pantalla:** en los planos principales la cámara se acerca hasta que la interfaz llena el cuadro, plana y nítida, y luego sale (laptop 40.35–46.4 s y 52.05–57.3 s, teléfono 64.2–66.4 s). Se deforma todo el cuadro base con la homografía que lleva el cuadrilátero de la pantalla a un rectángulo, se desenfoca y oscurece el fondo, y la interfaz se dibuja encima.
- **Esquinas al bisel real:** nuevo `armar_quads_v6.py` recorre las normales de cada lado hasta que cae el brillo, ajusta rectas y las interseca (laptop 379/379 cuadros, teléfono 47/47), y extiende el rastreo hacia atrás hasta 34.4 s en la mesa.
- **Textos fuera de las pantallas:** escenas 05 y 06 pasan a panel superior más rótulo inferior (`cine_v2.html`; respaldo del anterior en `cine_v2_v5_respaldo.html`).
- **Relevo de laptop (57.8 s):** cambio seco bajo un destello cálido (pico 57.89 s) en vez de disolvencia.
- **Efectos de sonido** reubicados en los empujes (40.35, 52.05, 64.2 s), en las salidas (45.15, 56.15 s), en el relevo (57.89 s) y el gran destello pasó de 65.6 a 66.0 s (`efectos_cine_v2.py`; respaldo `efectos_cine_v2_v5_respaldo.py`). 80 eventos (antes 76). Mezclas a −14.0 LUFS, pico −1.5 dBFS.

Dos errores propios corregidos al revisar el render completo: (1) el render de la capa de textos no borra PNG viejos, así que quedó un fantasma del panel «Homologamos» sobre la pantalla a 40.8 s; se limpió la carpeta, se acortaron las ventanas de la escena 05 (panel superior 36.0–40.0, rótulo inferior 40.9–45.7) y se re-renderizó; (2) en el primer intento: el oscurecimiento y el bisel sintético del teléfono seguían aplicándose después del destello de 66.0 s; ahora terminan en 66.4 s.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/componer_pantallas_v6.py`, `cine-v2/fuente/armar_quads_v6.py`, `cine-v2/fuente/quads_cine_v2_v6.json`, `cine-v2/fuente/efectos_cine_v2_v5_respaldo.py`, `video-corto-40s/fuente/cine_v2_v5_respaldo.html`, `cine-v2/graficos/cine_v2_graficos_faseB_v6_1080p.mp4`, `cine-v2/graficos/v6/ov/` (capa de textos), `cine-v2/efectos/cine_v2_efectos_tabla_v6.json`, `cine-v2/efectos/cine_v2_efectos_v6_A.wav` y `_B.wav`, `cine-v2/mezcla/cine_v2_mezcla_completo_v6_A.wav` y `_B.wav`, `cine-v2/mezcla/cine_v2_v6_completo_A_1080p.mp4` y `_B_`.
- Modificados: `video-corto-40s/fuente/cine_v2.html` (escenas 05/06), `cine-v2/fuente/efectos_cine_v2.py`, `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v6»), `Cine v2 · plan del video (guion largo en plano secuencia).md` (§17).
- Intactos: todas las versiones anteriores (faseB, v2–v5, v5 completo con audio), las voces y la música.

## Por qué
Las pantallas eran lo que más delataba que el video era una composición: sobre un fondo de 720p suave, una interfaz nítida con las esquinas mal ajustadas se lee como pegada. Entrar a la pantalla convierte ese defecto en un recurso de cámara, y el ajuste al bisel y los textos fuera de la pantalla resuelven los planos lejanos.

## Sin verificar
No se ha visto en movimiento ni se ha escuchado nada. Verificado con hojas de cuadros sueltos de cada ventana modificada (34–36, 40–47, 49–52, 52–59, 61–67 s) y con ffprobe del render completo. Siguen visibles: banner distinto entre el teléfono (35 % Ninja) y la laptop (45 % Samsung) por ser capturas reales de días distintos; teléfonos verticales sin muesca; la segunda laptop de la mesa (de espaldas) sin pantalla; óvalos de 60.1–60.4 s; fondo base 720p escalado. Pendientes de siempre: `12a` con Cleo, elegir música A o B, mezcla final y 1080p/4K reales.
