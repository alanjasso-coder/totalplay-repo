# Guion y voz guía del video principal

**Fecha:** 2026-11-13 11:30
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- **El guion de la locución,** con 15 frases colocadas sobre la v5:
  - ella, la protagonista, cuenta su día en primera persona;
  - una voz de marca dice el lema al final;
  - cada frase lleva su segundo de entrada, su límite y un estilo para Gemini TTS.
- **Una voz guía** con las voces de la Mac (Paulina y Eddy, español de México), colocada sobre la v5 para
  revisar los tiempos. Las 15 frases caben en su hueco.
- **El orden de trabajo:** primero la voz con Gemini TTS y la música al final, sobre la voz ya colocada.
- **`GEMINI_API_KEY`** añadida vacía a `.env.example`, por si la voz se genera por la API.

## Qué se modificó

- `Presentación líderes 2026/video-principal/voz/`: **nueva**, con `guion-voz.md`, `lineas.json` y
  `video-v5-voz-guia.mp4`.
- `Presentación líderes 2026/video-principal/README.md`: la carpeta `voz/` y lo pendiente.
- `.env.example`: la variable `GEMINI_API_KEY`.

## Por qué

Alan pidió una voz que sea el hilo conductor del video y dé el efecto wow. Eligió Gemini TTS porque
ElevenLabs sale caro, y decidió dejar la música para el final.
