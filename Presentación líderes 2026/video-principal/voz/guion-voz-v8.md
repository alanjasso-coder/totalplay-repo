# Guion de voz · v8 (rápida, ~46 s)

**Por qué:** la retro del 13 nov dijo que el video es muy lento y que va a aburrir. La v8 se corta al compás de la
música (105 BPM, 2.29 s por compás) y baja a ~46 s. Las dos voces se regeneran con más energía y menos palabras.
**Dónde:** AI Studio → Playground → Gemini 3.8 Flash TTS, con las mismas voces de antes (Zuri para ella y la de
hombre para la marca).
**Archivos:** guardar como `voz/ella-v8.wav` y `voz/marca-v8.wav`.

## 1. Ella

**Estilo:**

```text
Mexican Spanish, Mexico City accent. Upbeat, energetic and warm, smiling, a little fast, excited but not shouting. Short pause between lines.
```

**Texto** (cada línea es un momento del video; se corta por las pausas):

```text
Entre el trabajo y la casa, siempre me falta algo.

¡Hasta que encontré Totalplay Shop!

Escribo lo que quiero... ¡y aparece!

Ofertas de mis marcas favoritas,

lo que ya había visto,

tiendas oficiales,

mis servicios,

¡y el súper en cuarenta y cinco minutos!

Y desde mi cel,

lo busco donde esté,

comparo,

¡y listo!

¡Hoy ya lo disfrutamos en casa!
```

## 2. Marca

**Estilo:**

```text
Mexican Spanish, neutral Mexican accent. Confident, upbeat premium brand announcer. Warm and energetic, medium-fast pace, short pauses.
```

**Texto:**

```text
Totalplay Shop. Más formas de descubrir. Todo lo que buscas, en un solo lugar.
```

Tiene que durar unos 5 s; si sale más larga, regenerarla pidiendo «faster».

## Dónde cae cada línea

| # | Texto | Escena | Hueco (s) |
|---|---|---|---|
| 1 | Entre el trabajo y la casa, siempre me falta algo. | Ella en el auto | 0.3–3.3 |
| 2 | ¡Hasta que encontré Totalplay Shop! | Logo | 3.5–5.6 |
| 3 | Escribo lo que quiero… ¡y aparece! | Buscador de la laptop | 5.9–9.0 |
| 4 | Ofertas de mis marcas favoritas, | Espacio para marcas | 9.2–11.3 |
| 5 | lo que ya había visto, | Espacios patrocinados | 11.5–14.6 |
| 6 | tiendas oficiales, | Tiendas oficiales y marcas | 14.8–16.8 |
| 7 | mis servicios, | Servicios | 17.0–19.1 |
| 8 | ¡y el súper en cuarenta y cinco minutos! | Entrega en 45 min | 19.3–22.6 |
| 9 | Y desde mi cel, | Entran los celulares | 22.9–25.0 |
| 10 | lo busco donde esté, | Búsqueda en el celular | 25.2–28.5 |
| 11 | comparo, | Producto patrocinado | 28.6–30.8 |
| 12 | ¡y listo! | Ficha y clic en «Comprar ahora» | 30.9–33.1 |
| 13 | ¡Hoy ya lo disfrutamos en casa! | La familia | 36.5–39.8 |
| 14 | Totalplay Shop. Más formas de descubrir. Todo lo que buscas, en un solo lugar. | Cierre | 40.0–45.3 |

Entre 33.1 y 36.5 s no hay voz: es el clic, el silencio de la música y el golpe del estribillo con la familia.
