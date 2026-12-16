# Voz de Gemini en el video principal

**Fecha:** 2026-11-13 12:02
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- **Se colocó la voz** que Alan generó en AI Studio con Gemini 3.8 Flash TTS:
  - la de ella (voz prediseñada Zuri), con las 14 frases de corrido;
  - la de marca, con el lema.

  El diseño de voz de AI Studio es de pago, así que se usaron voces prediseñadas.
- **Las frases se cortaron por sus pausas** y cada una entra en su escena. Los cortes y los segundos
  quedan en `voz/cortes.json`.
- **El cierre se re-cronometró a la voz de marca:** los textos «Más formas de descubrir.» y «Más
  oportunidades de compra.» entran cuando se dicen, y la firma un poco después.
- **La v5 con voz** dura 74 s y todavía no lleva música.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`:
  - `video-v5-74s-voz.mp4`: **nuevo**, la versión vigente;
  - `video-v5-74s.mp4`: sin audio, con el cierre re-cronometrado;
  - `voz/ella.wav` y `voz/marca.wav`: los audios de Alan, movidos desde la carpeta de la presentación;
  - `voz/cortes.json` y `voz/voz-v5-74s.wav`: **nuevos**;
  - `voz/guion-voz.md`, `README.md` y `fuente/video.html`: actualizados.

## Por qué

Alan decidió que la voz sea el hilo conductor del video y que la música se haga al final, sobre la voz.
