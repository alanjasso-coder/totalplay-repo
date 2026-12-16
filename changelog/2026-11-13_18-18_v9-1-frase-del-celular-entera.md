# v9.1: la frase del celular va entera

**Fecha:** 2026-11-13 18:18
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- **El problema:** Alan notó que «lo busco, lo comparo» se oía cortado y con las palabras juntas. Esa frase se había
  partido en sus comas para alargar las pausas.
- **El arreglo:** ahora va entera, tal como se grabó: «Y desde el celular, lo busco, lo comparo… ¡y lo compro en un
  clic!».
  - Entra a los 19.4 s y su «clic» cae en el clic de «Comprar ahora» (23.3 s).
  - La imagen del celular se ajustó a la frase: «lo busco» sobre la búsqueda con sugerencias, «lo comparo» sobre el
    producto patrocinado y «en un clic» sobre la ficha y el clic.
  - Los celulares entran en los 2.6 s sin voz entre la laptop y esa frase.
- **Se re-renderizaron** solo los segundos 14–23.5 y se rehicieron la voz y la mezcla. El video sigue durando 36 s.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v9-36s.mp4` y `video-v9-36s-final.mp4`;
  - `voz/cortes-v9.json`, `voz/voz-v9.wav` y `musica/mezcla-v9.wav`;
  - `fuente/video.html`, `fuente/plan-v9.py` y `README.md`.

## Por qué

Una frase partida en sus comas suena editada; la voz tiene que sonar natural.
