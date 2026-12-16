# Cine v2 · corte base de 120 s (sin gráficos ni audio)

**Fecha:** 2026-12-15 · **Archivo:** `cine-v2/corte-base/cine_v2_corte_base_720p.mp4` (74 MB) · **Script:** `cine-v2/fuente/armar_corte.py` + `logo_patch.py`
**Formato:** H.264, 1280×720, 24 fps, **120.000 s exactos (2880 cuadros)**, sin audio. Hojas de contacto: `corte-base/hoja_*.png`.
**Cómo se revisó:** hojas de contacto de todo el video a 1 cuadro por segundo, hojas de cada empalme a 3–5 cuadros por segundo y `freezedetect` (sin tramos congelados de 0.4 s o más). **No se vio en movimiento ni se escuchó nada.**

## Mapa de tiempos aproximado (los golpes de música caen en los destellos)
| Tiempo | Qué se ve | Origen |
|---|---|---|
| 0–9 s | Los cuatro amigos en la mesa → empuje a la copa de champán | A1 |
| 9.15 s | **Destello suave** que tapa el fundido de la copa a la mujer con la tablet | empalme A1 → A2 |
| 9–17 s | Mujer con la tablet; de la pantalla salen productos y el escaparate | A2 |
| 17–25 s | Entrada a la tienda, red de tiendas con hilos dorados, cinta dorada | A3 |
| 25.3 s | **Destello fuerte** que tapa el corte (se quitó el escaparate repetido) | A4b |
| 25–32 s | Gráfica dorada ascendente con público de espaldas, y destello | A4b |
| 32.8–34 s | Retención del último cuadro con zoom lento y subida de brillo | hecho para el golpe de **34 s** |
| 34–42 s | Estudio con tres dispositivos; empuje a la laptop | B1 (logo de manzana tapado) |
| 42–59 s | Órbita lenta alrededor de la laptop | B2–B3 |
| 59–66 s | Mujer con el teléfono; la pantalla llena el cuadro | B4 |
| 66–72 s | Teléfono sobre el mapa; rutas doradas y destello | B5 (1080p reducido a 720p) → golpe de **72 s** |
| 72–80 s | Abanico de tarjetas blancas y doradas que se vuelve una superficie | C1 |
| 80–88 s | Teléfono en manos con un anillo dorado que se abre | C2 |
| 88–94 s | Mapa nocturno con rutas; la caja llega a la casa | C3 |
| 94–100 s | Regalo bajo el árbol; zoom al moño y destello | C4 → golpe de **100 s** |
| 100–106 s | Vitrina de productos sobre pedestales carmesí | D1 |
| 106–108.7 s | Salón con mesa larga y velas | D1 |
| 109.05 s | **Destello** que tapa el fundido del salón a la terraza | empalme D1 → D2 |
| 110–116 s | Los cuatro amigos brindan | D2 → pico de **110 s** |
| 116–120 s | La cámara se aleja y muestra toda la posada | D3 |

## Qué se hizo
- **A4b:** se quitaron los 1.04 s del escaparate repetido (23.75 → 24.92 s del clip) y se estiró el resto 1.0635× (6.35 % más lento) para que B arranque exacto en 34 s; se añadieron 1.2 s de retención con destello al final.
- **Tres destellos dorados** (mezcla «pantalla») sobre los empalmes: 9.15, 25.3 y 109.05 s. Los demás empalmes (B → B5, B5 → C, C → D) ya traen su propio destello y quedaron limpios.
- **Logo de manzana de B1:** se cubrió con el color de la tapa de la laptop, siguiendo su posición cuadro por cuadro (0.2 a 3.7 s). Comprobado en 8 cuadros antes y después.
- **Duraciones:** 816 (A) + 912 (B + B5) + 672 (C) + 480 (D) = 2880 cuadros. B, C y D no se estiraron.

## Lo que sigue visible o pendiente
- Las **pantallas con «dos óvalos»** de B1–B4 (se sustituyen por el portal real en la capa de gráficos).
- La **piñata arcoíris** en 0–7 s y 110–120 s.
- El anillo con colores del arcoíris del destello de B5 (≈ 70–72 s).
- El estiramiento de A4b (6 %) se hizo repitiendo cuadros; en el montaje final se puede interpolar si se nota.
- La **órbita de la laptop** va de 42 a 59 s, mientras que la escena 06 del plan está en 46–62 s; se alinea al poner la capa de gráficos.
- Todo está a 720p (B5 se redujo). Los tramos sueltos a 1080p y el 4K siguen pendientes.
