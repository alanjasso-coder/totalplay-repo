# Video de fin de año: prompt aparte solo de voz para Claude en Chrome

**Fecha:** 2026-12-11 17:50
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
La primera ronda con Claude en Chrome devolvió los 13 clips de Flow y dos pistas de Lyria, pero ninguna voz en off.
Alan pidió otra ronda para las voces.

- **`paquete-flow-upgrade/pegar/PARTE_D_SOLO_VOZ.txt`**: prompt autónomo (no depende de las partes A–C). Mismas reglas de
  seguridad (solo herramientas de Google, sin pagos ni términos, nada del negocio en lo que se escribe), inventario de
  dónde se puede generar voz (AI Studio, Gemini o narración de Vids) y se detiene si no existe o no deja descargar.
- **Contenido:** las 10 líneas y la frase completa «Vamos por más… ¡en 2027!» con su duración máxima y dirección de
  tono, en **una voz femenina y una masculina** elegidas una vez y mantenidas (22 archivos `VO_F_*` / `VO_M_*`), voz
  seca (sin música, eco ni reverb), con la instrucción de que no lea las indicaciones de tono en voz alta.
- **`paquete-flow-upgrade/LEEME.md`** y carpeta `entrada/voz/` para recibir los archivos.

## Verificado
Escaneo del texto: ninguna marca, nombre del equipo ni cifra del negocio; solo aparecen los años 2026 y 2027 dentro de
las propias líneas (lo mismo que ya llevaba la Parte C) y el nombre de Alex en la instrucción al operador (igual que
en la Parte A).

## Sin verificar
No se ejecutó en Chrome. Se desconoce si la cuenta de Alex tiene síntesis de voz con descarga: por eso el paso 0 pide
inventario y se detiene si no existe. Cuando lleguen los archivos hay que medir cada duración contra su ventana y
mezclar con ducking (la voz guía de macOS ya fija los tiempos en `video-corto-40s/fuente/audio/voz-guia/`).
