# Prompts de Flow · Personas del video principal

**Para qué:** las dos escenas con personas que faltan en el video de 1 minuto. Él, en el sofá con la
laptop, ya existe: es el clip H1 del reel de prueba.
**Hecho:** 2026-11-12.

## La historia

| Momento | Quién | Qué pasa |
|---|---|---|
| 0–6 s | **Él** (clip H1) | Descubre el Shop en su laptop, de noche |
| 26–29 s | **Ella** (M1) | De camino a casa, en el asiento trasero de un auto, compra desde su celular y sonríe |
| 51–55 s | **Ella con su familia** (M2) | Ya en casa, estrenan su nueva pantalla Samsung de 85" |

**Lo que une las escenas:**
- **La misma mujer en M1 y M2.** La imagen de M2 se genera usando la de M1 como referencia.
- **La pantalla de M2 enseña la misma imagen** que la ficha de la Samsung 85": ondas de color verde,
  azul y naranja.
- **Las luces de la calle de M1** dan solas los reflejos azul y magenta del PDF de Anabel.

**Cómo entra y sale cada una en el video:**
- **M1:** la cámara se acerca al celular hasta que su luz llena el cuadro, y de ahí se pasa por corte
  a los tres celulares.
- **M2:** entra con un destello después del clic en «Comprar ahora». Las cintas de luz, que se añaden
  con código, envuelven a la familia y se convierten en el logo.

## Encargo para el agente de Claude in Chrome

Se pega tal cual en el panel de la extensión, con Flow abierto. No hay que adjuntar nada.

```text
Eres mi asistente en Google Flow (labs.google/flow), en la pestaña que ya tengo abierta con mi cuenta del plan Google AI Pro. Tu tarea es crear dos escenas con personas extremadamente realistas: primero una imagen fija de cada una y después un video a partir de esa imagen. Al final descargas todo.

Reglas:
- No compres nada, no cambies el plan ni la configuración de la cuenta y no aceptes términos nuevos. Si aparece algo de eso, detente y pregúntame.
- Copia cada prompt exactamente como está, sin traducirlo, resumirlo ni "mejorarlo".
- Límite: como máximo 2 intentos por imagen y 1 generación (con 2 salidas) por video. No reintentes más sin preguntarme.
- Antes de cada video, mira los créditos. Los videos van en Veo 3.1 Quality; si no alcanzan para Quality, detente y pregúntame antes de usar Fast.

Criterio para aceptar una imagen o un video (revísalo con ojo crítico, como un director de fotografía):
- Las caras, las manos y los dedos se ven humanos y naturales (cinco dedos por mano, sin deformaciones).
- La piel tiene textura real, no parece plástico ni de videojuego.
- No hay texto, letras ni logos legibles en ningún lado (pantallas, cajas, letreros).
- En los videos, las personas no cambian de cara ni de ropa a mitad del clip.
Si no cumple, descártalo y usa el otro intento.

PASO 1 · Imagen M1 (ella en el auto)
- Genera una imagen en Flow, formato 16:9 (si Flow no permite generar imágenes, hazlo en gemini.google.com en otra pestaña), con este prompt: "Photorealistic documentary photograph inside the back seat of a car driving through Mexico City at night. A Mexican woman in her mid thirties, shoulder-length dark wavy hair, small gold earrings, wearing a camel coat over a light knit sweater, sits by the window holding a smartphone with both hands at chest height, looking down at it with a soft, genuine half-smile. The phone screen faces her; from the camera we only see its edge and the cool glow it casts on her face and fingers. Through the side window behind her, out-of-focus city lights, street lamps and shop signs create soft bokeh in warm amber, deep blue and magenta tones, with faint reflections on the glass. Camera placed on the opposite back seat, eye level, three-quarter view of her face. Natural mixed lighting: cool phone glow on her face, passing warm street light on her hair. Shot on a full-frame cinema camera, 35mm lens, f/1.8, shallow depth of field, natural color grading, real skin texture with pores, fine film grain, candid moment, not posing, not looking at the camera. Natural hands with five fingers each. No readable text, no logos, no watermarks, no plastic or airbrushed skin, no CGI look."
- Revisa con el criterio de arriba y descarga la imagen elegida.

PASO 2 · Video M1
- Modo Frames to Video, 16:9, Veo 3.1 Quality, 2 salidas.
- Primer fotograma: la imagen M1 elegida. Último fotograma: vacío.
- Prompt: "Photorealistic documentary footage. Starting from this exact image of a woman in the back seat of a car at night looking at her phone. The car is moving smoothly: soft city lights and colored reflections in amber, blue and magenta slide continuously across the window and gently across her face. She scrolls with her thumb, pauses, and a warm, genuine smile slowly appears as she finds something she likes; then she taps the screen once. The camera slowly and smoothly pushes in toward the phone in her hands, ending close on the glowing edge of the phone and her fingers, the screen light filling more of the frame. Subtle natural car motion, gentle breathing, shallow depth of field, fine film grain. Keep her face, hair, clothes and the car interior consistent with the first image. The phone screen never shows readable content, only a soft glow. No talking, no text overlays, no logos, no cuts, no morphing, no extra fingers, no plastic skin, no CGI look. No music, no voices."
- Descarga en 1080p las salidas que cumplan el criterio.

PASO 3 · Imagen M2 (ella con su familia, en casa)
- Genera la imagen en 16:9 usando la imagen M1 elegida como imagen de referencia (en Flow, añádela como ingrediente o referencia; si no se puede, hazlo en gemini.google.com adjuntando la imagen M1). Tiene que ser LA MISMA mujer: misma cara, mismo pelo. Prompt: "Photorealistic documentary photograph of the same woman from the reference image, now at home at night in a warm, modern Mexican living room. She sits on a large light-gray sofa with her husband (Mexican man, late thirties, short dark hair, casual sweater) and their eight-year-old daughter between them. In front of them, mounted on the wall, a very large new flat-screen TV has just been turned on and shows a vivid abstract image of flowing colorful liquid waves in green, blue and orange, with no text and no logos. An opened, plain brown cardboard box, the size of the TV, leans against the wall beside it, with no printing. The family looks at the screen, faces in three-quarter view lit by the soft cool glow of the TV and warm light from a floor lamp; the girl leans forward excited, the parents smile. Camera behind and slightly to the side of the sofa at shoulder height, showing their faces in profile and the TV. Shot on a full-frame cinema camera, 35mm lens, f/2, shallow depth of field, natural color grading, real skin texture, fine film grain, candid moment, not posing, not looking at the camera. Natural hands. No readable text, no logos, no watermarks, no plastic or airbrushed skin, no CGI look."
- Además del criterio de arriba, comprueba que la mujer se parece claramente a la de M1. Descarga la imagen elegida.

PASO 4 · Video M2
- Modo Frames to Video, 16:9, Veo 3.1 Quality, 2 salidas.
- Primer fotograma: la imagen M2 elegida. Último fotograma: vacío.
- Prompt: "Photorealistic documentary footage. Starting from this exact image of a family on their sofa at night in front of their new large TV. The colorful abstract image on the TV flows slowly and brightens, filling the room with soft moving light. The girl points at the screen and laughs; the woman leans back, looks at her husband and shares a warm, proud smile; he puts his arm around her. Natural, small movements, gentle breathing. The camera slowly pulls back and rises slightly, revealing more of the cozy living room and the opened box beside the TV. Warm lamp light and cool TV glow, shallow depth of field, fine film grain. Keep the faces, clothes and room consistent with the first image. The TV never shows text or logos. No talking, no text overlays, no cuts, no morphing, no extra fingers, no plastic skin, no CGI look. No music, no voices."
- Descarga en 1080p las salidas que cumplan el criterio.

Nombres para las descargas (renómbralas si Flow lo permite; si no, dime el nombre con el que quedó cada una): m1-imagen, m1-a, m1-b, m2-imagen, m2-a, m2-b.

Al terminar, dame una tabla con: escena (M1 o M2), tipo (imagen o video), versión, nombre exacto del archivo descargado, y por qué descartaste alguna. Dime también los créditos que quedaron.
```

Lo que descargue el agente queda en `~/Downloads`. Desde ahí se renombra y se mueve a
`video-principal/clips-ia/`.
