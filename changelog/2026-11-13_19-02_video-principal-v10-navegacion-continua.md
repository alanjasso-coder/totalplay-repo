# Video principal v10: navegación continua en la laptop

**Fecha:** 2026-11-13 19:02
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Alan pidió 3 o 4 s más en la navegación de la laptop (segundos 5–17), fluida y sin que se note el corte. Antes de
trabajar se le preguntó y eligió:
- scroll continuo;
- el tiempo repartido en todo;
- una pausa entre oraciones y las dos pausas largas de la enumeración;
- +3.4 s (1.5 compases).

Así quedó la v10, de **39.4 s**.

- **La laptop es una sola toma continua de 15.7 s a velocidad real.**
  - La página baja de un espacio al siguiente con scrolls de ~0.6 s, sin cortes.
  - Cada globo aparece justo antes de que ella nombre su espacio.
  - El tiempo de la laptop se reescribió entero, calculado desde la voz.
- **Scroll y cámara con aceleración suave,** para que el scroll largo no parezca un corte.
- **La voz de ella se parte solo en tres pausas largas,** dentro del silencio y con fundidos de 8 ms. La frase del
  celular sigue entera.
- **La música suma 1.5 compases.** El medio compás se absorbe en el clic, donde la pista entra a su pausa.
- **Corrección:** al montar el audio se perdía la última décima del video; ahora el audio se rellena hasta el final.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v10-39s.mp4`, `video-v10-39s-final.mp4`, `escenas-v10.jpg`, `voz/cortes-v10.json`, `voz/voz-v10.wav`,
    `musica/musica-v10.wav`, `musica/mezcla-v10.wav` y `fuente/plan-v10.py`: **nuevos**;
  - `fuente/video.html`: la v10. La v9 queda como `fuente/video-v9.html`;
  - `fuente/render-video.mjs`: duración por defecto de 39.42 s;
  - `README.md`: la sección v10.

## Por qué

Los cortes entre espacios hacían que la navegación se sintiera brusca. Una navegación continua se parece más a usar
la tienda de verdad.
