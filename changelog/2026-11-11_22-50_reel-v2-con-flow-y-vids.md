# Reel v2: clip de Flow y música de Vids

**Fecha:** 2026-11-11 22:50
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se integraron en el reel de prueba los dos primeros materiales de IA generativa. Alan los generó con
el plan Google AI Pro.

- **Clip de Flow (Veo 3.1, 1080p):** el filamento de luz de la escena 01.
  - Sustituye al fondo y a la línea de luz que estaban hechos con código.
  - Sigue detrás de la ventana hasta el segundo 7.
  - El logo y el lema suben para que el filamento pase por debajo.
- **Música de Vids (Lyria):** 30 s, con fade de salida y normalizada a −15.4 LUFS. Su subida de energía
  cae en el segundo 15, al empezar la escena comercial.

El resultado es la v2, con audio. La v1, muda, se conserva.

## Qué se modificó

- `Presentación líderes 2026/reel-prueba/reel-prueba-totalplay-shop-v2.mp4` y `poster-v2.jpg`:
  **nuevos**.
- `Presentación líderes 2026/reel-prueba/clips-ia/`: **nuevo**. Contiene el clip de Flow, el export
  de Vids y la pista procesada.
- `Presentación líderes 2026/reel-prueba/fuente/reel.html` y `render.mjs`: usan el clip de Flow y
  esperan a que cargue cada fotograma.
- `Presentación líderes 2026/reel-prueba/README.md` y `prompts-ia.md`: la v2 y el encargo para el
  agente de Claude in Chrome.

## Por qué

El reel tenía que impresionar al equipo con IA generativa real. Composio no pudo dar ese material: la
bolsa de Gemini estaba agotada, y Flow y Vids no tienen integración. Se generó a mano con el plan Pro
y se integró aquí.
