# Música del «cine v2»: edición a la rejilla y mezcla con las voces

**Fecha:** 2026-12-15 06:10
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
Llegó `MUSICA_VIDS_CV2.mp4` (Vids, Lyria 3.5): dos versiones de ≈ 2 min de la pista larga, a 120.00 BPM exactos pero con los golpes fuera de la rejilla del video. Se editaron por compases enteros a 120 s (`Presentación líderes 2026/Fin de año/cine-v2/fuente/musica_cine_v2.py`): música A con 7 costuras y música B con 2, golpes en 34 y 72 s, parada o subida en 100 y 110 s, última nota a 118 s. Se mezclaron con las voces (ducking adaptativo a ≥ 8 dB, golpes protegidos, −14 LUFS, pico −1.5 dBFS): `cine-v2/mezcla/cine_v2_v5_voces_musicaA_1080p.mp4` y `..._musicaB_...`. Detalle en `cine-v2/Música (15 dic).md`; plan actualizado (sección 19).

## Sin verificar
No se ha escuchado. Medido: 120.000 s en las dos mezclas, sin clics en las costuras (detector de segunda derivada), niveles. Por oír: cuál versión, las costuras (3–7 dB de salto espectral), la parada de A a 100 s y el pico de 110 s, y la voz sobre los golpes (`04b` en 34 s, `P11` en 110 s). Faltan efectos, la elección de versión y la revisión final. No llegó el reporte de la extensión: se desconocen las generaciones y créditos usados.
