# Prompt de música · Video principal v5 (con voz)

**Para qué:** la música del video de 74 s, que ya lleva la voz de Gemini
([video-v5-74s-voz.mp4](./video-v5-74s-voz.mp4)). Sustituye a [prompt-musica-v3.md](./prompt-musica-v3.md),
que estaba escrito para 60 s y sin locución.
**Hecho:** 2026-11-13.

## La regla de oro: la música no le pisa la voz

Ella habla casi todo el video. Por eso:
- **Hasta los 56 s la música va sin letra:** solo base, gritos cortos («¡eh!») y voces cortadas sin palabras.
- **El estribillo cantado entra solo en el golpe de la familia** (56 s), donde no hay voz.
- **Silencio de un segundo justo después del clic en «Comprar ahora»** (54.3 s).
- **Al final, una salida tranquila** para que se entienda la voz de marca.

## Qué pedir

- **Dónde:** en **Google Vids**, como las pistas anteriores. Si en AI Studio te aparece un modelo de música
  (Lyria) en el Playground, usa allí la versión con tiempos. Según la documentación de Google, Lyria acepta
  marcas de tiempo y letra en español, pero no dice si tiene nivel gratuito: si pide facturación, quédate
  con Vids.
- **Cuántas:** 2 o 3 versiones de unos 75 s.
- **Dónde guardarlas:** en `video-principal/musica/`.
- **El corte se ajusta a la música:** ninguna herramienta respeta los segundos al pie de la letra. Se elige la
  mejor versión y se mueve la música, o se recorta, para que sus golpes caigan en los del video.

## Prompt para Vids

```text
Bold, edgy Latin urban track for a 75-second brand video with a woman narrating over it: reggaeton dembow rhythm fused with modern electronic production, 100 BPM.
Important: until 56 seconds keep it instrumental, with no sung lyrics, only short wordless vocal chops and crowd shouts ("¡eh!"), leaving space for the narrator's voice.
0–5 s: dark, tense intro with a filtered 808 bass and a soft riser that ends in one hard hit at 5 s.
5–15 s: airy, atmospheric pads with a light dembow pulse, low energy.
15 s: the full dembow groove enters, punchy but sparse, mid energy.
15–42 s: steady groove with a small fill every 8 bars, no lead melody.
42 s: energy lift with brighter synths, claps and a crowd chant "¡eh!".
42–54 s: build up, rising tension.
54.5 s: sudden full stop, one second of silence.
56 s: massive drop, euphoric and proud: a confident young Mexican female singer sings the hook loud in Spanish: "Todo lo que buscas, en un solo lugar".
61–66 s: the drop continues a little lower and without vocals.
66 s: final big hit, then a calm and elegant outro with pads and a soft beat, no vocals, fading out by 74 s.
Daring, festive, premium and urban, like a big sports-brand ad in Latin America. Not orchestral, no piano, no classical strings.
```

## Alternativa de Alan: melodic techno, ajustado a los tiempos de la v5

Alan propuso el 13 nov un prompt de melodic techno instrumental de 60 s, con el drop a los 38 s. Se ajustó a
la v5: 75 s, el ritmo entra con la laptop (15 s), no hay melodía principal mientras ella habla, el corte
va después del clic (54.5 s) y el drop entra con la familia (56 s). Que sea instrumental ya no es problema:
la parte humana la pone la voz.

```text
Dark, epic melodic techno instrumental for a premium brand ad with a narrator speaking over it, about 75 seconds, 124 BPM, minor key.
0-5 s: dark atmospheric intro, deep evolving pads, distant reverb textures and a soft riser that ends in one hard hit at 5 s.
5-15 s: a hypnotic synth arpeggio slowly filtering open over the pads, no drums yet.
15 s: a driving four-on-the-floor kick enters with a pulsing rolling bassline and tight hi-hats.
15-42 s: steady, hypnotic groove at medium energy, sparse in the midrange to leave room for the narrator, no lead melody.
42-54 s: tension builds with layered analog synths, rising white-noise risers and snare rolls.
54.5-56 s: sudden breakdown, everything drops out, near silence.
56-61 s: massive euphoric drop with a huge emotional synth lead, wide supersaw chords and powerful sub bass, big and heroic.
61-66 s: the drop continues a little lower, without the lead.
66 s: one final hard hit, then the pads and arpeggio fade out to silence by 74 s.
Cinematic, hypnotic, emotional and grand, like a festival main-stage visual show. Polished, wide stereo mix.
Instrumental only: no vocals, no lyrics, no spoken words. No guaracha, no dembow, no reggaeton, no Latin percussion, no piano, no orchestral strings.
```

## Prompt para Lyria en AI Studio (con marcas de tiempo)

```text
Bold, edgy Latin urban track, reggaeton dembow fused with modern electronic production, 100 BPM, 75 seconds. Premium, festive and daring, like a big sports-brand ad in Latin America. Not orchestral, no piano, no classical strings.
[0:00 - 0:05] Intro: dark and tense, filtered 808 bass, soft riser, one hard hit at 0:05.
[0:05 - 0:15] Atmosphere: airy pads, light dembow pulse, low energy, instrumental.
[0:15 - 0:42] Groove: full dembow beat, punchy but sparse, mid energy, no lead melody and no lyrics, small fill every 8 bars.
[0:42 - 0:54] Build: brighter synths, claps, crowd chant "¡eh!", rising tension, no lyrics.
[0:54 - 0:56] Stop: sudden full stop, silence.
[0:56 - 1:01] [Chorus] Massive drop, euphoric. A confident young Mexican female singer sings loud in Spanish: "Todo lo que buscas, en un solo lugar".
[1:01 - 1:06] Drop continues a little lower, instrumental.
[1:06 - 1:15] Outro: final big hit at 1:06, then calm, elegant pads and a soft beat, instrumental, fade out.
```

## Los golpes del video con voz

| Segundo | Qué pasa | Qué pide a la música |
|---|---|---|
| 0–5 | Ella en el auto; habla de 0.6 a 5.1 s | Intro oscura y baja |
| 5.0 | Destello y logo | Golpe |
| 15.0 | Entra la laptop | Entra el ritmo completo |
| 16–42 | Recorrido; ella habla en cada parada | Ritmo estable, sin melodía ni letra |
| 42.2 | Entran los celulares | Sube la energía |
| 54.3 | Clic en «Comprar ahora» | Silencio total (54.5–55.5) |
| 56.4 | Destello y entra la familia | El gran golpe con el estribillo cantado |
| 61–63.5 | Ella: «Hoy lo elegí. Hoy lo disfrutamos en casa.» | Baja un poco, sin letra |
| 65.9 | Logo final; habla la voz de marca hasta 72.9 s | Golpe final y salida tranquila |
| 74 | Fin | Silencio |

## Después

Con la pista elegida:
- se ajusta el arranque para que sus golpes caigan en los del video;
- se mezcla con la voz, con la música 8–10 dB por debajo cuando alguien habla;
- se añaden efectos: tecleo, globos, carruseles y clic de compra.
