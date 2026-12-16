# Prompt para Claude en Chrome · Flow, Veo, Vids y Lyria

**Fecha:** 2026-12-11. Se pega tal cual en el panel de Claude del Chrome que tiene la cuenta de Alex
(Google AI Pro). Claude Code recoge después los archivos descargados y hace el montaje.

**Qué no lleva a propósito:** cifras, nombres de socios ni datos del negocio. Esa cuenta usa los
chats para entrenar modelos, y las cifras, los logos y las pantallas los monta Claude Code después.

---

```
Eres mi operador en el navegador. Esta sesión de Chrome tiene la cuenta de Google de mi compañero Alex con Google AI Pro. Quiero que uses SOLO las herramientas de IA de Google para producir los materiales de un video corto de fin de año (60 s, 16:9). Tú no editas el video: generas, descargas y reportas. El montaje final lo hace otra herramienta.

REGLAS (no negociables)
- Solo trabaja en Flow (labs.google/fx/tools/flow), Gemini, Google Vids y las herramientas de música y voz de Google que encuentres. No abras Gmail, Drive, Calendar ni nada más de esta cuenta.
- No compres, no mejores el plan, no agregues créditos, no aceptes términos ni consentimientos nuevos, no cambies ajustes de la cuenta. Si algo pide pago, upgrade, captcha, verificación o aceptar algo, PARA y pregúntame.
- No publiques ni compartas ningún proyecto. Déjalos privados.
- No escribas en los prompts nada del negocio: ni cifras, ni nombres de empresas o marcas, ni nombres de personas. Todo texto, logo, cifra y pantalla se agrega después, así que NINGÚN clip debe llevar letras, logos ni marcas visibles.
- Descarga solo lo que generes para este proyecto, con los nombres de abajo, a la carpeta de Descargas.
- Antes de gastar créditos: dime el saldo y cuánto cuesta cada generación. Primero UNA prueba barata (modelo rápido, 1 resultado) del clip C01 y espera mi visto bueno. Si el saldo baja de 30 %, para y avísame.

PASO 0 · INVENTARIO (sin generar nada todavía)
En Flow, Gemini y Vids, dime: qué modelos de video hay (Veo 3.x rápido y calidad), duración y resolución máximas por clip con este plan, si el clip sale con audio y si se puede apagar, cuántos créditos hay y cuánto cuesta cada opción, si Flow permite empezar desde una imagen o usar un clip como referencia para mantener a los personajes. Dónde hay generación de música (Lyria) y de voz (narración) en esta cuenta, con su duración máxima. Responde con una tabla corta.

ESTILO DE TODOS LOS CLIPS
Navidad mexicana premium, cálida y festiva. Paleta: rojo intenso brillante, rojo oscuro y dorado, con blanco. Luz cálida, profundidad de campo corta, bokeh dorado, aspecto de comercial de cine. Personas adultas, diversas, naturales, nada caricaturesco, sin Santa Claus. Cámara lenta y suave. Siempre añade: no text, no letters, no logos, no watermark, no subtitles, no distorted hands, no extra fingers. Formato 16:9, la mejor resolución disponible, 8 s por clip (o lo máximo permitido). Sin voces ni música: a lo mucho ambiente leve.

CLIPS (en este orden de prioridad)
C01_posada: Cinematic Mexican Christmas posada party at night: decorated tree, papel picado banners, paper lanterns, string lights, poinsettias. Four colleagues (two women, two men, ages 28 to 45, casual festive clothes) stand at a table and raise cups of ponche in a toast, laughing warmly. Rich red and gold palette, shallow depth of field, golden bokeh, slow dolly-in, premium commercial look.
C02_chispa: Abstract premium background: deep glossy crimson space with floating golden particles and soft light flares; a single bright golden spark grows and bursts into shimmering dust; slow camera push; luminous and elegant; feels loopable.
C06_cierre: The same four colleagues from the first clip, wide shot, cheering as golden confetti and sparkles rain down under string lights; the camera slowly pulls back and the scene dissolves into glowing golden particles on a rich red background, leaving a clean empty area in the center.
C03_escaparates: Stylized 3D miniature storefronts of different kinds (boutique, bakery, tech store, florist, restaurant) floating in a glossy red space; golden lines of light connect them one by one forming a network; the camera glides along; blank signs; festive but elegant 3D render look.
C04_entregas: Stylized 3D cardboard boxes with golden ribbons glide along curved golden light paths over a softly glowing red abstract map surface, with many small lights; the last box arrives at a warm front door at Christmas night; premium and festive.
C05_fondo-socios: Elegant abstract background of dark red frosted glass panels with golden bokeh and slow floating light particles, subtle sweeping highlights; the center stays clean and empty.
C07_pedido: A young woman at home on a Christmas evening opens a delivered cardboard box and smiles at the gift inside; close-up of hands and smile; warm lights and a blurred tree behind; cinematic.
Para que los cuatro personajes se parezcan entre C01 y C06, usa la opción de Flow de partir de un cuadro del C01 como imagen de referencia (si existe). Si un clip sale mal, repítelo una vez con el prompt ajustado y avísame; no gastes en más intentos.

VOZ EN OFF (en español de México; es una voz de marca, no imites a ninguna persona real)
Tono: cálido, seguro, cercano; ni locutor de radio ni infantil. La primera frase casi en susurro y la energía crece hasta la última. Las líneas se generan por separado, con pausa natural, para que yo las ubique:
1) «2026. Lo construimos juntos.»
2) «Sumamos aliados…»
3) «…y crecimos.»
4) «Abrimos las puertas a todo México.»
5) «Con grandes socios a nuestro lado.»
6) «Vamos por más… ¡en 2027!»
Busca la mejor opción de voz disponible (Gemini, AI Studio o la narración de Vids) y dime cuál es. Prueba la línea 1 con dos voces (una femenina y una masculina) y espera mi elección antes de generar el resto. Entrega WAV o MP3, un archivo por línea: VO_01.wav … VO_06.wav.

MÚSICA (Lyria u otra herramienta de música de Google; sin voz cantada)
Prompt: Instrumental festive yet premium Christmas-season corporate celebration cue, exactly 60 seconds, 4/4 at exactly 120 BPM (30 bars). Warm Latin-pop pulse, nylon guitar, soft marimba, sleigh bells and warm synth pads with a touch of electronic sparkle. Near silence with a soft shimmer for the first half second, a rising riser to a big hit with drums and brass at 3 seconds, a short breath with only a soft pulse between 6.5 and 8.5 seconds, then a steady four-on-the-floor build from 9 seconds with a sparkling bell run around 13.5 seconds, a clear peak between 42 and 47 seconds, a slightly lighter bright texture from 47 to 53.5 seconds with chimes, a short moment of tension at 53.5 seconds, a final big hit at 54 seconds, and a long reverb tail through 60 seconds that fades into a quiet shimmer so the track can loop. No vocals.
Si la herramienta solo da 30 s, genera dos pistas de 30 s (la segunda con el golpe final a los 24 s) y únelas, siempre a 120 BPM. Dame 2 o 3 opciones y dime el tempo real de cada una. Nombres: MUS_A.mp3, MUS_B.mp3, MUS_C.mp3.

VIDS
Úsalo solo para: (a) generar clips con Veo si Flow se queda sin créditos, y (b) ver sus opciones de voz. No armes el montaje final en Vids.

REPORTE (después de cada tanda)
Tabla con: id del clip, herramienta y modelo, duración, resolución, créditos gastados, saldo restante, nombre del archivo descargado. Más una captura del contador de créditos. Dime qué salió bien, qué salió mal y qué necesitas de mí. No sigas con la siguiente tanda hasta que yo responda.
```
