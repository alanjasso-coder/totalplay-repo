# Hoja de montaje v2 · upgrade cinematográfico de 60 s

**Fecha:** 2026-12-11. **Para:** Claude Code (montaje final).
**Boceto de referencia:** `video-corto-40s/teaser_v1_animatico_60s_1080p.mp4` (60.000 s, 30 fps, 120 BPM, 30 compases).
**Regla madre:** lo que no salga bien de IA **se queda con la animación del animático v1**, que ya está probada.
Nada bloquea la entrega.

## 00. Versión 3 (2026-12-14): 66.5 s por la retro de Rafa y de Alan

**Entrega en 4K del 15/12/2026.** [Loop v4 con narración, música y efectos](video-corto-40s/loop_video_cena_vozF_4K.mp4). El archivo dura 66.5 s a 30 fps y conserva la pista AAC de la v4. [Registro de verificación](<../../changelog/2026-12-15_09-18_entrega-loop-v4-con-voz-y-musica-en-4k.md>).

**Versión 4K sin audio.** [Loop v4 sin audio](video-corto-40s/loop_video_cena_sin_audio_4K.mp4). Conserva los mismos 1995 cuadros a 30 fps. [Registro de verificación](<../../changelog/2026-12-15_09-52_loop-v4-4k-sin-audio.md>).

**Versión vigente:** `video-corto-40s/teaser_v4_vozF_1080p.mp4` (v4: v3b + voz de la ronda 3; sin voz: `teaser_v3b_sinvoz_1080p.mp4`; `teaser_v3b_vozF_` es la versión con la línea 06 vieja; `teaser_v3_*` es la misma versión antes de corregir el cargador de documentos y queda de referencia). 1920×1080, 30 fps, 66.500 s (1,995 cuadros),
−14.1 LUFS. Cambios, en orden de escena:

| Escena | Antes | Ahora |
|---|---|---|
| Apertura | 0–3 s; título visible ~1 s, en dorado, sin contraste | **0–5 s**; el título entra a 2.0 s, letra por letra, con velo oscuro tras él, «RESULTADOS» en blanco y «2026» en dorado, y se queda ~3 s |
| Plazos fijos | 33–37 s; texto chico arriba | **35–41 s**; tipografía cinética a la manera de la tarjeta de sellers: «Plazos fijos» a 210 px sube letra por letra, reglas doradas, el subtítulo entra palabra por palabra, pasada de brillo dorado y pulso con cada negra |
| Entregas | 42–47 s; «+200,000» con el desglose abajo | **46–53.5 s**; primero **+170,000 pedidos en Shop** (aterriza 47.5) y **+32,000 pedidos en restaurantes** (48.45), cada uno grande; a los 50.5 se juntan en un destello y aterriza **+200,000 pedidos entregados · en Shop y restaurantes** (51.15, queda 2.35 s) |

Línea de tiempo nueva (`SC` en `video.html`): apertura 0–5 · catálogo 5–11 · sellers 11–25 · +40 % 25–30 · sitio 30–35 ·
plazos 35–41 · créditos 41–46 · entregas 46–53.5 · socios 53.5–60.5 · cierre 60.5–66.5. Las escenas que no cambian conservan
sus tiempos internos (la escena ve `t − SH`), y sus cuadros del overlay se reutilizaron corridos (+2 / +4 / +6.5 s); se
comprobó con 5 cuadros contra un render nuevo (diferencia máxima 2 de 255).

**Segmentos (`montaje.py`):** C01 0–5 · C02 5–11 · C03 11–15.5 · C04 15.5–19 · C05 18.4–25 · C06 25–30 · C07 30–35 ·
C08 35–41 (inicio 0.5) · C09 41–46 · C10 46–50.5 (inicio 0.3, ×1.4) · C11 49.9–53.5 (inicio 3.4, disolvencia 0.6 s) ·
C12 53.5–60.5 · C13 60.5–66.5. Si llega **C14 (restaurante)**: C10 46–48.5, C14 48.0–50.5 con disolvencia, C11 igual
(el número de restaurantes aterriza a 48.45, justo cuando entra el clip).

**Música (`fuente/musica_c_v3.py`, misma pista MUS_C):** la pista entra a 2.9 s (antes suenan solo los efectos); acorde de
apertura en **5.0** (corte a catálogo); salta 8 pulsos en la intro (costo 11.5) y el groove entra en **11.0**; repite 1
compás dentro del groove A (corte en el pulso 80, a 39.0 s) para ganar los 2 s de plazos; la sección ligera entra completa
y sin saltos, **43.5–53.0**; groove B en 53.0; caída de bajo 58.5–60.5; **golpe final en 60.5**; última nota en 65.0.
**Efectos** (`audio_guia.py` con `V3=1 SFX_ONLY=1`): los de la v2 corridos a la nueva línea de tiempo, más los de la
apertura, de plazos fijos y de entregas (aterrizajes a 47.5 y 48.45, barrido de unión a 50.0, golpe del total a 51.15).
**Voz** (`mezcla_voz.py` con `V3=1`): 2.00, 8.75, 11.70, 16.40, 25.30, 30.30, 51.40, 54.20, 61.00 y 63.10 s; la 07 entra
0.25 s después del golpe del total para no taparlo. Golpes protegidos del ducking: 5.0, 11.0 y 60.5.

**Corrección del componente «N de 6 documentos listos» (14 dic, v3b):** el fondo blanco de su caja medía 800 px y mordía la tarjeta verde «Antes de enviar» (que empieza 17 px después de la columna), dejándole una muesca de 13 × 62 px desde que entra el paso 3 (≈22.2 s) hasta que la laptop se va (≈25 s). Ahora el componente se recorta a su caja (x 322–1092) y el relleno se recorta a su pista, con la punta siempre redonda. Solo cambiaron 90 cuadros (670–759), todos dentro de la banda del componente; comprobado cuadro a cuadro contra la v3.

**Voz de la ronda 3 (v4, 14 dic):** línea 06 = `06C_b` «Una tienda abierta para todos.» a 30.30 s (sin «México»; se descartó `06A`); plazos fijos = `PFA_b` «Nuevas formas de comprar.» a 36.45 s. Se mezclan con `V3=1 V4=1 python mezcla_voz.py` y la imagen no cambia.

**Sin verificar** (no se puede escuchar desde aquí): los empalmes de la música (en especial la repetición de un compás a 39.0
y la entrada de la pista a 2.9 s), cómo suena cada voz sobre ella y el video completo en movimiento. (La línea 06 vieja, «a todo México», ya se reemplazó en la v4.)
El total «+200,000» se mantiene como dice el Word; 170 mil + 32 mil suman 202 mil (los dos son «más de»).

## 0. Estado (2026-12-11, 18:40): borrador 1080p con clips reales, música MUS_C y voz femenina

Llegaron los 13 clips de Flow (C01–C13, 1080p, 24 fps, 8 s; C04 con dos tomas), dos pistas de Lyria, la pista
`MUS_C_60` (exportada de Google Vids; **Alan la eligió como música de fondo**) y las voces `VO_F_*` / `VO_M_*`
(22 tomas, 24 kHz mono; **Alan eligió la voz femenina**).

**Versión anterior (60 s):** `teaser_v2_C_musC_vozF_1080p.mp4` (y `…_sinvoz_` con la misma música). Las versiones A y B
(Lyria) y la de voz guía de macOS quedan como referencia.

**Lo que se armó** (`fuente/montaje.py`, `fuente/musica_editar.py`, modo `?overlay=1` de `fuente/video.html`):

| Salida del montaje | Qué es |
|---|---|
| **`teaser_v2_C_musC_vozF_1080p.mp4`** | **Vigente.** MUS_C editada a 60 s + efectos de impacto + voz femenina (10 líneas) |
| `teaser_v2_C_musC_sinvoz_1080p.mp4` | Igual, sin voz |
| `teaser_v2_A_peak_sinvoz_1080p.mp4` | Música «The December Peak» editada a 60 s + efectos de impacto; sin voz |
| `teaser_v2_A_peak_vozguia_1080p.mp4` | Igual, con la voz guía de macOS (provisional) y la música bajando 5 dB bajo cada línea |
| `teaser_v2_B_gala_sinvoz_1080p.mp4` | Misma imagen con «Midwinter Gala» editada a 60 s |

Mismo video en todos (1,800 cuadros, 30 fps, H.264 CRF 17, bt709); cambia solo el audio. Mezclas en
`fuente/audio/` (`mezcla_*.wav`, `sfx60.wav`, `voz-guia/`).

**Segmentos reales usados** (tiempo de salida · clip · inicio en el clip · velocidad). Difieren un poco de la tabla
original de la sección 2, que queda como plan de partida:

| Salida (s) | Clip | Inicio en el clip | Velocidad |
|---|---|---|---|
| 0–3 | C01 | 0.0 | 100 % |
| 3–9 | C02 | 0.5 | 100 % |
| 9–13.5 | C03 | 0.5 | 100 % |
| 13.5–17 | C04 (toma `cda9b63d`, sin texto) | 3.2 | 100 % |
| 16.4–23 | C05 (disolvencia 0.6 s sobre C04) | 0.0 | 100 % |
| 23–28 | C06 | 1.0 | 100 % |
| 28–33 | C07 | 0.5 | 100 % |
| 33–37 | C08 | 0.5 | 100 % |
| 37–42 | C09 | 0.5 | 100 % |
| 42–45 | C10 | 0.3 | 140 % |
| 44.4–47 | C11 (disolvencia 0.6 s sobre C10) | 4.2 | 100 % |
| 47–54 | C12 | 0.5 | 100 % |
| 54–60 | C13 | 2.0 | 100 % |

**Música vigente (MUS_C_60, `fuente/musica_c.py`):** la pista mide 128.0 BPM y 70 s. Se estira a 120 BPM (`atempo`
0.9375) para que cada pulso caiga en un múltiplo de 0.5 s del video, y se salta en tres puntos con cruce de potencia
constante que termina justo antes del pulso: 8 pulsos en la intro, 5 en la sección ligera y 8 en el final. Quedan:
acorde de apertura en 3.0 s, groove desde 9.0, sección ligera 39.5–46.5 (bajo el «+250,000», los «+200,000» y la
línea 07), groove de regreso en 46.5, caída de bajo 52–54, **golpe del final en 54.0**, última nota en 58.5 y cola
hasta 60. Los golpes de graves caen a ≤ 0.01 s de la rejilla de 0.5 s (≤ 0.04 s en el final). −14.1 LUFS, pico −1.1 dBFS
tras el AAC.

**Voz (`fuente/mezcla_voz.py`):** cada toma se recorta, se filtra (pasa-altos 90 Hz, presencia +2 dB a 3 kHz,
compresión suave), se nivela y se coloca por su primera sílaba en 0.70, 6.75 (sale antes del groove), 9.70, 14.40,
23.30, 28.30, 44.60, 47.70, 54.50 y 56.60 s; las líneas 09 y 10 van sueltas, cada una en su rótulo. La cama baja 8 dB
y pierde medios bajo cada línea; la voz queda 5–10 dB sobre ella (23 dB la 01, que va en susurro). El ducking se
acorta para no pisar los golpes de 3.0, 9.0 y 54.0.

**Música de Lyria (descartada por Alan en favor de MUS_C):** ambas pistas miden 120.00 BPM exactos. La edición de «Peak» entra a 9.0 s con el golpe de la pista, salta
9 s (18 tiempos) en 42.0 s y deja su corte final a 54.0 s; «Gala» hace el mismo salto a 42.0 s. Normalizadas a −14
LUFS (pico −1.5 dBFS). El corte de «Gala» tiene baja similitud armónica (0.27 contra 0.77 de «Peak»): escuchar los
dos cortes antes de elegir.

**Cierre del bucle:** el último medio segundo se funde con el primer cuadro; el cuadro 59.9 y el 0 se ven iguales
(chispa al centro).

**Sin verificar todavía:** reproducción completa en movimiento y con audio (solo se revisó por cuadros, niveles y
rejilla de pulsos), los tres empalmes de MUS_C y las voces **a oído** (no pude escuchar que cada toma diga el texto
correcto ni cómo suena el estirado a 120 BPM), el 4K (`SCALE=2`) y que las tomas de personas (C01, C11, C13) no
tengan manos o rostros raros a velocidad real.

## 1. Cómo se arma

1. **Fondos:** los clips C01–C13, recortados al tramo útil, con rampas de velocidad y corrección de color común.
2. **Capa de gráficos:** se renderiza desde `fuente/video.html` en un modo `overlay` (fondo transparente, PNG con
   alfa por cuadro) con todo lo que la IA no debe dibujar: cifras, logos de los seis socios, pantallas del portal,
   título «Portal de afiliación · autogestión de sellers», cierre y logo del Shop. Se agrega el modo cuando lleguen
   los clips; el parámetro `?clean=1` que ya existe solo sirve para los cuadros de referencia.
3. **Composición con ffmpeg:** fondo + velo oscuro detrás de cada cifra + capa de gráficos + destellos de
   transición + grano. Salida 1080p para revisar y 4K (3840×2160) para entregar.
4. **Audio:** música elegida, voz y efectos de impacto, con ducking y la cadena de loudness de abajo.
5. **Bucle:** el último cuadro de C13 (casi vacío, chispa al centro) enlaza con el primero de C01. Se mide la
   diferencia entre el cuadro 0 y el 1,799 como en el v1 (0.18 contra 0.17 de cuadros consecutivos).

## 2. Tabla de montaje (tiempos del animático, no se mueven)

| Tiempo (s) | Clip | Tramo del clip | Velocidad | Entrada | Encima (lo pone Claude Code) | Voz | Música y efectos |
|---|---|---|---|---|---|---|---|
| 0–3 | C01 apertura | 0.0–3.0 | 100 %, rampa a 70 % en el último segundo | La chispa nace en 0.0 | Logo y «RESULTADOS 2026» (como el animático), entran en 1.2 s | VO_01 (0.7–2.8) | Shimmer; riser hacia 3.0 |
| 3–9 | C02 catálogo | 0.5–6.5 | 140 % los primeros 2 s, luego 100 %, 70 % al final | Golpe en 3.0 con destello de 4 cuadros; el bokeh de C01 se vuelve el punto de luz del cañón | Contador del catálogo: aterriza en 6.5 y se queda 2.2 s; velo central al 40 % | VO_02 (6.9–9.0) | Golpe grande en 3.0; golpe corto en 6.5; riser 7.8 |
| 9–13.5 | C03 tiendas | 0.5–5.0 | 100 % | El punto dorado de C02 se expande al centro de C03 (empalme por luz) + destello en 9.0 | Contador +1,000 sellers (aterriza 11.4, se sostiene 2 s); sin pastilla | VO_03 (9.7–11.3) | Groove desde 9.0; boom y destellos en 11.4; riser 12.1 |
| 13.5–17 | C04 título | 0.5–4.0 | 100 % | Barrido de luz dorada en 13.5 | Título «Portal de afiliación · autogestión de sellers» (texto por letra, morph a encabezado en 16.05–16.8) | VO_04 (14.4–16.4) | Boom, crash y latón en 13.55; escala de campanas desde 13.65; whoosh 15.85 |
| 17–23 | C05 taller | 0.0–6.0 | 100 % | Disolvencia de 0.6 s desde 16.4 mientras sube la laptop | Laptop y portal con cursor desde 17.05 (script estirado ×1.1): Crear cuenta, Cuéntanos cómo vendes, Tus documentos están listos; chips | — | Clics y whooshes del portal; chimes de chips |
| 23–28 | C06 crecimiento | 0.5–5.5 | 100 % | Barrido lateral con desenfoque en 23.0 | «+40 %» (aterriza 25.3), a la izquierda | VO_05 (23.3–24.8) | Crash, boom y latón en 23.0 |
| 28–33 | C07 red-mapa | 0.5–5.5 | 100 %, jalón hacia atrás | La luz del último pilar se vuelve el nodo central | Mapa de México y sitio público | VO_06 (28.3–30.6) | Crash en 28.0 |
| 33–37 | C08 plazos | 0.5–4.5 | 100 % | Deslizamiento horizontal con trazo de luz | Calendario, monedas y bolsa con sus textos de plazos fijos | — | Campanas en 33.0 |
| 37–42 | C09 crédito | 0.5–5.5 | 100 %, rampa a 60 % antes de 39.35 | Corte con barrido; la bolsa pasa a la tarjeta | «+250,000» (aterriza 39.35), a la derecha | — | Latón en 37.0; riser desde 40.0 |
| 42–44.4 | C10 entregas | 0.0–2.4 | 120 % | Destello en 42.0, rutas convergentes | — | — | Pico en 42.0; redoble de caja desde 43.0 |
| 44.4–47 | C11 pedido | 1.0–3.6 | 85 % | Disolvencia de 0.6 s sobre luz cálida (puerta a sala) | «+200,000» (aterriza 44.35, ya sobre C10), a la izquierda | VO_07 (44.6–47.0) | Chispa y crash en 44.35 |
| 47–54 | C12 socios | 0.5–7.5 | 100 % | Corte en 47.0 con whoosh | Seis tarjetas de socios, red dorada, vórtice de salida 53.0–53.65 | VO_08 (47.7–50.2) | Whoosh y campana por logo desde 47.55 + n·0.38; chispa 50.9; riser 52.4 |
| 54–60 | C13 cierre | 0.0–6.0 | 100 % | Golpe en 54.0; destello | «¡VAMOS POR MÁS EN 2027!» y logo del Shop; chispa de bucle (4.9–5.9 s del clip) | VO_09–10 (54.5–57.9) | Golpe final en 54.0; cola de reverb hasta 60 |

**Tramos:** son punto de partida. Se afinan viendo cada clip: se elige el tramo mejor actuado y con la zona libre
más limpia. Cualquier cambio de tramo no mueve el tiempo de la escena.

## 3. Reglas de composición

- **Velo bajo cada cifra:** radial oscuro del color #720006 al 35–50 %, con borde suave, para que el blanco se lea
  sobre cualquier toma. Las cifras se quedan **2 s o más** a plena lectura.
- **Zona libre:** si el clip dejó vacío el lugar que se esperaba, el gráfico se acomoda al lado que esté limpio sin
  mover el tiempo. Si no hay lado limpio, se baja la exposición del fondo un 20 % en esa zona.
- **Color común:** curva cálida igual para todos los clips, rojos hacia #E0000A y #A90008, dorados hacia
  #F4C64E, negros levantados un poco (sin gris). Bloom suave en las luces y grano fino parejo (mismo grano
  sobre los 13 clips para unificarlos).
- **Transiciones:** solo las de la tabla (empalme por luz, barrido, disolvencia sobre luz cálida, destello en el
  golpe). Ninguna dura más de 0.6 s salvo el destello de 4 cuadros. Streaks y destellos salen del motor
  (`streak()` con los cortes `[3, 9, 13.5, 23, 28, 33, 37, 42, 47, 54]`).
- **Rampas de velocidad:** con `minterpolate` solo si hace falta; si introduce artefactos, se usa
  `setpts` plano y se recorta el tramo.
- **Cuadros de Flow:** si la salida es 720p o 1080p se escala a 4K con `lanczos` y se agrega grano antes de
  componer la capa de gráficos (que va a 4K nativos). No se promete 4K real de los clips.
- **Logos de los socios:** solo desde `logos-limpios/`. Nunca se muestra Alsea.
- **Personas (C01, C11, C13):** se revisan manos, rostros y que sean las mismas en C01 y C13. Si no, plan B:
  tomas sin rostro o animación del animático (la escena de apertura y cierre del v1 funciona sin personas).

## 4. Voz y mezcla

- **Elección de voz:** se escuchan VO_F y VO_M con la música puesta, y Alan elige una. No se mezclan las dos.
  Anabel no habla. La voz no imita a una persona real.
- **Ajuste fino:** cada línea se coloca por su inicio (columna «Voz» de arriba); si pasa de su ventana, se acelera
  hasta un 6 % con `atempo` y no más. Respiración y colas se recortan.
- **Cadena de la voz:** filtro pasa-altos a 90 Hz, compresión suave, EQ de presencia (+2 dB a 3 kHz) y un poco de
  reverb corta. Picos a −6 dBFS.
- **Música:** se mide el tempo real de cada pista. Si difiere de 120 BPM en más de 1 %, se estira con `atempo` para
  que los golpes caigan en 3.0, 9.0, 42.0 y 54.0 s. Con el plan de dos mitades se unen en 30.0 con una
  fundida de potencia constante de un compás (2 s).
- **Ducking:** la música baja 6 dB bajo cada línea de voz (ataque 0.15 s, liberación 0.4 s), menos en los
  golpes de 3.0, 42.0 y 54.0, que se respetan.
- **Efectos:** del `audio_guia.py` se conservan solo los de impacto y los de aterrizaje de cifras (chispas, booms,
  campanas de contador), a −10 dB respecto al guía, **si** la música de Lyria no los trae ya. Los clics del portal y
  los whooshes de transición sí se mantienen.
- **Cadena final:** `loudnorm=I=-14:TP=-1.5:LRA=11` de una pasada (la de dos pasadas falló por un retorno de
  carro; ver el v1), y comprobación con `ebur128` y `astats`. Meta: −14 LUFS y pico ≤ −1.4 dBFS, 60.000 s exactos.
- **Bucle de audio:** la cola larga de reverb cae en el shimmer del inicio (como el v1, con los 5 s de relleno
  doblados al comienzo).

## 5. Salidas

| Archivo | Detalle |
|---|---|
| `teaser_v2_cine_60s_1080p.mp4` | 1920×1080, 30 fps, H.264 yuv420p, CRF 17, AAC 256 kbps, 60.000 s, bt709 |
| `teaser_v2_cine_60s_4k.mp4` | 3840×2160, 30 fps, H.264 alto perfil, ~45 Mbps, mismo audio |
| `teaser_v2_cine_60s_bucle.mp4` | opcional, versión de pantalla con el bucle repetido tres veces para la reunión |

Comando de mux de base (el mismo del v1): `ffmpeg -framerate 30 -i frames/f%04d.jpg -i mezcla.wav -vf
"scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset slow -crf 17 -g 30
-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -c:a aac -b:a 256k
-t 60 salida.mp4`.

## 6. Comprobaciones antes de entregar

1. Contact sheet de 16 instantes (0.5, 2.6, 5.0, 8.4, 11.6, 12.9, 15.2, 16.9, 21.5, 25.5, 30, 35, 39.5, 44.5, 51, 59.6 s).
2. Cada cifra visible y legible ≥ 2 s; ninguna se cruza con una cara ni con un logo.
3. Que ningún clip traiga texto o logos propios de la IA visibles.
4. Voz: cada línea cabe en su ventana, no tapa un golpe y se entiende sobre la música.
5. Loudness, pico y duración exacta; diferencia del cuadro 0 con el 1,799.
6. Que no aparezca Alsea ni una marca no autorizada.
7. Reproducción completa en movimiento antes de mandar (el v1 solo se verificó por cuadros).

## 7. Pendientes que dependen de personas

- Visto bueno de Rafa a los 60 s y a la frase de cierre.
- Permiso de Alex para usar su cuenta (Google AI Pro) y revisión de que los prompts no llevan datos del negocio.
- Aprobación de marca de Totalplay para el uso de los logos de los seis socios.
- Definición de «crédito activado» y si el +40 % es en pesos o en unidades.
- Contenido de plazos fijos (la escena de 33–37 s es provisional).
