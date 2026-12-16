# Efectos de sonido del «cine v2» y ajuste del brindis

**Fecha:** 2026-12-15 07:30
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
Se sintetizaron con numpy 76 efectos (golpes, risers, barridos, contadores, campanas, plucks, choques de copa y chispas) y se colocaron sobre los destellos, cortes y movimientos de cámara medidos en el corte base y sobre los tiempos de las cifras, rótulos y logos (`Presentación líderes 2026/Fin de año/cine-v2/fuente/efectos_cine_v2.py`; nada se descargó ni salió de la máquina). Los golpes de rejilla de 34, 72, 100 y 110 s llevan riser; los efectos con altura se afinan a la tonalidad de cada música (A mi menor, B re mayor). Mezcla con las voces y la música a −14.0 LUFS, pico −1.5 dBFS: `cine-v2/mezcla/cine_v2_v5_completo_A_1080p.mp4` y `..._B_...`. Detalle en `cine-v2/Efectos (15 dic).md`; plan actualizado (sección 20).

Al medir el corte apareció que el choque de copas cae en 112.0–112.2 s y que el corte al plano abierto es a 116.6 s, así que el brindis hablado (`12c`/`12d`) pasó de 116.7 a 110.3 s y se corrieron `12a`, `12b`, `11b` y `P11`; se regeneraron el stem de voces y las mezclas con música.

## Sin verificar
No se ha escuchado nada. Medido: 120.000 s y 2880 cuadros en las dos mezclas, niveles de cada efecto contra la cama y la voz, limitador casi inactivo. Por oír: los cuatro golpes en A y en B (en A el de 100 s llena la parada), el brindis, si los tics de los contadores molestan, qué efecto sobra y la elección de A o B. Siguen pendientes `12a` con Cleo, mezcla final y tramos a 1080p/4K.
