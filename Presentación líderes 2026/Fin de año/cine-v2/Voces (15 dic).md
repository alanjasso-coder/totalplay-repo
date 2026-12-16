# Cine v2 · voces sobre la línea de tiempo (15 dic)

Resultado: `cine-v2/voces/` — **`cine_v2_voces_stem.wav`** (solo voces, estéreo, 48 kHz, 120.000 s, pico −3.2 dBFS, −17.5 LUFS), **`cine_v2_graficos_faseB_v5_voces_1080p.mp4`** (el video de gráficos v5 con las voces a −16 LUFS, imagen sin recodificar, AAC 192 kb/s, 120.000 s), la tabla `cine_v2_voces_tabla.json` y la imagen `cine_v2_voces_linea_de_tiempo.png`. **Sin música ni efectos todavía**: el stem queda limpio para mezclarlo bajo la música (−14 LUFS, con ducking de la música bajo cada toma).

## Cómo se hizo
Script `cine-v2/fuente/mezcla_voces_cine_v2.py` (la tabla `LINEAS` es la única fuente: hora de la primera sílaba, voz, ajuste en dB, recorte, `on` para quitar una toma). Cadena de cada toma: recorte de silencios, pasa-altos 90 Hz, +2 dB de presencia a 3 kHz, compresión (ratio 3), nivelado a RMS −19 dBFS, reverb corta (10 %), limitador de anticipación a −6 dBFS y panorama suave (M1 −0.18, M2 −0.08, H1 +0.18, H2 +0.08, Jori al centro) para que se distingan las cuatro voces. El limitador por toma importa: las tomas de TTS traen picos 15–18 dB sobre su nivel medio y, sin él, el pico decidía el volumen (dispersión de 8 dB entre tomas; con él, 3 dB, más los −2/−3 dB deliberados de los susurros).

Para rehacer: `python3 -I mezcla_voces_cine_v2.py <stem.wav> [tabla.json] [linea_de_tiempo.png]` (≈ 20 s) y `... --prueba <stem.wav> <video.mp4> <salida.mp4>` (voz a −16 LUFS pegada al video, ≈ 10 s).

## Colocación (segundos de la primera sílaba)
| Escena | Tomas |
|---|---|
| 01 | Jori «2026. Lo construimos juntos.» 0.7 · M1 01a 3.2 · M1 01b 5.2 · **P1** Jori «Mira… un mundo cabe en una pantalla.» 8.45 (cruza el corte de 10 s) |
| 02 | M2 02a 11.5 · H2 02b 14.1 · **P2** 16.4 |
| 03 | H1 03a 19.3 · M1 03b 22.6 · **P3** 25.4 |
| 04 | M2 04a 28.4 · H2 04b 31.8 |
| 05 | H2 05a 35.4 · 05b 37.7 · 05c 40.2 (Vids) · **P5** 44.2 |
| 06 | M1 06a 47.6 · 06b 51.1 · **P6** «Una tienda abierta para todos.» 60.5 (entra con el teléfono de la mano) |
| 07 | M1 07a 63.5 · 07b 66.2 |
| 08 | H1 08a 73.4 · 08b 76.6 |
| 09 | M2 09a 82.9 · **P9** 86.4 (en el acercamiento al aro) |
| 10 | H1 10a 91.0 (Vids) · H2 10b 93.6 (Vids) · **P10** «Cada pedido, una ilusión que llega.» 97.5 |
| 11 | M2 11a 101.2 (Vids) · H1 11b 104.7 (Vids) · **P11** «Con grandes socios a nuestro lado.» 108.0 |
| 12 | brindis H1 12c 110.3 + M2 12d 110.42 (Vids; terminan en 111.9, justo antes del choque de copas) · M1 12a 112.65 (Vids) · H2 12b 115.05 (Vids) · **P12** Jori «Vamos por más…» 118.5 |

Ninguna toma se pisa con otra (salvo el brindis, que es a propósito). Hay voz en **91 s de los 120** (76 %); los respiros largos son 55.2–60.5 s (pantallas de autogestión), 68–73 s (mapa) y 78.6–82.9 s (aro y tarjeta).

## Decisiones mías para que todo quepa (se cambian en la tabla `LINEAS`)
1. **Quedan fuera tres tomas:** `01c` (H1 «¡Y todavía nos falta brindar por varias cosas!»: no cabe antes de P1; el brindis ya lo cierra la escena 12), `PFA` (Jori «Nuevas formas de comprar»: repite 08b «nuevas alternativas para pagar») y `09b` (M2 «¡Más oportunidades para nuestros compradores!»: choca con P9, que cae en el acercamiento al aro).
2. **La escena 12 iba sobrecargada** (más de 10 s de habla en 10 s): Jori cierra solo con «Vamos por más…» (la toma se corta en su pausa interna, a 1.45 s, con un fundido de 90 ms), porque «en 2027» ya lo dicen el brindis y el rótulo de 114–120 s.
3. **P1 cruza el corte de 10 s** (8.45–11.14): «Mira…» en la copa y «un mundo cabe en una pantalla» al abrirse la tableta.
4. Las tomas con gesto de susurro (apertura, P1, P5, P9) llevan −2/−3 dB; el brindis, +1.5 dB.
5. Las tomas ya existentes (apertura, P10, P11, P6) son las de la v4, sin regenerar.

## Qué hay que oír (Alan) — no se ha escuchado nada
- **Que las cuatro voces no se parezcan entre sí ni a Jori.** Midiendo el tono medio (aproximado, por autocorrelación), las tomas de Vids de H2 salen ≈ 20 % más agudas que las de AI Studio (≈ 168 Hz contra ≈ 138 Hz): comparar `05c`, `10b` y `12b` con `05a`, `05b` y `02b`. Con M1, H1 y M2 la medición no concluye.
- **`12a`** salió de Vids con la voz «Sov», no Cleo: pendiente regenerar en AI Studio después de las 2:00 del 15 dic (`PARTE_J`, solo esa línea).
- **Ritmo:** `07b`, `08b` y `09a` pudieron salir apuradas (reintento); `05c` y `10b` son las más largas (3.8 y 3.7 s).
- **Densidad:** H2 habla cuatro veces seguidas de 31.8 a 44 s (04b, 05a, 05b, 05c) y de 11.5 a 35 s casi no hay silencio. Si se siente muy apretado, lo primero que se quita es una toma de la conversación (02b, 04b o 05b), y los puentes de Jori P2 y P3.
- Las cifras y las marcas no se dicen en ninguna toma (solo «2026» y «2027»); salen en pantalla.

## Verificado y no verificado
**Verificado:** el stem y el video con voz miden 120.000 s (ffprobe: 2880 cuadros H.264, AAC 48 kHz estéreo); ningún cuadro de audio en el tope; el RMS por toma queda entre −23 y −19.8 dBFS (los −23 son los susurros); sin choques entre tomas; la línea de tiempo dibujada coincide con la tabla de colocación.
**No verificado:** cómo suenan (tono, actuación, empalme entre voces, naturalidad del recorte de P12, reverb), la sincronía fina con los rótulos y los golpes de la música (no existe todavía la pista), y que las voces de Vids empaten con las de AI Studio.

## Sigue
Música (pista larga de Vids o `PARTE_L`), efectos (copas, destellos, golpes de puente), mezcla final a −14 LUFS con ducking y revisión a oído de Alan.

## Ajuste del 15 dic (al colocar los efectos)
Al medir el corte base para los efectos apareció que **el choque de copas cae en 112.0–112.2 s** (y vuelve a chocar hacia 112.55, 113.45, 114.15 y 114.8 s) y que **el corte al plano abierto es a 116.6 s**. El brindis hablado (`12c`/`12d`) estaba en 116.7 s, cuando las copas ya bajaron. Quedó así: `12c`/`12d` a 110.3 s (terminan en 111.85–111.97 s, justo antes del choque), `12a` a 112.65 s, `12b` a 115.05 s y, un poco antes, `11b` a 104.7 s y `P11` a 108.0 s. Siguen sin pisarse (salvo el brindis). Se volvieron a generar el stem, el video de prueba y las mezclas con música. Por oír: que «¡Salud!» y el tintineo se sientan como una sola acción.
