# Video principal en 4K para pantallas grandes

**Fecha:** 2026-11-15 18:59
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- **El pedido:** que el video se vea con la mejor calidad en las pantallas grandes del evento (quizá un videowall),
  sin saber qué pantalla ni qué reproductor habrá. Se rehízo el contenido de la v10 en **4K UHD (3840 × 2160)**, en una
  carpeta propia con todos sus componentes en alta resolución.
- **Gráficos en 4K nativo:** textos, logo, globos y cintas de luz se dibujan al doble de densidad.
- **Pantallas del Figma reexportadas:**
  - home de escritorio, home móvil y listado a 3x, armadas pieza por pieza por el límite de exportación de Figma;
  - ficha a 4x;
  - tarjetas y título de la Samsung Week a 4x;
  - miniaturas del buscador desde las fotos originales.
- **Clips de IA y fondos escalados a 4K** con Lanczos y un enfoque suave. Su origen es 1080p.
- **Revisión:** cada pantalla nueva se comparó franja por franja con la v10. Solo cambian la nitidez y las tarjetas de
  Entrega Express de la home móvil, que ya eran las nuevas en el Figma.
- **Entregas:**
  - MP4 H.264 4K (el principal, compatible con todo);
  - MP4 HEVC 10 bits 4K (máxima calidad);
  - MP4 1080p de respaldo.

  Todas llevan un grano muy fino contra las bandas en los fondos oscuros.

## Qué se modificó

- `Presentación líderes 2026/video-4k/`: **nueva**, con:
  - `README.md` y `escenas-4k.jpg`;
  - los tres MP4;
  - `fuente/`: `video.html`, `render4k.mjs`, `codificar-4k.sh`, `preparar-clips-4k.sh`, `plan-v10.py`,
    `package.json`, `assets/` en alta resolución y `audio/`.
- `Presentación líderes 2026/video-principal/README.md`: el enlace a la carpeta 4K.

## Por qué

En una pantalla grande, el 1080p comprimido a 6 Mbps se veía suave y con bandas en los degradados oscuros.
