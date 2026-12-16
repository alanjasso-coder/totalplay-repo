# Video de fin de año: prompt v2 para el upgrade cinematográfico de 60 s con Flow, Vids y Lyria

**Fecha:** 2026-12-11 18:10
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
Alan pidió subir el animático v1 de 60 s a una versión cinematográfica, fluida y con música y voz en off
estratégica, hecha con Flow, Vids y Lyria desde Claude en Chrome. **Sin prueba barata** (su decisión): se genera
por orden de prioridad y solo se detiene por pago, términos, captcha, verificación o falta de créditos.

- **Prompt v2** (`Fin de año/Prompt para Claude en Chrome v2 (upgrade cinematográfico 60 s).md`), en tres partes:
  A (reglas, inventario y clips C01–C06), B (clips C07–C13) y C (voz, música y borrador en Vids). 13 clips de
  8 s con cámara continua, empalmes por luz, barridos y rampas de velocidad, cada uno con su zona libre para las
  cifras, criterio de aceptación y plan B.
- **Voz en off:** 10 líneas sin cifras ni marcas, con ventana de tiempo y dirección de tono; se piden en voz
  femenina y masculina para elegir. Anabel no habla.
- **Música:** prompt de 60 s a 120 BPM con el mapa de golpes del animático (3.0, 9.0, 42–47, 54.0) y tres estilos
  (A, B, C); plan de dos mitades si Lyria solo da 30 s.
- **Hoja de montaje v2** con tiempos, tramos, velocidades, transiciones, capa de gráficos, mezcla, salidas y
  comprobaciones. Lo que falle se queda con la animación del animático.
- **Paquete** `Fin de año/paquete-flow-upgrade/`: `pegar/` (las tres partes en texto plano), `refs/` (paleta y siete
  composiciones sin texto, cifras ni logos) y `entrada/` (donde caen los archivos descargados).
- **Modo limpio del motor** (`video.html?clean=1`, `CLEAN=1` en `render.mjs`): quita textos, cifras, logos,
  pantallas y fotos de producto para generar cuadros de referencia aptos para la cuenta de Alex.
- **Corrección:** el README de `Presentación líderes 2026/` decía que el video de logros estaba cancelado o en
  pausa; se retomó el 11 dic.

## Reglas que se mantienen
Los prompts no llevan cifras, marcas ni nombres (la cuenta de Alex entrena modelos con los chats). Cifras, logos y
pantallas los pone Claude Code encima. Ningún clip debe llevar letras.

## Sin verificar
No se ha ejecutado nada en Flow, Vids ni Lyria: falta el permiso de Alex para su cuenta y que Alan pegue las
partes. Los modos de render solo se probaron con cuadros sueltos, no con el video completo. Los créditos
disponibles y la duración máxima de Lyria se conocerán en el inventario del Paso 0.
