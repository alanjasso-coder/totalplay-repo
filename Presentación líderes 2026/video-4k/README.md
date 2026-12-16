# Video principal en 4K · para pantallas grandes

**Qué es:** la versión de máxima calidad del video principal (v11). El contenido es el de la v10 (39.4 s, voz y
música), rehecho en **4K UHD (3840 × 2160)** para proyectarlo en las pantallas grandes o el videowall del evento.
**Por qué:** piden que el video se vea con la mejor calidad posible en pantallas muy grandes. No se sabe qué pantalla
ni qué reproductor habrá, así que se entrega en 4K UHD 16:9, que es lo que aceptan los videowalls y sus procesadores.
**Hecho:** 15 nov 2026.

## Qué archivo usar

| Archivo | Para qué |
|---|---|
| **Totalplay-Shop-video-4K-UHD.mp4** | **El principal.** H.264 en 4K a ~60 Mbps, con audio AAC. Abre en cualquier computadora y en PowerPoint |
| Totalplay-Shop-video-4K-HEVC-10bit.mp4 | La de máxima calidad (10 bits: degradados más limpios en los fondos oscuros). Abre en Mac y en Windows con la extensión HEVC. Úsala si el equipo del evento la acepta |
| Totalplay-Shop-video-1080p.mp4 | El respaldo: 1080p de alta calidad, para una computadora que no reproduzca bien el 4K |

**Recomendaciones para el evento:**
- **Pruébalo antes en la computadora y la pantalla del evento.** Si el 4K se traba, usa la de 1080p: el procesador del
  videowall la escala.
- **Mejor reproducirlo desde el archivo,** con un reproductor (QuickTime, VLC o el del proveedor). Dentro de
  PowerPoint, hay que insertarlo como video, no como vínculo, y desactivar la compresión de medios.
- **El audio** viene mezclado a −16 LUFS. El equipo de sonido ajusta el volumen de la sala; si lo piden aparte, está en
  `fuente/audio/mezcla-v10.wav`.

## Qué se hizo para que luzca en grande

| Pieza | Antes (v10) | En esta versión |
|---|---|---|
| Textos, logo, globos, contornos y cintas de luz | Dibujados a 1080p | **4K nativo:** se dibujan al doble de densidad; las cintas de luz, en un lienzo de 3840 × 2160 |
| Home de escritorio (Figma) | 2x | **3x** (3840 px de ancho), armada pieza por pieza porque Figma limita el tamaño de cada exportación |
| Home móvil y listado | 2x y 1.3x | **3x** |
| Ficha móvil | 2x | **4x** |
| Tarjetas de los carruseles y título de la Samsung Week | 2x | **4x** |
| Miniaturas del buscador | 140 px | 400 px, desde las fotos originales |
| Imagen de la TV de la familia | 1726 px | La original de ChatGPT, sin recomprimir |
| Clips de IA (ella en el auto, la familia) y fondos | 1080p | Escalados a 4K con Lanczos y un enfoque suave. **Su origen es 1080p**, así que no tienen el detalle de un 4K nativo, pero se ven limpios |
| Fotogramas del render | JPEG | PNG, sin pérdida |
| Codificación | H.264 a ~6 Mbps | H.264 4K a ~60 Mbps y HEVC 10 bits, con un grano muy fino que evita las bandas en los fondos oscuros |

**Lo único que cambió de contenido:** las pantallas se volvieron a exportar del Figma y traen las tarjetas nuevas
de Entrega Express también en la home móvil. Es el mismo cambio que ya se había hecho en la laptop. Lo demás se
comparó franja por franja con la v10 y es igual; solo cambia la nitidez.

## Carpeta `fuente/`

| Archivo | Qué es |
|---|---|
| `video.html` | La animación de la v10 adaptada a 4K |
| `render4k.mjs` | Renderiza los fotogramas en 3840 × 2160 (PNG). `OUT=<carpeta> node render4k.mjs [desde] [hasta]` |
| `codificar-4k.sh` | Codifica los tres archivos de entrega a partir de los fotogramas |
| `preparar-clips-4k.sh` | Vuelve a sacar en 4K los clips de IA y los fondos desde los originales de Flow |
| `plan-v10.py` | El plan de tiempos de la v10 (voz, tramos y música) |
| `assets/` | Todo lo que usa el video, en alta resolución: pantallas del Figma, tarjetas, clips y fondos (secuencias 4K), video de la Samsung Week, logos y viñeteado |
| `audio/` | La mezcla final (`mezcla-v10.wav`) y las pistas de voz y música por separado |

**Para rehacerlo:**
1. `pnpm install` (instala puppeteer-core).
2. `zsh preparar-clips-4k.sh`, solo si faltan las secuencias de clips.
3. `OUT=/ruta/temporal/ node render4k.mjs`. Son 1,183 fotogramas de ~3 MB; en paralelo, por rangos, tarda ~5 min.
4. `zsh codificar-4k.sh /ruta/temporal/frames`.
