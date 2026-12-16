# Guion de voz · Video principal v5

**Qué es:** la locución del video de 74 s. Es el hilo conductor: ella cuenta su día en primera persona, y
solo al final entra una voz de marca con el lema.
**Herramienta:** Gemini TTS, decidido por Alan el 13 nov (ElevenLabs sale caro).
**Orden de trabajo:** primero se cierra la voz y después la música. La música se genera al final, sobre
la voz ya colocada.
**Estado (13 nov, 12:05):** la voz está generada y colocada en
[../video-v5-74s-voz.mp4](../video-v5-74s-voz.mp4). Falta que Alan la revise al oído y el visto bueno de
Jess al guion, porque son textos nuevos.

## Archivos

| Archivo | Qué es |
|---|---|
| [video-v5-voz-guia.mp4](./video-v5-voz-guia.mp4) | La v5 con una **voz guía** (voces Paulina y Eddy de la Mac). Es robótica a propósito: solo sirve para revisar en qué momento entra cada frase |
| [lineas.json](./lineas.json) | Cada frase con su número, segundo de entrada, segundo límite, voz y texto, tal como se planeó para la voz guía |
| [ella.wav](./ella.wav) | La voz de ella, generada por Alan en AI Studio con Gemini 3.8 Flash TTS y la voz prediseñada Zuri (las 14 frases de corrido) |
| [marca.wav](./marca.wav) | La voz de marca, generada igual |
| [cortes.json](./cortes.json) | **Dónde se corta cada frase** en `ella.wav` y `marca.wav`, y en qué segundo del video entra |
| [voz-v5-74s.wav](./voz-v5-74s.wav) | La pista de voz completa de 74 s, a −16 LUFS, lista para mezclar con la música |

## Quién habla

- **Ella** (frases 01 a 14): mujer mexicana de unos 30 años. Voz cálida, cercana y natural, como si se lo
  contara a una amiga, con una sonrisa al hablar. Ritmo pausado. Nada de tono de locutora.
- **Marca** (frase 15): voz mexicana grave, segura y elegante, de locutor premium. Ritmo lento, con
  silencio entre las tres frases.

## Las frases

Cada frase se genera en su propio archivo, porque así se puede mover en el corte sin volver a
generarla. «Entra» es el segundo del video en el que empieza; tiene que terminar antes de «Límite».

| # | Entra | Límite | Escena | Texto | Estilo (para Gemini, en inglés) |
|---|---|---|---|---|---|
| 01 | 0.6 | 5.3 | Ella en el auto | Entre el trabajo, la casa y la familia… siempre me falta algo. | `warm and intimate, slightly tired but smiling, unhurried` |
| 02 | 6.4 | 9.9 | Logo | Hasta que encontré Totalplay Shop. | `warm, a small smile of relief, unhurried` |
| 03 | 11.0 | 14.4 | Mensaje | Todo lo que busco, en un solo lugar. | `warm and confident, gentle emphasis on "un solo lugar"` |
| 04 | 16.4 | 19.4 | Buscador | Escribo lo que quiero… y aparece. | `playful, a little amazed on "y aparece"` |
| 05 | 20.3 | 23.0 | Espacio para marcas | Las ofertas de mis marcas favoritas. | `bright and happy, natural` |
| 06 | 24.2 | 27.8 | Espacios patrocinados | Lo que ya había visto, me lo vuelve a recordar. | `amused and pleasantly surprised, conversational` |
| 07 | 29.0 | 32.9 | Tiendas oficiales y marcas | Tiendas oficiales en las que confío. | `calm and reassured, sincere` |
| 08 | 34.1 | 36.8 | Servicios | Mis servicios, como el streaming. | `relaxed and cozy, natural` |
| 09 | 38.0 | 41.8 | Entrega en 45 min | Y la comida o el súper, en 45 minutos. | `delighted, light emphasis on "45 minutos"` |
| 10 | 43.4 | 46.2 | Celulares | Y como siempre lo traigo conmigo… | `casual and warm, trailing off` |
| 11 | 46.4 | 49.2 | Búsqueda en el celular | lo busco desde donde esté. | `casual and confident` |
| 12 | 50.6 | 52.9 | Producto patrocinado | Comparo… elijo… | `thoughtful, slow, small pause between words` |
| 13 | 53.2 | 54.2 | Justo antes del clic | y listo. | `short, satisfied, decisive` |
| 14 | 61.0 | 65.5 | La familia | Hoy lo elegí. Hoy lo disfrutamos en casa. | `emotional and proud, soft smile, slow` |
| 15 | 66.3 | 73.0 | Cierre (marca) | Totalplay Shop. Más formas de descubrir. Más oportunidades de compra. | `confident premium brand announcer, slow, a pause after each sentence` |

**Silencios que importan:**
- Entre la frase 13 y el clic de «Comprar ahora» (54.3 s) no hay nada. Ese hueco lo llena la música.
- De 56.4 a 61 s la familia aparece sin voz: es el momento del golpe de la música.

**Números en el texto:** «45 minutos» se escribe con cifra; si Gemini lo lee raro, se cambia a
«cuarenta y cinco minutos».

## Cómo se genera con Gemini TTS

Según la documentación de Google (aistudio.google.com/docs/speech-generation, consultada el 13 nov):
- **Modelo recomendado:** `gemini-3.8-flash-tts`, el de mejor calidad y actuación. Detecta solo el idioma
  y el español está soportado.
- **Acento:** la documentación pide no ponerlo en el estilo. Para el acento mexicano se usa una voz diseñada
  (*Voice design*), describiéndola como arriba, o una voz prediseñada que suene mexicana.
- **Voces prediseñadas para probar:**
  - para ella: Sulafat (*Warm*), Achernar (*Soft*), Vindemiatrix (*Gentle*), Aoede (*Breezy*);
  - para la marca: Gacrux (*Mature*), Algieba (*Smooth*), Charon (*Informative*).

  Los nombres no dicen si la voz es de mujer o de hombre: hay que escucharlas.
- **El estilo** va en el campo `style` de cada frase (columna de la tabla). Las pausas cortas se pueden
  marcar dentro del texto con `<short pause>`.
- **Costo:** la página de precios indica nivel gratuito para `gemini-3.8-flash-tts`. Esto viene de un
  resumen de la página, así que hay que comprobarlo en AI Studio antes de generar.

**Dos formas de hacerlo:**
1. **Por la API (recomendada):** Alan crea una clave en AI Studio y la guarda en `.env.local` como
   `GEMINI_API_KEY`. La clave nunca se pega en el chat. Con ella, el agente genera las 15 frases con la
   misma voz, prueba variantes y las coloca en el video.
2. **A mano en AI Studio** (aistudio.google.com/generate-speech): se genera cada frase con el texto y el
   estilo de la tabla, se descarga y se deja en esta carpeta como `voz-01.wav` … `voz-15.wav`.

## Para pegar en AI Studio (decisión de Alan, 13 nov: la genera a mano)

En lugar de 15 generaciones se hacen **dos**: todo lo de ella de una vez, para que la voz no cambie entre
frases, y el cierre de marca aparte. El agente corta después cada frase por los silencios y la coloca en
su segundo. Si una frase sale con la emoción equivocada, se regenera solo esa.

**Dónde:** aistudio.google.com/generate-speech, modelo **Gemini 3.8 Flash TTS** si aparece en la lista, en
modo de una sola voz.

### 1. Ella

- **Voz:** prueba primero solo la primera frase con Sulafat, Achernar, Vindemiatrix y Aoede, y quédate con
  la que suene más mexicana y cálida. Si AI Studio deja diseñar la voz, usa esta descripción: «Mujer
  mexicana de unos 30 años, de la Ciudad de México. Voz cálida, cercana y natural, con una sonrisa al
  hablar».
- **Estilo:**

```text
Warm, intimate and natural, like telling a close friend about her day. Smiling while she speaks. Unhurried, with a clear pause between paragraphs. Not a radio announcer.
```

- **Texto:**

```text
Entre el trabajo, la casa y la familia... siempre me falta algo.

Hasta que encontré Totalplay Shop.

Todo lo que busco, en un solo lugar.

Escribo lo que quiero... y aparece.

Las ofertas de mis marcas favoritas.

Lo que ya había visto, me lo vuelve a recordar.

Tiendas oficiales en las que confío.

Mis servicios, como el streaming.

Y la comida o el súper, en cuarenta y cinco minutos.

Y como siempre lo traigo conmigo... lo busco desde donde esté.

Comparo... elijo... y listo.

Hoy lo elegí. Hoy lo disfrutamos en casa.
```

- **Se guarda como** `voz/ella.wav`.

### 2. Marca

- **Voz:** prueba Gacrux, Algieba y Charon, y quédate con la más grave y segura.
- **Estilo:**

```text
Confident premium brand announcer. Deep, warm and elegant. Slow, with a pause after each sentence.
```

- **Texto:**

```text
Totalplay Shop. Más formas de descubrir. Más oportunidades de compra.
```

- **Se guarda como** `voz/marca.wav`.

## v6 · Cambios tras la presentación del 13 nov

- **La frase de marca cambia:** «Totalplay Shop. Más formas de descubrir. Todo lo que buscas, en un solo
  lugar.» Sale «Más oportunidades de compra». Alan la regeneró a la 1:13 PM: [marca-v6.wav](./marca-v6.wav). Se partió en
  tres para acortar sus pausas (ver `cortes-v6.json`, frases 15a, 15b y 15c).
- **Sin la escena del mensaje** (3.7 s menos): la frase 03 de ella entra a los 9.05 s, sobre el logo, y todas
  las demás desde la 04 entran 3.7 s antes. Los segundos nuevos están en [cortes-v6.json](./cortes-v6.json) y
  la pista en [voz-v6.wav](./voz-v6.wav).

## Cómo quedó colocada

- **El diseño de voz de AI Studio es de pago,** así que se usaron voces prediseñadas, con el acento pedido
  en el estilo.
- **Las frases se cortaron por sus pausas** (`silencedetect` de ffmpeg). No hay transcripción automática en
  la Mac; la correspondencia de cada trozo con su frase se dedujo por la duración y hay que confirmarla al
  oído.
- **Ajustes frente a la tabla de arriba:**
  - la frase 04 entra a los 16 s, para que «y aparece» coincida con el desplegable del buscador;
  - la 13, «y listo.», entra a los 53.85 s y termina con el clic en «Comprar ahora»;
  - la 15 entra a los 65.95 s, con el logo.
- **El cierre se re-cronometró a la voz:** «Más formas de descubrir.» entra a los 68 s y «Más
  oportunidades de compra.» a los 70.45 s, cuando se dicen. La firma «Una experiencia de Totalplay»
  entra a los 71.3 s.
- **Para rehacer la pista:** con `cortes.json` se recorta cada frase (`atrim`), se coloca con `adelay` y se
  normaliza a −16 LUFS.

## Después de la voz

1. Se colocan las frases en el video, se ajustan los cortes si alguna cambia de duración y se revisa con
   Alan.
2. Se genera la música sobre la voz: base sin letra mientras ella habla y el estribillo cantado solo en el
   golpe de la familia (56.4 s).
3. Mezcla: la voz a −16 LUFS, la música 8–10 dB por debajo cuando ella habla, y efectos de sonido
   (tecleo, globos, carruseles, clic de compra).
