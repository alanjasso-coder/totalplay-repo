# Logos de socios al centro de la pantalla (cine v2 · v8k)

**Fecha:** 2026-12-15 22:15
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo
Alan pidió que los logos del bloque «Crecemos con nuestros socios estratégicos» (100.9–108.6 s) queden en el centro de la pantalla y no al pie. Resultado: **v8k** (mismo audio, mux de 125.000 s).

- Los seis logos (Samsung, Telmov, The Fragrance, Cinépolis, Tu Mejor Opción, NocNoc) se centran en vertical y en horizontal (centro en y = 540), debajo del título, que no se movió. Se quitó el velo oscuro inferior del bloque, que solo servía para los logos al pie. Las animaciones (llegada en arco, reflejo, flotación, salida) y su sincronía con los efectos no cambian.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Modificado: `video-corto-40s/fuente/cine_v2.html` (bloque 11 · Socios: `y0` y `shade('bottom')`); respaldo del anterior en `video-corto-40s/fuente/cine_v2_v8j_respaldo.html`.
- Nuevos: `cine-v2/graficos/v8k/ov/` (184 cuadros de la capa de textos, 2422–2605, más enlaces a los de `v8c/ov`), `cine-v2/graficos/cine_v2_graficos_faseB_v8k_1080p.mp4` y `cine-v2/mezcla/cine_v2_v8k_completo_A_1080p.mp4` (**el entregable es la v8k**).
- Documentación: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8k») y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8j y anteriores, el audio, el corte base y `componer_pantallas_v8j.py`. Se rehicieron los cuadros 2250–2749 (7 procesos, ~1 min) y se empalmaron con `-c copy`.

## Por qué
Petición directa de Alan sobre la v8j: los logos al pie quedaban lejos del foco del plano; al centro leen como el protagonista del bloque.

## Sin verificar
No se ha visto en movimiento ni escuchado. Revisado en hoja de contacto (101.8–108.3 s) y un cuadro completo a los 107.0 s; ffprobe 3000 cuadros y 125.000 s; costuras sin saltos; cuadros fuera de 2400–2700 idénticos a la v8j. Los logos ahora cubren el centro del plano (focos y velas); si estorba, se pueden subir unos px. Pendientes de la ronda anterior sin cambios: etiqueta «PORTAL DE SELLERS» a los 47.4 s, cuadros 826–831 del teléfono con la pantalla beige del clip y tableta izquierda estirada 1.3×.
