# Video principal v12 · 49.6 s en 4K

**Qué es:** la versión que pidieron tras integrar la v10 (39 s) a la presentación, porque se sentía muy rápida. Dura
**49.6 s** y sale en **4K UHD (3840 × 2160)**, con la misma calidad y los mismos componentes que
[../video-4k/](../video-4k/).
**Hecho:** 16 nov 2026.

## Qué archivo usar

| Archivo | Para qué |
|---|---|
| **Totalplay-Shop-v12-4K-UHD.mp4** | **El principal.** H.264 en 4K a ~60 Mbps; abre en cualquier computadora y en PowerPoint |
| Totalplay-Shop-v12-4K-HEVC-10bit.mp4 | Máxima calidad, con menos bandas en los fondos oscuros. Abre en Mac y en Windows con la extensión HEVC |
| Totalplay-Shop-v12-1080p.mp4 | Respaldo para computadoras que no muevan bien el 4K |

## Qué cambió frente a la v10

No se estiró la v10: se rearmó desde la fuente, con una voz nueva de ella más pausada y en oraciones completas.

| Parte | v10 | v12 |
|---|---|---|
| Auto y logo | 5.05 s | **Igual** (misma imagen y misma voz), como pidió Alan |
| Laptop: buscador y los 5 espacios | 15.7 s | **19.4 s**. Cada espacio entra con su frase («Encuentro ofertas de mis marcas favoritas.», «Lo que ya tenía en mente.», «Las tiendas oficiales que conozco.», «Mis series favoritas.», «¡Y hasta el súper, en cuarenta y cinco minutos!») y su globo se ve ~1.8 s más su scroll |
| Celular | 6 s | **6.9 s**: «Y desde mi celular, lo busco.» / «Lo comparo.» / «¡Y lo compro en un clic!», con el clic en «clic» |
| Clic y pausa de la música | 2.3 s | Igual |
| Familia | 4.6 s | **8 s** |
| Cierre | 5.8 s | **8 s**, con la voz de marca nueva, más pausada |

**Detalles que importan:**
- **La voz solo se corta en puntos,** dentro de silencios de 0.4–0.8 s y con fundidos de 8 ms. Las pausas entre frases
  quedan entre 0.5 y 1.05 s.
- **Navegación continua,** sin cortes, con scroll y cámara de aceleración suave. Al salir del buscador la cámara se aleja
  en 0.75 s.
- **La música** es la misma pista, recortada por compases:
  - golpe en el logo;
  - banda completa con la laptop;
  - pausa en el clic;
  - estribillo con la familia;
  - el final de la pista en el cierre.

## Carpeta `fuente/`

| Archivo | Qué es |
|---|---|
| `video.html` | La animación de la v12 (4K) |
| `plan-v12.py` y `plan-v12.json` | El plan: coloca la voz y calcula los tiempos de la laptop, los tramos y los cortes de la música |
| `render4k.mjs` y `codificar-4k.sh` | Render en 3840 × 2160 y codificación de los tres archivos |
| `assets` | Enlace a `../../video-4k/fuente/assets`: las mismas pantallas, tarjetas y clips en alta resolución |
| `audio/` | `ella-v12.wav` y `marca-v12.wav` (voces nuevas), `ella-v9.wav` (auto y logo), la pista completa de música, `voz-v12.wav`, `musica-v12.wav` y la mezcla final `mezcla-v12.wav` (−16 LUFS) |

**Para rehacerlo:**
1. `pnpm install`.
2. `python3 plan-v12.py` y pasar los tiempos a `video.html` (los bloques `LAP`, `STOPS`, `deskY`, `LCAM`, `CUR` y `SEGS`).
3. `OUT=/ruta/temporal/ node render4k.mjs [desde] [hasta]`.
4. `zsh codificar-4k.sh /ruta/temporal/frames`.
