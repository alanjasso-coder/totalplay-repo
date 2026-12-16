# Reel de prueba · Totalplay Shop

**Qué es:** una prueba de 30 s (1920 × 1080, 30 FPS, H.264) que sigue las seis escenas del
storyboard v1 ([../image.png](../image.png)) con la paleta del template de Vallarta. Sirve para
enseñar al equipo el potencial del video; **no es la versión final**.
**Hecho:** 2026-11-11.
**Versiones:**

| Versión | Archivo | Qué tiene |
|---|---|---|
| **v4 (vigente)** | [reel-prueba-totalplay-shop-v4.mp4](./reel-prueba-totalplay-shop-v4.mp4) | Línea narrativa con presencia humana: él compra al inicio y ella vende al final, entrando y saliendo por la pantalla del dispositivo. 30 s y 26 MB |
| v3 | [reel-prueba-totalplay-shop-v3.mp4](./reel-prueba-totalplay-shop-v3.mp4) | Fondo de IA continuo durante los 30 s, con los cuatro clips de Flow (ver «Lo que cambia en la v3») y la música de Vids |
| v2 | [reel-prueba-totalplay-shop-v2.mp4](./reel-prueba-totalplay-shop-v2.mp4) | v1 más el clip de Flow (Veo) en las escenas 01 y 02 y la música de Vids (Lyria), normalizada a −15.4 LUFS |
| v1 | [reel-prueba-totalplay-shop.mp4](./reel-prueba-totalplay-shop.mp4) | Sin audio y sin IA generativa |

**Fotogramas de muestra:** [poster-v4.jpg](./poster-v4.jpg), [poster-v3.jpg](./poster-v3.jpg),
[poster-v2.jpg](./poster-v2.jpg) y [poster.jpg](./poster.jpg).

### Lo que cambia en la v4: presencia humana

**La idea.** El marketplace como puente entre quien compra y quien vende. El cierre «Un ecosistema de
oportunidades» solo se sostiene si se ven los dos lados.

**Las personas.** Se basan en las del research que la dirección ya conoce:
- **Él:** el «Explorador Digital», que no es cliente.
- **Ella:** la «Madre Emprendedora Digital», con un taller de muebles en Guadalajara, que es el seller
  mediano al que apunta el autorregistro.

Las dos se generaron en Flow: imagen fotorrealista y después Veo 3.1 Quality.

| Tiempo | Escena | Texto |
|---|---|---|
| 0–4 s | **H1 · Él compra**. Por encima del hombro, de noche, con la laptop; la cámara entra a la pantalla con un destello y aparece la home real | Una nueva forma de **descubrir** |
| 4–8 s | La home a pantalla completa se separa y queda flotando sobre la aurora | Todo comienza **aquí** |
| 8–12.5 s | Categorías | Explora nuevas **posibilidades** |
| 12.5–19 s | Scroll, zoom a una tarjeta de producto (coincide con la subida de la música en el segundo 15) y etiquetas comerciales | Más opciones. Más **oportunidades** |
| 19–23 s | Ecosistema; al final, la cámara entra al celular | Conectamos experiencias con **oportunidades** |
| 23–27 s | **H2 · Ella vende**. En su taller lee el celular, aparece «¡Tienes un nuevo pedido!» y sonríe orgullosa | Y una nueva forma de **vender** |
| 27–30 s | Cierre con la línea dorada | Totalplay Shop. Un ecosistema de **oportunidades.** |

**Decisiones de edición:**
- **H1.** Se usa del segundo 0 al 5 del clip, a 1.25×. Desde el 5.3 la laptop mostraba una tienda
  inventada por la IA con texto deforme; esa parte se tapa con un zoom digital, desenfoque y un
  destello hacia la home real.
- **H2.** Se usa del segundo 1.6 al 6.4, a 1.2×: lectura, sonrisa y mirada hacia la ventana. La
  pantalla del celular nunca se ve.
- **Notificación.** Está diseñada con la interfaz del Shop: «Totalplay Shop · Vendedores · ¡Tienes un
  nuevo pedido! · Mesa de centro de parota · Prepara tu envío». No lleva cifras.
- **Reutilización.** La animación de la v3 se reutiliza remapeando su tiempo (función `mapOld` en
  `reel.html`), así que las escenas del producto no se rehicieron.
- **Grano.** Lleva un grano de película sutil y uniforme en todo el video, para que personas, IA e
  interfaz se sientan rodadas igual.
- **Peso.** Se codificó a CRF 20 con un tope de 11 Mbps: 26 MB, frente a 192 MB sin tope. No hay
  diferencia visible.

**Lo que no promete:** el registro instantáneo de sellers (ella recibe un pedido, no se da de alta),
cifras, tiempos de entrega ni el Préstamo Totalplay.

### Lo que cambia en la v3

Cada clip se generó dos veces (versiones a y b, en [clips-ia/](./clips-ia/)). Se eligió una de cada
uno.

| Tramo | Clip elegido | Por qué |
|---|---|---|
| 0–7 s | `01-intro-a`: filamento de luz | El más limpio. La b es casi igual |
| 6–22.6 s | `00-ambiente-a`: aurora suave, en bucle de 7.85 s | Azul y turquesa, discreta. La b tira a lavanda y magenta y distrae |
| 21.8–27.6 s | `05-ecosistema-a`: red que sale del centro hacia nodos | Las conexiones parecen salir de la ventana de la web. La b es más caótica |
| 26.9–30 s | `06-cierre-a`: línea dorada con destello al centro | Termina limpia sobre la aurora. La b acaba con un destello en el borde |

Para que todo tenga coherencia:
- **Fundidos.** Los clips se encadenan con fundidos de 0.6 a 1 s, así que el fondo no se corta nunca.
- **Lo que hacía el código y ahora hace la IA.** Se quitaron las partículas, las líneas del ecosistema
  y la línea dorada del cierre.
- **Iconos del ecosistema.** Los de TV e Internet se colocaron sobre los nodos que dibujó Veo, en
  (330, 578) y (960, 150).
- **Cierre igual que el intro.** El logo sube 160 px y el clip del cierre baja 120 px (escalado a
  1.25 para cubrir el cuadro). Queda logo y lema arriba y la luz por debajo; el destello cae bajo
  «Un ecosistema de oportunidades.» en el segundo 28.8.

### Lo que cambia en la v2

- **Clip de Flow.** `clips-ia/01-intro.mp4` (Veo 3.1, 1080p) sustituye al fondo de la escena 01 y a la
  línea de luz que estaba hecha con código.
  - El clip se usa desde su segundo 0.8 hasta el 7.8, convertido a 30 fps.
  - El logo y el lema suben 140 px para que el filamento pase por debajo, como un subrayado.
  - El clip sigue detrás de la ventana en la escena 02 y se funde con la aurora entre los segundos 6
    y 7.
  - La versión descargada no traía marca de agua visible.
- **Música de Vids.** `clips-ia/musica-vids.mp4` es el export de Vids.
  - Se usa su audio recortado a 30 s, con fade de salida entre los segundos 28.6 y 30, y normalizado
    a −16 LUFS (el MP4 final mide −15.4).
  - La subida de energía de la pista cae en el segundo 15, que coincide con el inicio de la escena
    04 (la parte comercial).
  - La pista procesada es `clips-ia/musica-30s-normalizada.m4a`.
- **Lo que no se generó:** los clips 05-ecosistema, 06-cierre y 00-ambiente. Esas escenas seguían
  hechas con código; se añadieron en la v3.

---

## De dónde sale cada cosa

- **Pantallas:** son capturas reales de `https://www.totalplayshop.mx/`, tomadas el 11 nov con Chrome
  sin iniciar sesión. Escritorio a 2x; móvil a 3x, con agente de iPhone. **No es el diseño final:**
  el final está en Figma.
- **Fondo, logo y colores:** salen del template de Vallarta:
  - el fondo de aurora (`image1.jpeg`);
  - el logo Totalplay recortado del lockup «Líderes.26»;
  - el dorado `EFB84E`.
- **Tipografías:** Lato y Aldrich, de Google Fonts. Van dentro del video, así que no dependen de la
  laptop del evento.
- **Etiquetas añadidas:** «Venta cruzada», «Espacios de marca» y «Patrocinado». Son anotaciones del
  concepto: **el sitio publicado no las tiene.**
- **IA generativa (solo en la v2):** el clip del intro se generó en Flow y la música en Vids, a mano,
  con el plan Google AI Pro. Composio no sirvió para esto: Gemini a través de Composio respondió 402
  (créditos agotados), y Flow y Vids no tienen integración con Composio.

## Escenas

| # | Tiempo | Qué se ve |
|---|---|---|
| 01 | 0–3 s | Línea de luz sobre la aurora; el logo Totalplay \| Shop entra; «Una nueva forma de descubrir» |
| 02 | 3–9 s | Ventana de navegador con totalplayshop.mx: entran header, buscador, chips y hero; zoom suave al hero |
| 03 | 9–15 s | Las cuatro tarjetas de categoría y los chips de verticales; foco en «Tecnología a precios increíbles» |
| 04 | 15–22 s | Scroll real por Tendencias y Lo más vendido; zoom a una tarjeta con envío gratis; etiquetas sobre venta cruzada, marcas y tiendas oficiales |
| 05 | 22–27 s | Zoom out: la web conectada con TV, Internet y la app móvil real |
| 06 | 27–30 s | Cierre: «Un ecosistema de oportunidades.» |

## Cómo se rehace

La carpeta [fuente/](./fuente/) tiene todo lo necesario:
- `reel.html`, la animación, que dibuja cualquier instante del video;
- los scripts;
- las capas recortadas.

Para rehacerlo:

1. `pnpm add puppeteer-core` dentro de `fuente/`. Antes, extrae a 30 fps los fotogramas de los clips
   de Flow, ejecutando desde `fuente/`:
   - `mkdir -p assets/ai-intro assets/ai-amb assets/ai-eco assets/ai-end`
   - `ffmpeg -ss 0.8 -i ../clips-ia/01-intro-a.mp4 -t 7 -vf fps=30 -q:v 2 assets/ai-intro/f%04d.jpg`
   - `ffmpeg -i ../clips-ia/00-ambiente-a.mp4 -vf fps=30 -q:v 2 assets/ai-amb/f%04d.jpg`
   - `ffmpeg -i ../clips-ia/05-ecosistema-a.mp4 -t 6.2 -vf fps=30 -q:v 2 assets/ai-eco/f%04d.jpg`
   - `ffmpeg -ss 2.4 -i ../clips-ia/06-cierre-a.mp4 -t 3.5 -vf fps=30 -q:v 2 assets/ai-end/f%04d.jpg`
   - `mkdir -p assets/ai-h1 assets/ai-h2`
   - `ffmpeg -i ../clips-ia/h1-video.mp4 -t 5 -vf "setpts=PTS/1.25,fps=30" -q:v 2 assets/ai-h1/f%04d.jpg`
   - `ffmpeg -ss 1.6 -i ../clips-ia/h2-video.mp4 -t 4.8 -vf "setpts=PTS/1.2,fps=30" -q:v 2 assets/ai-h2/f%04d.jpg`
2. `node render.mjs`: renderiza 900 fotogramas en `fuente/frames/`.
3. `ffmpeg -framerate 30 -i frames/f%04d.jpg -vf "noise=alls=3:allf=t" -c:v libx264 -crf 20 -maxrate 11M -bufsize 22M -pix_fmt yuv420p reel-video.mp4`.
4. Para añadir la música:
   `ffmpeg -i reel-video.mp4 -i ../clips-ia/musica-30s-normalizada.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart reel.mp4`.

**Para pasar a la versión final,** se cambian las capas de `assets/` por las pantallas exportadas
del Figma aprobado: `hero.jpg`, `scroll.jpg`, `card*.png`, `mobile.jpg`. Hay que ajustar las
coordenadas que hay al principio del `<script>`: `CARD`, `STORES`, `Y0`–`Y2`.

## Pendiente para la versión final

La v4 se presentó en la retro del 12 nov. Los acuerdos completos están en el
[README de la carpeta](../README.md#acuerdos-de-la-retro-del-12-nov). Lo que cambia para el video:

- **Duración:** 1 minuto, 1.5 como máximo. Hay que rehacer la estructura, no estirar las escenas.
- **Pantallas:** las del Figma aprobado, vestidas de Navidad (las prepara Beto), en lugar del sitio
  publicado, con más peso para el móvil.
- **Solo la tienda en línea.** El tramo H2 (ella vende) sale del video principal y puede ir a la
  pieza de sellers de 15–20 s.
- **Datos en pantalla** mientras se navega, solo con cifras validadas.
- **Música nueva** de la duración final; la pista actual dura 30 s.
- **El cierre** debe acompañar la noticia de la tienda abierta a todos, que es el momento en que entra
  el video en la presentación.
