# Cine v2 · plan para llevar el video a 4K (traspaso para otro agente)

> **Entrega 14/12/2026.** [Corte completo en 4K con IA](mezcla/cine_v2_v8k_completo_A_4K_IA.mp4). Se aplicó superresolución neuronal al máster v8k compuesto, con los mismos 3000 cuadros y la pista AAC idéntica. El texto que sigue conserva el [plan original y sus alternativas](#1-qué-se-pide). La validación quedó en el [changelog](<../../../changelog/2026-12-14_23-14_entrega-cine-v2-v8k-4k-con-ia.md>).

**Escrito:** 15 dic 2026, por Claude (Sonnet 5.5), para que otro agente (Codex u otro) lo retome y lo ejecute sin el historial de la conversación.
**Dueño de la decisión:** Alan Jasso (diseñador de producto en Multiplica, equipo de Totalplay Shop). Idioma de trabajo y de toda la documentación: **español**. Alan prefiere mensajes cortos y un punto a la vez.
**Estado:** *nada de esto se ha empezado.* Este documento es solo el plan. Antes de gastar créditos, instalar herramientas o lanzar renders largos, **pregunta a Alan** lo de la sección 9.

---

## 1. Qué se pide

Alan preguntó «¿qué harías para hacerlo 4K?». Se le respondió con el plan de abajo y pidió dejarlo documentado para que otro agente lo ejecute y elija entre las **tres opciones** (A, B, C) para el fondo. Entregable: una versión **3840×2160, 24 fps, 125.000 s, con el mismo audio** que la versión vigente.

Versión vigente en 1080p (la que hay que igualar en contenido): **v8k**.
- Con audio: `cine-v2/mezcla/cine_v2_v8k_completo_A_1080p.mp4` (1920×1080, 24 fps, 3000 cuadros, 125.000 s, ~174 MB).
- Sin audio: `cine-v2/graficos/cine_v2_graficos_faseB_v8k_1080p.mp4`.

Las rutas de este documento son relativas a `Presentación líderes 2026/Fin de año/` salvo que diga otra cosa.

## 2. El límite que condiciona todo (léelo primero)

**El fondo del video es 720p.** Todos los clips generados con Flow/Veo están en 1280×720; solo el clip B5 existe también en 1080p:

| Insumo | Resolución actual | ¿Alcanza para 4K? |
|---|---|---|
| `cine-v2/corte-base/cine_v2_corte_base_720p.mp4` (120 s, 2880 cuadros) | 1280×720 | **No.** Estirado 3× queda blando |
| Clips de origen en `cine-v2/bloques-A4b-B-C-D/` y `cine-v2/piloto-A/` (`CV2_*.mp4`) | 1280×720, salvo `CV2_B5_b6b3235d_1080p.mp4` (1920×1080) | No, salvo reescalado |
| Capa de textos, cifras y logos (`video-corto-40s/fuente/cine_v2.html`) | Se dibuja a 1920×1080 en un canvas | **Sí**, se puede dibujar a 3840×2160 (ver 5.1) |
| Logos (`video-corto-40s/fuente/assets/logos/*.png`) | 1400 px de ancho (el logo se muestra a ~220 px en 1080p) | Sí; `logo-shop.svg` es vector |
| Home del Shop en laptop (`assets/pantallas/home_d_ninja.png`, `home_d_ninja_navidad_v2.png`) | 2560 px de ancho (captura ×2) | Justo; en los momentos en que la laptop llena el cuadro conviene recapturar a ×3 |
| Landing de sellers (`landing_sellers_2x.png`) | 2560×9324 (Figma ×2) | Justo, igual que arriba |
| Home móvil (`movil_v.png` 1170×2532, `movil_h.png`, `movil_*_largo.png`) | ×3 (ya capturada a deviceScaleFactor 3) | Sí |
| Tabletas (`tableta_4x3.png` 2048×1534, `tableta_cuadrada.png`) | 2048 px | Sí (pantallas pequeñas en escena) |
| Banner navideño verde de Figma (`banner_navidad_figma_1x.png`) | 1280×794 (**1×**) | **No**; hoy se escala 2× con Lanczos. Ver 5.3 |

Consecuencia: «hacerlo 4K» tiene dos partes independientes: (1) que **mi capa** (textos, logos, pantallas compuestas) salga nítida a 4K —eso es mecánico— y (2) qué hacer con el **fondo** de 720p —eso es la decisión A/B/C.

## 3. Cómo está armado el video hoy (pipeline)

Plano secuencia de 125 s, 3000 cuadros a 24 fps. Capas, de abajo arriba:

1. **Corte base** (`cine-v2/corte-base/cine_v2_corte_base_720p.mp4`, 120 s, sin audio ni gráficos). Lo arma `cine-v2/fuente/armar_corte.py` desde los clips: A4b 0–34 s (sin el escaparate repetido, estirado 1.0635×, más una retención con destello) · B 34–66 s (con el logo tapado, ver `logo_patch.py`) · B5 66–72 s · C 72–100 s · D 100–120 s. Destellos de empalme (modo *screen*) en 9.15, 25.3 y 109.05 s. Trabaja a `W,H=1280,720`. Los cuadros 2880–2999 (120–125 s) **no vienen del clip**: el compositor retiene el último plano, y de 119.1 a 120.35 s lo desenfoca y oscurece (`BG_IN`).
2. **Pantallas en escena** (`cine-v2/fuente/componer_pantallas_v8j.py`, vigente; las versiones anteriores se conservan). Sobre cada dispositivo del clip (laptop, tabletas, teléfonos) se pega, en perspectiva, una captura real del Shop / de la alta de sellers, con cuadriláteros medidos por cuadro. Incluye «entrar a la pantalla» (zoom a la laptop), scroll de las páginas, vidrio (viñeta, banda de reflejo, esquinas redondeadas, muesca), grano, destellos (`FLASH`), mips con mezcla trilineal.
3. **Capa de textos, cifras y logos** (`video-corto-40s/fuente/cine_v2.html`, se renderiza con `video-corto-40s/fuente/render_cine_v2.mjs` a PNG con alfa por cuadro: `cine-v2/graficos/v8k/ov/oNNNN.png` + `activos.json`). Cada cuadro es una función del tiempo global (`window.seek(t)`).
4. **Audio**: `cine-v2/mezcla/cine_v2_mezcla_completo_v8c_A.wav` (125 s; voces + música A + efectos). **No cambia** con el 4K.
5. **Mux**: `ffmpeg … -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest`.

Flujo real de un render del tramo (cómo se ha hecho hasta la v8k): `componer_pantallas_v8j.py video <corte.mp4> <ov_dir> <salida.mp4> <f0> <f1>` en varios procesos en paralelo (tramos de ~70–250 cuadros), luego `ffmpeg -f concat -safe 0 -i lista.txt -c copy` y luego el mux. Ejemplos en `cine-v2/fuente/herramientas/render_por_tramos_ejemplo.sh` y `render_tramo_ejemplo_v8k.sh` (traen rutas del directorio temporal de esta sesión: adáptalas).

## 4. Las tres opciones para el fondo

Antes de elegir, **haz una prueba de 5 s** (por ejemplo 34–39 s, donde están la mesa y el teléfono, y 100–105 s, la mesa de socios) en 1080p vs. 4K con cada opción viable, y enséñasela a Alan.

### Opción A · Escalar 3× con Lanczos (gratis, rápida)
- Cómo: en el compositor basta cambiar `W,H=3840,2160` (la función `grab()` ya hace `scale=W:H:flags=lanczos` desde el clip de 720p). Opcional: `unsharp` suave y grano sintético a 4K para que el fondo no se vea «de plástico».
- Pros: cero costo, cero dependencias, no cambia el encuadre, el rastreo existente sigue valiendo.
- Contras: el fondo se ve blando; se nota sobre todo en bordes de laptop/teléfono y en texturas finas. El desenfoque de profundidad de campo que ya tiene el plano ayuda a disimularlo.

### Opción B · Reescalado con IA en local (horas de cómputo)
- Cómo: sacar los 2880 cuadros del corte base (PNG), pasarlos por un modelo de upscaling y reconstruir un corte base 4K sin pérdida (ver 6) que se pasa al compositor como `<corte.mp4>`.
- Candidatos (no instalados; **pide permiso a Alan antes de instalar nada**): `realesrgan-ncnn-vulkan` (código abierto; corre en Apple Silicon), Topaz Video AI (de pago), modelos de video con coherencia temporal tipo RealBasicVSR. Estimación **sin verificar**: 1–3 s por cuadro en GPU de Apple → 1–3 h por los 2880 cuadros.
- Pros: gana detalle real aparente; sin créditos de Flow.
- Contras: riesgo de parpadeo temporal y de texturas inventadas (caras, vidrio, bokeh); hay que revisar a oído y a ojo. Mitigación: modelo con coherencia temporal o procesar a 2× y escalar el resto con Lanczos; añadir grano uniforme al final.

### Opción C · Reescalar los clips originales en Flow y rehacer el corte base
- Cómo: en Flow, reescalar (upscale) cada clip `CV2_*` a 1080p/4K **si el plan de Alan lo permite** (no se ha verificado qué opciones tiene su plan ni su costo en créditos; el clip B5 ya se bajó en 1080p, así que al menos esa descarga existe). Volver a ejecutar `armar_corte.py` con `W,H=3840,2160` (o 1920×1080 y escalar el resto), actualizando `logo_patch.py` (parchea el logo que Veo dibuja; trabaja en coordenadas de 1280×720: escala sus coordenadas) y los destellos.
- Pros: es lo que mejor se ve.
- Contras: cuesta créditos; hay que volver a bajar y empalmar; **si el reescalado cambia aunque sea mínimamente el encuadre o la duración de un clip, hay que revisar el rastreo** (todos los cuadriláteros y esquinas de las pantallas están medidos sobre el 720p actual).

### Recomendación que se le dio a Alan
Paso 5 (mi capa a 4K) + fondo con **A**, y probar un tramo de 5 s en 1080p vs. 4K. Si el fondo se ve blando, subir a **C** para los planos clave (mesa de 34–39 s, laptop en «entrar a la pantalla», mesa de socios de 100–108 s) y dejar A en el resto. B queda como alternativa si C no es posible por créditos.

## 5. Qué hay que cambiar en mi capa para 4K (aplica a cualquier opción)

El factor de escala S = 2 respecto a 1080p (y 3 respecto a los 1280×720 de los cuadriláteros). **No sobrescribas nada**: crea archivos con sufijo nuevo (por ejemplo `componer_pantallas_v8k_4k.py`, `cine_v2_4k.html`, carpeta `graficos/v8k_4k/ov/`).

### 5.1 Capa de textos y logos (`cine_v2.html` → `render_cine_v2.mjs`)
- El canvas es de 1920×1080 (`const W = 1920, H = 1080`). Haz una copia (`cine_v2_4k.html`) con el canvas interno a 3840×2160, CSS a 1920×1080 y `ctx.scale(2,2)`; en `render_cine_v2.mjs` pon `deviceScaleFactor: 2` en `setViewport`. Chrome: `/Applications/Google Chrome.app`; Puppeteer: `puppeteer-core` ya está en `video-corto-40s/fuente/node_modules`. Para renders nuevos no uses npm/yarn: el proyecto usa **pnpm v11** (ver CLAUDE.md).
- **Trampa conocida del canvas:** `shadowBlur`, `shadowOffsetX/Y` y `ctx.filter` **no** se escalan con `ctx.scale`; hay que multiplicarlos por 2 a mano (hay muchos: halos, sombras de las tarjetas de logos, destellos del cierre). Busca `shadowBlur`, `shadowOffset`, `filter`, `createRadialGradient`/`createLinearGradient` con tamaños en px y revisa que todo se vea igual de grande que en 1080p.
- El renderizador por defecto usa `DUR=120`; la capa llega hasta el cuadro 2997 (cierre con logo). Renderiza con rango explícito `0 3000` o `DUR=125`.
- Salida: PNG RGBA 3840×2160 ≈ 2118 cuadros con contenido; el 1080p pesa 609 MB, así que cuenta ~2.5 GB.
- Comprobación: el bloque de socios (100.9–108.6 s) y el cierre (logo grande 117.9–125 s) son los más sensibles a la escala.

### 5.2 Compositor (`componer_pantallas_v8j.py` → copia 4K)
- Constantes: `W,H=1920,1080` → `3840,2160`; `K=1.5` (de coordenadas 1280×720 a píxeles) → `3.0`.
- **Unidades de los datos de geometría** (esto es lo que más fácil se rompe):
  - `quads_cine_v2_v8c.json` y `tel_mesa_v8d.json` (`quads`): en coordenadas de **1280×720** (× K).
  - `tel_mesa_v8d.json` (`desenfoque`): σ extra en **px de 1080p** (llega a ~7.6) → ×2.
  - `tel_mesa_v8j.json` (`q`, cuadros 826–945): esquinas en **px de 1080p** → ×2. `ar` (proporción aparente) no tiene unidades.
- **Constantes en píxeles del código** (están pensadas para 1080p; escálalas por S o por la altura): `mascara_pantalla(step=5, cap=34, dil=51)` y su ROI de ±70 px; en `dibujar_home` los σ de desenfoque (`hypot(0.95, sd)`, máscara `hypot(0.9, sd)`), `dil=9` en la salida y el dilatado de 1 px; el `GRAIN` (amplitud 0.011, matriz 6×H×W float32: a 4K son ~200 MB, ok); los radios de esquina como fracción de la altura (esos ya son relativos); las muescas (fracciones, relativas).
- **Recomendación sobre la geometría:** deja las **mediciones** (máscaras, esquinas, rastreo ECC) a 1080p tal como están validadas y escala solo al dibujar. Para las máscaras, súbelas con interpolación bicúbica + un desenfoque leve para que el borde no salga escalonado.
- Texturas: `AS = …/video-corto-40s/fuente/assets/pantallas/`. Las `mips()` se generan por ancho fijo (p. ej. `(320,640,1280)` y 2560 nativo): añade un nivel a 3840 si recapturas.
- **Recaptura recomendada** (solo lectura, home pública sin sesión) con `video-corto-40s/fuente/render_movil.mjs` / `render_movil_largo.mjs` (ya a `deviceScaleFactor: 3`) y un equivalente para laptop a ×3 (`render_dispositivos_v8.mjs` / `render_portal.mjs` son la base; lee cada uno antes de usarlo). Si recapturas la home en vivo, **el contenido cambiará** respecto al 14 dic (ofertas, banners, precios): usa solo la captura vieja (`home_d_ninja.png`) o pide a Alan que apruebe el contenido nuevo.
- Memoria y tiempo: cada cuadro 4K RGB uint8 pesa 25 MB y el compositor trabaja con varios float32 por cuadro. La máquina tiene 10 núcleos y 16 GB de RAM: prueba con 3–4 procesos en paralelo, no 7 como en 1080p (en 1080p, 750 cuadros tardaron ~3 min con 7 procesos; a 4K cuenta ~4× el cómputo por cuadro → **estimación sin verificar: 45–90 min el video completo**).

### 5.3 Banner navideño verde de Figma (1×)
Hoy: `banner_navidad_figma_1x.png` (nodo `3541:10992` del archivo de Figma `C3CXTEKITTvZQWXsqnwSg9`, frame «(B)-home-look-and-feel» `3541:10827`) se escala 2× con Lanczos y está empalmado en `home_d_ninja_navidad_v2.png`. A 4K se vería blando. Opciones: (a) pedir a Alan que exporte el nodo a 3× o 4× desde Figma y dejar el PNG en `assets/pantallas/`; (b) exportar con el MCP oficial de Figma (`use_figma` + `exportAsync` con escala; `get_screenshot` no sube de la resolución nativa); (c) la API REST de Figma con token (el token **nunca** se imprime ni se pasa por la línea de comandos: va por variable de entorno); (d) aceptar el borde suave. **Figma es solo lectura en este proyecto: no modifiques ningún frame.**

### 5.4 Cierre y empalmes
Los tramos se empalman con `-c copy`: todos los tramos deben salir con **los mismos parámetros de codificación** (códec, perfil, GOP) o el empalme falla/parpadea. Mide las costuras (ver 7).

## 6. Codificación y entrega

- Hoy: `libx264 -crf 16 -preset medium -pix_fmt yuv420p` (≈11 Mb/s, 174 MB en 1080p). A 4K cuenta ~4× (≈700 MB–1 GB). Codificadores disponibles en este `ffmpeg` (`/opt/homebrew/bin/ffmpeg`): `libx264`, `libx265`, `h264_videotoolbox`, `hevc_videotoolbox`, `prores_videotoolbox`.
- Sugerencia: **intermedio** de cada tramo en H.264 `-crf 14–16` (o ProRes si hay disco; hay ~300 GB libres) y **entrega** en H.264 4K (compatibilidad máxima: Teams, PowerPoint, proyector) y, si Alan quiere, una copia HEVC más pequeña. Mantén 24 fps, `yuv420p`, `-movflags +faststart`.
- Corte base 4K intermedio (opciones B y C): guárdalo como `cine-v2/corte-base/cine_v2_corte_base_4k.mp4` (2880 cuadros, sin pérdida visible, p. ej. `-crf 10` o ProRes) y pásalo al compositor como `<corte.mp4>`; `grab()` y el decodificador ya reescalan a `W×H` si hiciera falta.
- Mux final: el audio es `cine-v2/mezcla/cine_v2_mezcla_completo_v8c_A.wav`; `-c:a aac -b:a 256k -shortest`. **La duración debe ser exactamente 125.000 s y 3000 cuadros** (un mux anterior dio 124.9997 s y el reproductor mostró 2:04).
- Nombres de salida sugeridos (no pises los existentes): `cine-v2/graficos/cine_v2_graficos_faseB_v8k_4k.mp4` y `cine-v2/mezcla/cine_v2_v8k_completo_A_4k.mp4`.

## 7. Verificación (obligatoria antes de decir «listo»)

No des por hecho lo que no hayas ejecutado: reporta lo que viste, y di claramente lo que no pudiste ver.
1. `ffprobe`: 3840×2160, 24 fps, 3000 cuadros (`-count_frames`), duración 125.000 s, pista de audio de 125.000 s.
2. **Costuras** entre tramos: `cine-v2/fuente/herramientas/verificar_costuras.py <video>` (compara la diferencia media entre cuadros vecinos en cada múltiplo de 250; una costura sana se parece a sus vecinos; los picos conocidos del video son 1584, 1594–1596, 2799, 1388/1387 y 1536; si aparece otro, es una costura rota).
3. **Contra la v8k en 1080p**: reduce cuadros del 4K a 1920×1080 y compáralos con los mismos de `cine_v2_v8k_completo_A_1080p.mp4` (diferencia pequeña salvo donde el reescalado añade detalle). Cuadros de control: 100, 700, 760, 1000, 1300, 2000, 2400, 2610, 2900.
4. **Hojas de contacto y recortes a tamaño real (1:1)** de: logo y textos del cierre (117.9–125 s), bloque de socios (101–108 s), teléfono de la mesa (826–945, 34.4–39.4 s), laptop con banner verde y landing (43–54 s), laptop B4 (57.8–59.9 s), teléfono en la mano (60–66 s). Busca bordes escalonados, halos de sombra mal escalados, texto borroso y parpadeo.
5. Parpadeo temporal si usaste IA (opción B): compara tres cuadros consecutivos en una zona estática.
6. Revisión a oído/ojo: **nadie ha visto ni escuchado esta versión**; dilo en el reporte final.

## 8. Reglas del proyecto que hay que respetar (de `CLAUDE.md` y de lo acordado con Alan)

- **Todo se prueba en local. Desplegar/publicar no es tuyo.** No subas el video a ningún sitio.
- **Secretos:** nunca impresos ni por línea de comandos; por variable de entorno.
- **Nada destructivo sin confirmar.** No borres versiones viejas (las v5–v8k de `graficos/` y `mezcla/` son respaldo). Antes de sobrescribir, mira el destino.
- **No instales herramientas por tu cuenta** (upscalers, modelos, extensiones): pregunta a Alan y enséñale el comando exacto con su procedencia oficial.
- **Créditos / cuentas / descargas:** reescalar en Flow gasta créditos; no lo hagas sin que Alan lo apruebe. No crees cuentas.
- **pnpm v11**, nunca npm ni yarn.
- **Contenido en pantalla:** nunca escribir/decir «México» en los textos del video; nunca «sin intereses»; no mostrar Alsea; paleta `#A90008 #E0000A #720006 #F4C64E #DCA52C #FFFFFF` (+ `#24C9A9`), tipografía Manrope. Este plan **no cambia ningún texto ni cifra**.
- **Figma:** solo lectura (archivo `C3CXTEKITTvZQWXsqnwSg9`); no desacoples componentes ni edites frames.
- **No hagas commit** salvo que Alan lo pida (el repo tiene muchísimo sin versionar a propósito).
- **Protocolo de cambios:** al terminar, entrada en `changelog/` (formato en `changelog/README.md`; nombre `AAAA-MM-DD_HH-MM_slug.md`; las entradas de este hilo usan la fecha 2026-12-15) y secciones nuevas en `cine-v2/Gráficos (15 dic).md` («Cambios de la 4K») y en `Cine v2 · plan del video (guion largo en plano secuencia).md` (una «ronda» nueva).

## 9. Qué preguntar a Alan antes de empezar (una cosa a la vez, mensajes cortos)

1. **¿Dónde se va a proyectar?** (pantalla grande en la reunión de líderes → vale la pena el 4K; correo/Teams → el 1080p alcanza).
2. **¿Su plan de Flow permite reescalar y quiere gastar créditos?** (decide si existe la opción C).
3. **¿Puedes instalar una herramienta de upscaling en su Mac?** (decide si existe la opción B).
4. **Formato de entrega**: H.264 4K (recomendado), HEVC, ProRes.
5. **Recaptura de la home a ×3**: ¿vale el contenido de hoy o debe seguir la captura del 14 dic?

## 10. Entorno y trampas (las que ya nos mordieron)

- Máquina: macOS (Darwin 25), 10 núcleos, 16 GB RAM, ~300 GB libres. `ffmpeg` y `ffprobe` en `/opt/homebrew/bin/`.
- Python: el entorno que se usó (`venv-logos`) vive en un directorio temporal de la sesión y **puede haber desaparecido**: recrea uno con Python 3.9+ y `numpy`, `opencv-python`, `pillow`. Los scripts se lanzan con `python -I` (modo aislado): por eso empiezan con `sys.path.insert(0, <carpeta del script>)`.
- **`numpy` con `@` (matmul) dio resultados rotos en esta máquina**: usa `einsum` o `(a*b).sum()`. Antes de confiar, prueba con un caso conocido.
- zsh: un glob sin coincidencias aborta toda la cadena `&&`; el cwd y las variables **no** persisten entre llamadas de shell (usa rutas absolutas); `sed -i ''` (BSD). Las rutas llevan acentos y espacios (`Presentación líderes 2026/Fin de año/…`): entrecomíllalas siempre. Si un `python3 - <<EOF` con acentos da «Non-UTF-8 code», guarda el script en un archivo `.py` con `# -*- coding: utf-8 -*-` y lanza con `PYTHONUTF8=1`.
- El compositor genera cada tramo con **un solo proceso de ffmpeg decodificando** y otro codificando por tubería; un tramo con `f0` > 0 usa `-ss f0/24-0.004`. Los tramos no necesitan alinearse a 250, pero sí a cuadros enteros y mismos parámetros de codificación.
- `render_cine_v2.mjs`: modo `test` para capturas sueltas (`OUT=/ruta/ node render_cine_v2.mjs test 101.6,102.4`) y modo normal por rango. Para componer solo unos cuadros de prueba: `componer_pantallas_v8j.py frame <corte.mp4> <ov_dir> <t1,t2,…> <carpeta_salida>` (guarda `tSSS.mmm.png`).
- Hay dos carpetas de capa de textos: `cine-v2/graficos/v8c/ov/` (la completa, 2118 PNG) y `cine-v2/graficos/v8k/ov/` (184 PNG nuevos de los socios al centro + enlaces simbólicos a v8c para el resto). Si trabajas desde otra copia, comprueba que los enlaces resuelven.

## 11. Cosas abiertas que NO son de este trabajo (no las «arregles» sin que Alan lo pida)

- La etiqueta «PORTAL DE SELLERS» (capa de textos) entra a los 47.4 s, ~0.7 s antes de la landing.
- Cuadros 826–831 del teléfono de la mesa muestran la pantalla beige del clip (el fundido de todas las pantallas arranca a 34.62 s).
- La tableta de la izquierda de la mesa sigue estirada 1.3×.
- Pendientes de negocio y de voz: créditos activados, base del «+40 %», 200 mil vs. 202 mil pedidos, voz `12a`, créditos de la música, clip opcional C14, mezcla B sin rehacer. Borrar versiones viejas necesita confirmación de Alan.
- Ninguna versión se ha visto en movimiento ni escuchado a oído; el audio no se ha modificado desde la v8c.

## 12. Dónde está cada cosa (resumen)

| Qué | Dónde |
|---|---|
| Documentación de la capa de gráficos, por versión | `cine-v2/Gráficos (15 dic).md` |
| Plan general del video y rondas | `Cine v2 · plan del video (guion largo en plano secuencia).md` |
| Corte base y su documentación | `cine-v2/corte-base/`, `cine-v2/Corte base (15 dic).md`, `cine-v2/fuente/armar_corte.py` |
| Compositor vigente y datos de geometría | `cine-v2/fuente/componer_pantallas_v8j.py`, `quads_cine_v2_v8c.json`, `tel_mesa_v8d.json`, `tel_mesa_v8j.json`, `ajustar_tel_mesa_v8j.py` |
| Capa de textos | `video-corto-40s/fuente/cine_v2.html` (+ respaldo `cine_v2_v8j_respaldo.html`), `render_cine_v2.mjs` |
| Texturas y logos | `video-corto-40s/fuente/assets/pantallas/`, `…/assets/logos/`, `Fin de año/logos-limpios/`, `logos-fuentes.md` |
| Audio (mezcla vigente) | `cine-v2/mezcla/cine_v2_mezcla_completo_v8c_A.wav` (+ `Voces`, `Música`, `Efectos (15 dic).md`) |
| Herramientas de verificación y ejemplos de render | `cine-v2/fuente/herramientas/` |
| Entrada de changelog de la última ronda | `changelog/2026-12-15_22-15_logos-de-socios-al-centro-de-la-pantalla-cine-v2-v8k.md` |
