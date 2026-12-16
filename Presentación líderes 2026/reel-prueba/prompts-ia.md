# Prompts de IA para el reel (Flow y Vids)

**Para qué:** generar los planos de ambiente (en Flow) y la música (en Vids) con el plan Pro de Google,
para integrarlos en el reel de prueba.
**Entrega:** en [clips-ia/](./clips-ia/), con los nombres exactos que se indican abajo.
**Imagen de partida:** [fuente/assets/bg.jpg](./fuente/assets/bg.jpg), el fondo del template de Vallarta
(1920 × 1080).

---

## Flow: ajustes comunes a los cuatro clips

- **Modo:** *Frames to Video*.
- **Primer fotograma:** `bg.jpg`. Último fotograma: solo en los clips que lo indiquen.
- **Formato:** 16:9 horizontal.
- **Modelo:** Veo 3.1.
  - Primero, *Fast* para probar.
  - Si el resultado te gusta y te alcanzan los créditos, repite la versión final en *Quality*.
- **Salidas por prompt:** 2, para poder elegir.
- **Descarga:** en 1080p (*upscale*) si está disponible; si no, 720p.
- **Marca de agua:** la marca visible de Veo del plan Pro no importa; se recorta al montar.
- **Audio:** el audio que genere Veo no se usa.

**Orden de prioridad, si los créditos no alcanzan:** 01, luego 06, luego 05 y al final 00.

### 01-intro.mp4 · Escena 01 (0–3 s), detrás del logo

Solo primer fotograma (`bg.jpg`), 8 s.

```
Cinematic abstract opening shot for a premium technology keynote. Starting from this exact deep navy and teal aurora background, a single ultra-thin luminous light filament enters from the left edge and glides slowly to the right edge along a very gentle diagonal, crossing just below the center of the frame. The filament has a warm white core with a soft gold glow (#EFB84E) and leaves a faint trail of teal (#3FA1A0) and lavender (#6174F5) light that slowly dissolves into the aurora. Tiny floating light particles drift upward. Camera: very slow, smooth push-in, no shake, no cuts. The center of the frame stays calm and slightly darker as negative space for a logo. Lighting: soft, elegant, high contrast, subtle bloom. Style: minimal, corporate, photoreal light, natural motion blur. Keep the exact color palette of the background image. No text, no letters, no numbers, no logos, no people, no faces, no hands, no devices, no user interface, no rainbow lens flares, no purple or magenta neon. No music, no voices.
```

### 06-cierre.mp4 · Escena 06 (27–30 s), detrás del logo y del lema

Primer **y** último fotograma: `bg.jpg`, para que el clip termine exactamente en el fondo del
template. 8 s.

```
Cinematic abstract closing shot for a premium technology keynote. Starting and ending on this exact deep navy and teal aurora background. Faint particles and soft streaks of light drift inward from the edges toward the center of the frame. Around the middle of the clip, a single thin horizontal line of warm gold light (#EFB84E) with a white-hot core appears slightly below the center and expands smoothly toward the left and right edges, then gently fades, leaving a soft glow, and the scene settles back into the calm aurora. The center of the frame stays clear as negative space for a logo and a tagline. Camera: locked-off, perfectly still, no cuts. Style: minimal, elegant, corporate, subtle bloom. Keep the exact color palette of the background image. No text, no letters, no numbers, no logos, no people, no faces, no devices, no user interface, no purple or magenta neon. No music, no voices.
```

### 05-ecosistema.mp4 · Escena 05 (22–27 s), detrás de la web, la TV, Internet y la app

Solo primer fotograma (`bg.jpg`), 8 s. Los tres nodos coinciden con la posición de los iconos del
reel: TV a la izquierda, Internet arriba y la app a la derecha.

```
Cinematic abstract technology background for a premium keynote. Over this exact deep navy and teal aurora background, thin glowing connection lines slowly draw themselves from the center of the frame outward, linking to three brighter light nodes: one on the left side at mid-height, one at the top center, and one on the right side at mid-height. Smaller secondary nodes and faint lines form a delicate constellation network around the edges of the frame. Soft pulses of white-gold light (#EFB84E) travel along the lines from the center toward the nodes; the lines glow in teal (#3FA1A0) and lavender (#6174F5). The central area of the frame, about half of its width and half of its height, stays mostly empty and dark as negative space. Camera: locked-off or extremely slow push-in, no rotation, no shake, no cuts. Style: minimal, elegant, corporate, subtle bloom, shallow depth of field on distant particles. Keep the exact color palette of the background image. No text, no letters, no numbers, no logos, no icons, no people, no devices, no user interface, no planet or globe, no purple or magenta neon. No music, no voices.
```

### 00-ambiente.mp4 · Fondo vivo de las escenas 02 a 04 (3–22 s), en bucle

Primer **y** último fotograma: `bg.jpg`, para que el bucle no se note. 8 s.

```
Seamless ambient loop for a premium technology keynote. Starting and ending on this exact deep navy and teal aurora background. The aurora light breathes very slowly: soft teal and lavender glows drift and swirl gently like silk under water, with a few tiny light particles floating upward. Motion is subtle and continuous, low contrast; nothing draws attention. Camera: locked-off, no zoom, no cuts. The first and last frames must match the image exactly. Keep the exact color palette of the background image. No text, no letters, no logos, no people, no devices, no user interface, no new objects, no purple or magenta neon. No music, no voices.
```

---

## Vids: música

- **Dónde:** en Vids, en la opción de generar música con IA (Lyria 3).
- **Duración:** 30 s. Si no deja fijarla exacta, más larga: se recorta al montar.
- **Instrumental**, sin voz.
- **Versiones:** 2 o 3.
- **Exportación:** en audio si Vids lo permite. Si solo exporta video, exporta el MP4: se extrae el
  audio.

```
Instrumental music for a 30-second premium technology brand video, modern corporate keynote style. Tempo 120 BPM, 4/4, key of D major. Structure: 0 to 3 seconds: soft airy intro with a warm analog synth pad and delicate shimmering bells, building anticipation. At 3 seconds: a clean downbeat enters with a subtle electronic pulse, light modern percussion and a warm bassline; confident and optimistic. From 3 to 22 seconds: a steady, elegant groove with gentle rising arpeggios, adding a new layer every few seconds without getting busy. At 22 seconds: a short riser that lifts into a brighter, fuller section with wide synth chords. At 27 seconds: one final resolving hit, then let the last chord ring out and fade naturally by 30 seconds. Clean, polished mix. No vocals, no lyrics, no spoken words, no sound effects, no dramatic trailer drums, no EDM drop.
```

Los cortes del reel caen en 3, 9, 15, 22 y 27 s. A 120 BPM todos coinciden con un tiempo del compás,
así que la música se puede ajustar a las escenas aunque Lyria no respete los tiempos al segundo.

---

## Escenas humanas en Flow (fotorrealistas)

**Para qué:** las escenas H1 (él compra, 0–4 s) y H2 (ella vende, 23–27 s) de la línea narrativa con
presencia humana.
**Método:** primero se genera una imagen fija fotorrealista y después se anima con *Frames to Video*.
La imagen es lo que decide si la persona parece real. Si una cara o unas manos se ven raras, se
regenera la imagen, no el video.

**Ajustes:**
- **Imágenes:** 16:9, en la generación de imagen de Flow. Si no aparece, en la app de Gemini.
- **Video:** Veo 3.1 en ***Quality*** (no en *Fast*), 1080p, 2 salidas.

**Entrega:** en `clips-ia/`, con los nombres `h1-imagen.png`, `h1-a.mp4` / `h1-b.mp4`, `h2-imagen.png` y
`h2-a.mp4` / `h2-b.mp4`.

### Imagen H1 · él compra (h1-imagen)

```
Photorealistic documentary photograph, over-the-shoulder shot from behind and slightly to the right of a Mexican man in his early thirties sitting on a gray fabric sofa in a lived-in apartment in Mexico City at night. He wears a simple dark t-shirt, short dark hair, natural stubble. A silver laptop rests on his lap; the laptop screen is clearly visible and bright, showing an online store with a dark top navigation bar, a white search field and a large red promotional banner below it. Warm light from a floor lamp on the left, the cool glow of the laptop lighting his cheek and hands softly. Background slightly out of focus: bookshelf, a plant, a window with city lights. Shot on a 35mm full-frame camera, 35mm lens, f/1.8, shallow depth of field, natural color grading, real skin texture, subtle film grain, candid moment, not posing, not looking at the camera. No text overlays, no readable logos, no watermarks, no extra fingers, no plastic or airbrushed skin, no CGI look.
```

### Video H1 · entrada a la pantalla (h1-a / h1-b)

*Frames to Video*:
- **Primer fotograma:** `h1-imagen`.
- **Último fotograma:** [fuente/assets/h1-ultimo-fotograma.jpg](./fuente/assets/h1-ultimo-fotograma.jpg),
  que es la home real del Shop a pantalla completa.

```
Photorealistic documentary footage. Starting from this exact image of a man on his sofa at night with his laptop. He stays almost still, breathing naturally, a small relaxed smile as he looks at the screen. The camera slowly pushes in over his shoulder toward the laptop screen, then accelerates smoothly in one continuous move until the laptop screen fills the entire frame and becomes exactly the final image. Natural warm lamp light and cool screen glow, shallow depth of field, subtle handheld feel, fine film grain. Keep his face, clothes, the sofa and the room consistent with the first image. No talking, no text overlays, no logos, no cuts, no morphing of the person, no plastic skin, no CGI look. No music, no voices.
```

### Imagen H2 · ella vende (h2-imagen)

```
Photorealistic documentary photograph of a Mexican woman in her late thirties, owner of a small furniture and home decor workshop in Guadalajara, standing at a wooden work table in her workshop during the day. She wears a denim apron over a light blouse, hair tied back, natural minimal makeup. She holds a smartphone in one hand at chest height, looking down at it with a calm, focused expression. Around her: handmade wooden furniture, a shelf with ceramic pieces, rolls of kraft paper and three neatly packed cardboard boxes ready to ship, without any logos or text. Soft natural daylight from a large window on the right, dust particles visible in the light. The phone screen faces away from the camera. Shot on a 35mm full-frame camera, 50mm lens, f/2, shallow depth of field, natural color grading, real skin texture, fine film grain, candid moment, not posing, not looking at the camera. No text overlays, no readable logos, no watermarks, no extra fingers, no plastic or airbrushed skin, no CGI look.
```

### Video H2 · la venta (h2-a / h2-b)

*Frames to Video*:
- **Primer fotograma:** `h2-imagen`.
- **Último fotograma:** vacío.

```
Photorealistic documentary footage. Starting from this exact image of a woman in her furniture workshop holding her phone. Her phone lights up softly with a notification; she reads it for a moment, then a genuine, warm smile slowly appears and she lifts her eyes from the phone, proud and a little surprised, looking toward the window, not at the camera. Minimal natural movement, gentle breathing. The camera slowly dollies in toward her, shallow depth of field, soft natural daylight with dust particles, fine film grain. Keep her face, hands, clothes and the workshop consistent with the first image. The phone screen stays facing away from the camera. No talking, no text overlays, no logos, no cuts, no morphing, no plastic skin, no CGI look. No music, no voices.
```

**En la edición:**
- **Notificación.** En H2 se superpone una notificación «Nuevo pedido» diseñada con la interfaz del
  Shop, flotando junto al celular. La pantalla real del celular no se ve.
- **Tratamiento común.** Las personas, los clips de Veo y la interfaz llevan el mismo grano y la misma
  corrección de color.

## Encargo para el agente de Claude in Chrome

Si el trabajo lo hace el agente de la extensión, en el panel lateral de Chrome, se le pegan estos dos
encargos, uno por herramienta. Antes del de Flow hay que adjuntarle `bg.jpg` en el chat.

**Flow:**

```text
Eres mi asistente en Google Flow (labs.google/flow), en la pestaña que ya tengo abierta con mi cuenta del plan Google AI Pro. Tu tarea es generar 4 clips de video con Veo y descargarlos.

Reglas:
- No compres nada, no cambies el plan ni la configuración de la cuenta y no aceptes términos nuevos. Si Flow pide cualquiera de esas cosas, detente y pregúntame.
- Copia cada prompt exactamente como está, sin traducirlo, resumirlo ni "mejorarlo".

Imagen de partida: te adjunto bg.jpg (fondo azul marino y turquesa, 1920x1080). Súbela una sola vez a Flow y reutilízala como fotograma en los cuatro clips.

Ajustes para cada clip:
- Modo: Frames to Video (se elige en el menú que por defecto dice Text to Video).
- Formato: 16:9 horizontal.
- Modelo: Veo 3.1 Fast.
- Salidas: 2 por prompt.

Haz los clips en este orden. Antes de cada uno, mira los créditos que quedan; si no alcanzan para el siguiente, detente y dime cuántos quedan.

CLIP 1 · 01-intro
- Primer fotograma: bg.jpg. Último fotograma: vacío.
- Prompt: "Cinematic abstract opening shot for a premium technology keynote. Starting from this exact deep navy and teal aurora background, a single ultra-thin luminous light filament enters from the left edge and glides slowly to the right edge along a very gentle diagonal, crossing just below the center of the frame. The filament has a warm white core with a soft gold glow (#EFB84E) and leaves a faint trail of teal (#3FA1A0) and lavender (#6174F5) light that slowly dissolves into the aurora. Tiny floating light particles drift upward. Camera: very slow, smooth push-in, no shake, no cuts. The center of the frame stays calm and slightly darker as negative space for a logo. Lighting: soft, elegant, high contrast, subtle bloom. Style: minimal, corporate, photoreal light, natural motion blur. Keep the exact color palette of the background image. No text, no letters, no numbers, no logos, no people, no faces, no hands, no devices, no user interface, no rainbow lens flares, no purple or magenta neon. No music, no voices."

CLIP 2 · 06-cierre
- Primer fotograma: bg.jpg. Último fotograma: bg.jpg.
- Prompt: "Cinematic abstract closing shot for a premium technology keynote. Starting and ending on this exact deep navy and teal aurora background. Faint particles and soft streaks of light drift inward from the edges toward the center of the frame. Around the middle of the clip, a single thin horizontal line of warm gold light (#EFB84E) with a white-hot core appears slightly below the center and expands smoothly toward the left and right edges, then gently fades, leaving a soft glow, and the scene settles back into the calm aurora. The center of the frame stays clear as negative space for a logo and a tagline. Camera: locked-off, perfectly still, no cuts. Style: minimal, elegant, corporate, subtle bloom. Keep the exact color palette of the background image. No text, no letters, no numbers, no logos, no people, no faces, no devices, no user interface, no purple or magenta neon. No music, no voices."

CLIP 3 · 05-ecosistema
- Primer fotograma: bg.jpg. Último fotograma: vacío.
- Prompt: "Cinematic abstract technology background for a premium keynote. Over this exact deep navy and teal aurora background, thin glowing connection lines slowly draw themselves from the center of the frame outward, linking to three brighter light nodes: one on the left side at mid-height, one at the top center, and one on the right side at mid-height. Smaller secondary nodes and faint lines form a delicate constellation network around the edges of the frame. Soft pulses of white-gold light (#EFB84E) travel along the lines from the center toward the nodes; the lines glow in teal (#3FA1A0) and lavender (#6174F5). The central area of the frame, about half of its width and half of its height, stays mostly empty and dark as negative space. Camera: locked-off or extremely slow push-in, no rotation, no shake, no cuts. Style: minimal, elegant, corporate, subtle bloom, shallow depth of field on distant particles. Keep the exact color palette of the background image. No text, no letters, no numbers, no logos, no icons, no people, no devices, no user interface, no planet or globe, no purple or magenta neon. No music, no voices."

CLIP 4 · 00-ambiente
- Primer fotograma: bg.jpg. Último fotograma: bg.jpg.
- Prompt: "Seamless ambient loop for a premium technology keynote. Starting and ending on this exact deep navy and teal aurora background. The aurora light breathes very slowly: soft teal and lavender glows drift and swirl gently like silk under water, with a few tiny light particles floating upward. Motion is subtle and continuous, low contrast; nothing draws attention. Camera: locked-off, no zoom, no cuts. The first and last frames must match the image exactly. Keep the exact color palette of the background image. No text, no letters, no logos, no people, no devices, no user interface, no new objects, no purple or magenta neon. No music, no voices."

Cuando termine cada generación:
1. Revisa las 2 versiones. Descarta una si tiene texto, letras, logos, personas u objetos que no se pidieron.
2. Descarga en MP4 las que estén bien. Si hay opción de 1080p (upscale) y solo cuesta créditos, úsala mientras queden créditos para los clips pendientes; si no, descarga en 720p.
3. Descarga en este orden: 01-intro, 06-cierre, 05-ecosistema, 00-ambiente.

Al terminar, dame una tabla con: clip, versión (a o b), nombre exacto del archivo descargado, resolución y créditos restantes. Si algo falló, dime en qué paso y por qué.
```

**Vids:**

```text
Eres mi asistente en Google Vids (vids.google.com) con mi cuenta del plan Google AI Pro. Tu tarea es generar una pista de música instrumental con IA (Lyria) y descargarla.

Reglas: no compres nada ni cambies la configuración de la cuenta. Si te pide pagar o aceptar términos nuevos, detente y pregúntame. Copia el prompt exactamente como está.

Pasos:
1. Crea un video nuevo en blanco llamado "Música reel Totalplay Shop".
2. Abre la opción de generar música con IA. Duración: 30 segundos; si no se puede fijar exacta, la más cercana por encima.
3. Usa este prompt: "Instrumental music for a 30-second premium technology brand video, modern corporate keynote style. Tempo 120 BPM, 4/4, key of D major. Structure: 0 to 3 seconds: soft airy intro with a warm analog synth pad and delicate shimmering bells, building anticipation. At 3 seconds: a clean downbeat enters with a subtle electronic pulse, light modern percussion and a warm bassline; confident and optimistic. From 3 to 22 seconds: a steady, elegant groove with gentle rising arpeggios, adding a new layer every few seconds without getting busy. At 22 seconds: a short riser that lifts into a brighter, fuller section with wide synth chords. At 27 seconds: one final resolving hit, then let the last chord ring out and fade naturally by 30 seconds. Clean, polished mix. No vocals, no lyrics, no spoken words, no sound effects, no dramatic trailer drums, no EDM drop."
4. Si se pueden, genera 2 versiones.
5. Pon la pista en el video y descárgala: en MP3 o WAV si hay descarga de audio; si no, descarga el video en MP4.

Al terminar, dime el nombre exacto de cada archivo descargado y su duración.
```

**Escenas humanas (H1 y H2).** Antes de pegar el encargo, hay que adjuntar en el chat
`fuente/assets/h1-ultimo-fotograma.jpg`.

```text
Eres mi asistente en Google Flow (labs.google/flow), en la pestaña que ya tengo abierta con mi cuenta del plan Google AI Pro. Tu tarea es crear dos escenas con personas fotorrealistas: primero una imagen fija de cada una y después un video a partir de esa imagen. Al final descargas todo.

Reglas:
- No compres nada, no cambies el plan ni la configuración de la cuenta y no aceptes términos nuevos. Si aparece algo de eso, detente y pregúntame.
- Copia cada prompt exactamente como está, sin traducirlo, resumirlo ni "mejorarlo".
- Límite de generaciones: como máximo 2 intentos por imagen y 1 generación (con 2 salidas) por video. No reintentes más sin preguntarme.
- Antes de cada video, mira los créditos. Los videos van en Veo 3.1 Quality; si no alcanzan los créditos para Quality, detente y pregúntame antes de usar Fast.

Archivo adjunto: h1-ultimo-fotograma.jpg (la página real de la tienda a pantalla completa). Lo usarás como último fotograma del video H1.

PASO 1 · Imagen H1
- Genera una imagen en Flow (si Flow no permite generar imágenes, ábrela en gemini.google.com en otra pestaña y genérala ahí), formato 16:9, con este prompt: "Photorealistic documentary photograph, over-the-shoulder shot from behind and slightly to the right of a Mexican man in his early thirties sitting on a gray fabric sofa in a lived-in apartment in Mexico City at night. He wears a simple dark t-shirt, short dark hair, natural stubble. A silver laptop rests on his lap; the laptop screen is clearly visible and bright, showing an online store with a dark top navigation bar, a white search field and a large red promotional banner below it. Warm light from a floor lamp on the left, the cool glow of the laptop lighting his cheek and hands softly. Background slightly out of focus: bookshelf, a plant, a window with city lights. Shot on a 35mm full-frame camera, 35mm lens, f/1.8, shallow depth of field, natural color grading, real skin texture, subtle film grain, candid moment, not posing, not looking at the camera. No text overlays, no readable logos, no watermarks, no extra fingers, no plastic or airbrushed skin, no CGI look."
- Revisa el resultado con ojo crítico: descártalo si la cara, las manos o los dedos se ven deformes, si la piel parece de plástico o si hay texto o logos legibles. Si se descarta, haz un segundo intento (máximo).
- Descarga la imagen elegida.

PASO 2 · Video H1
- Modo Frames to Video, 16:9, Veo 3.1 Quality, 2 salidas.
- Primer fotograma: la imagen H1 elegida. Último fotograma: el adjunto h1-ultimo-fotograma.jpg.
- Prompt: "Photorealistic documentary footage. Starting from this exact image of a man on his sofa at night with his laptop. He stays almost still, breathing naturally, a small relaxed smile as he looks at the screen. The camera slowly pushes in over his shoulder toward the laptop screen, then accelerates smoothly in one continuous move until the laptop screen fills the entire frame and becomes exactly the final image. Natural warm lamp light and cool screen glow, shallow depth of field, subtle handheld feel, fine film grain. Keep his face, clothes, the sofa and the room consistent with the first image. No talking, no text overlays, no logos, no cuts, no morphing of the person, no plastic skin, no CGI look. No music, no voices."
- Descarga en 1080p las salidas que se vean reales (sin deformaciones en la cara o las manos, sin que la persona se transforme a mitad del clip).

PASO 3 · Imagen H2
- Igual que el paso 1 (16:9, máximo 2 intentos, mismo criterio de revisión), con este prompt: "Photorealistic documentary photograph of a Mexican woman in her late thirties, owner of a small furniture and home decor workshop in Guadalajara, standing at a wooden work table in her workshop during the day. She wears a denim apron over a light blouse, hair tied back, natural minimal makeup. She holds a smartphone in one hand at chest height, looking down at it with a calm, focused expression. Around her: handmade wooden furniture, a shelf with ceramic pieces, rolls of kraft paper and three neatly packed cardboard boxes ready to ship, without any logos or text. Soft natural daylight from a large window on the right, dust particles visible in the light. The phone screen faces away from the camera. Shot on a 35mm full-frame camera, 50mm lens, f/2, shallow depth of field, natural color grading, real skin texture, fine film grain, candid moment, not posing, not looking at the camera. No text overlays, no readable logos, no watermarks, no extra fingers, no plastic or airbrushed skin, no CGI look."
- Descarga la imagen elegida.

PASO 4 · Video H2
- Modo Frames to Video, 16:9, Veo 3.1 Quality, 2 salidas.
- Primer fotograma: la imagen H2 elegida. Último fotograma: vacío.
- Prompt: "Photorealistic documentary footage. Starting from this exact image of a woman in her furniture workshop holding her phone. Her phone lights up softly with a notification; she reads it for a moment, then a genuine, warm smile slowly appears and she lifts her eyes from the phone, proud and a little surprised, looking toward the window, not at the camera. Minimal natural movement, gentle breathing. The camera slowly dollies in toward her, shallow depth of field, soft natural daylight with dust particles, fine film grain. Keep her face, hands, clothes and the workshop consistent with the first image. The phone screen stays facing away from the camera. No talking, no text overlays, no logos, no cuts, no morphing, no plastic skin, no CGI look. No music, no voices."
- Descarga en 1080p las salidas que se vean reales.

Al terminar, dame una tabla con: escena (H1 o H2), tipo (imagen o video), versión, nombre exacto del archivo descargado, y por qué descartaste alguna. Dime también los créditos que quedaron.
```

Lo que descargue el agente queda en `~/Downloads`. Desde ahí se renombra y se mueve a `clips-ia/`.

## Entrega

En `clips-ia/`:

| Archivo | Qué es |
|---|---|
| `01-intro.mp4` | Escena 01 |
| `06-cierre.mp4` | Escena 06 |
| `05-ecosistema.mp4` | Escena 05 |
| `00-ambiente.mp4` | Fondo en bucle de las escenas 02 a 04 |
| `musica.mp3` (o `.wav` / `.mp4`) | Pista de 30 s |

Si hay varias versiones de un mismo clip, se añade `-a`, `-b`, etc. al nombre
(`01-intro-a.mp4`); se elige la mejor al montar.
