# Check list · video corto de 60 s (teaser)

> **Actualización 14 dic (v3, 66.5 s):** por la retro de Rafa y de Alan el video pasó a **66.5 s** (apertura 5 s, plazos fijos 6 s, pedidos 7.5 s; Alan: «no importa que dure más de un minuto»). Vigente: `video-corto-40s/teaser_v3b_vozF_1080p.mp4`. Falta la voz nueva de la línea 06 y el clip C14 (restaurante): ver `Ronda 3 · lista para la extensión (retro de Rafa).md`. Detalle de tiempos en `Hoja de montaje v2 (60 s).md`, sección 00.

> **Actualización 11 dic, tarde:** Alan pidió más tiempo porque las cifras salían muy rápido. El video pasó de 40 a **60 s** (30 compases a 120 BPM). El nombre del archivo conserva «40 s» para no romper referencias.

**Fecha:** 2026-12-11. Complementa a `Video corto 40 s (guion y storyboard).md` (qué se ve) y a
`Prompt para Claude en Chrome (Flow, Veo, Vids, Lyria).md` (qué se le pide a Flow).

**Responsables:** `[Alan]` · `[Alex]` · `[Rafa]` · `[Claude Code]` (montaje, cifras, logos, pantallas,
mezcla) · `[Claude en Chrome]` (opera Flow, Veo, Vids y Lyria en la cuenta de Alex).

**Cómo se usa:** cada fase tiene una puerta. No se pasa a la siguiente fase si la puerta no se cumple.

---

## Qué significa «wow» aquí (para poder comprobarlo)

El wow no se decide al final: se comprueba con estas reglas.

1. **Un solo héroe por escena.** Una cosa se mueve con fuerza y todo lo demás la acompaña.
2. **Cada cambio de escena cae en un golpe de música.** Si la imagen cambia y la música no lo marca, no hay wow.
3. **La cifra es lo más grande de la pantalla** y llega con un golpe (contador, freno, destello).
4. **Lo cinematográfico es IA y lo verificable es real.** Ningún número, logo ni pantalla pasa por la IA.
5. **El final regresa al principio.** El loop cierra sin salto de imagen ni de sonido.

**Prueba de tres pasadas** (la hacemos con cada versión):
- [ ] **Sin sonido:** se entiende qué pasó y las cifras se leen.
- [ ] **Sin imagen (ojos cerrados):** la música y la voz cuentan una subida con un clímax.
- [ ] **Completo, con dos personas que no lo han visto:** en los primeros 3 s dejan de hacer otra cosa, y al final alguien dice «otra vez».

---

## Fase 0 · Decisiones que cierran el alcance (puerta: todo respondido)

- [ ] `[Rafa]` Aprueba **60 s** en lugar de 30 (por ritmo y lectura: el video anterior de 39 s «se sentía muy rápido» y Alan pidió que las cifras se sostengan).
- [ ] `[Alan]` Cierre definitivo: «¡Vamos por más en 2027!» (propuesta).
- [ ] `[Alan]` Qué cuenta como **«crédito activado»**.
- [ ] `[Alan]` El **+40 %** es en pesos o en unidades, y contra qué base de 2025.
- [ ] `[Alan]` Plazos fijos: se queda **solo el copy**, sin números ni condiciones.
- [ ] `[Alex]` Visto bueno para **mostrar las 6 marcas** (Samsung, Telmov, The Fragrance, Cinépolis, Tu Mejor opción, NocNoc).
- [ ] `[Alex]` Permiso para usar su cuenta de Google AI Pro. Esa cuenta usa los chats para entrenar modelos: **sin cifras ni datos del negocio en los prompts**.
- [ ] `[Alan]` Confirmar la fecha del teaser con Rafa (el acuerdo era antes de la comida del 11 dic).

## Fase 1 · Insumos (puerta: nada que falte para montar)

Hechos:
- [x] Guion y storyboard de 60 s, con las decisiones de Alan.
- [x] 6 logos: Samsung y Cinépolis; Telmov, The Fragrance, NocNoc y Tu Mejor opción limpios en SVG y PNG de 4096 px (`logos-limpios/`).
- [x] 22 pantallas de alta fidelidad del portal de sellers a 2× (`pantallas-sellers-alta-fidelidad/`).
- [x] Prompt para Claude en Chrome.

Por hacer:
- [ ] `[Claude Code]` **Mapa de México** en vector, de fuente pública (el contorno debe ser exacto; la IA lo deforma).
- [ ] `[Claude Code]` Revisar el logo y las capturas del Shop del video anterior (`logo-shop.svg`, `tp-logo.png`, pantallas) y rehacer las que no sirvan.
- [ ] `[Claude Code]` Elegir de las 22 pantallas las que entran en el portal (hoy 3: «Crear cuenta», «Cuéntanos cómo vendes» y «Tus documentos están listos») y **tapar «[por definir]» y «[X]%»** (aparecen en `p3-6`).
- [ ] `[Claude Code]` Efectos de sonido sintetizados: golpe, destello, whoosh, campanillas, chispa de logo.
- [ ] `[Alan]` Pasar «La magia de Shop» original, si existe, como referencia de estilo.
- [ ] `[Alan]` Cinépolis oficial, si llega (hoy es el SVG de Wikimedia Commons).

## Fase 2 · Animático solo con Claude (puerta: la prueba de tres pasadas pasa **sin IA**)

Se monta primero todo lo que no depende de Flow, con fondos provisionales. Si aquí no hay ritmo, la IA no lo arregla.

- [x] `[Claude Code]` Los 40.000 s montados, con cifras, logos, pantallas, mapa y textos (11 dic, `video-corto-40s/teaser_v0_animatico_1080p.mp4`, 1080p, 30 fps, 1,200 cuadros).
- [x] `[Claude Code]` Música provisional a **120 BPM** para fijar los cortes (`video-corto-40s/fuente/audio_guia.py`; −14.0 LUFS, pico −1.4 dBFS; golpes verificados en 3.0, 6.5, 13.0, 27.0 y 36.0 s).
- [x] `[Claude Code]` El último cuadro coincide con el primero (diferencia media 0.5/255): el loop no tiene salto.
- [ ] `[Alan]` Revisa el ritmo y la lectura de cada cifra. Se ajusta antes de gastar créditos.

**Provisional en la v0 (se sustituye en v1/v2, no es defecto del montaje):** el clip de la posada (0–3 s) es un fondo
procedimental con la etiqueta «CLIP IA · C01»; el mapa de México es un contorno aproximado dibujado a mano
(falta geodato exacto y permiso para descargarlo); los productos del mosaico de «1.1 millones» son 256 fotos reales de la portada de totalplayshop.mx, sin precios
ni descuentos (lista y origen en `fuente/assets/productos/FUENTES.md`); la ventana del navegador recorre la home
del prototipo de Figma (08-home-prototype) recortada sin banners con porcentajes;
las pantallas de sellers llevan interacción simulada (cursor, clic, escritura, carga y cambio de paso) y el mosaico
de «1.1 millones» es una cuadrícula 3D inclinada con aparición en onda;
los iconos de Plazos fijos y de entregas son ilustraciones propias; sin voz; música sintetizada, no de Lyria.

## Fase 3 · Producción con IA (puerta: cada pieza pasa su criterio)

**Flow / Veo** (`[Claude en Chrome]`; Alan ve el resultado):
- [ ] Inventario de créditos, modelos, duración y resolución **antes** de generar.
- [ ] Prueba barata de C01 aprobada por Alan.
- [ ] **C01 posada:** los 4 colegas se leen como personas reales, sin manos ni caras deformes; hay brindis y bokeh dorado.
- [ ] **C02 chispa:** la chispa estalla y la imagen queda limpia para poner el logo encima.
- [ ] **C03 escaparates:** los hilos dorados conectan en orden; no hay letras en los letreros.
- [ ] **C04 entregas:** las cajas siguen rutas legibles y llegan a la puerta.
- [ ] **C05 fondo de socios:** el centro queda vacío para los 6 logos.
- [ ] **C06 cierre:** se parece a C01 (mismas 4 personas; si no, plan B de espaldas o siluetas) y termina en partículas que forman la chispa del segundo 0.
- [ ] C07 pedido: opcional, solo si sobran créditos.
- [ ] **Ningún clip lleva texto, logos ni marcas visibles.** Si salen, se descarta.
- [ ] Todos con la misma paleta (rojo intenso, rojo oscuro, dorado) y el mismo tipo de luz. Si uno se sale, se repite o se corrige de color.

**Voz** (`[Claude en Chrome]`, elige `[Alan]`):
- [ ] Una sola voz de marca, cálida y segura. Prueba de la línea 1 con una voz femenina y una masculina.
- [ ] Las 6 líneas, un archivo por línea, **sin cifras**. Duran unos 11 s en total.
- [ ] La línea 1 casi en susurro y la 6 con la energía más alta: la voz también sube.

**Música** (`[Claude en Chrome]`, elige `[Alan]` y luego `[Rafa]`):
- [ ] 2 o 3 propuestas de 60 s (o dos de 30 s unidas si Lyria no da más), **instrumentales**.
- [ ] **120 BPM en 4/4.** A ese tempo 60 s son exactamente 30 compases, y los cortes del video caen todos sobre un tiempo del compás.
- [ ] Silencio casi total en el primer medio segundo, un golpe grande en el 3.0 y un clímax claro hacia el 42–47.
- [ ] Hay un eco largo al final que se funde con el inicio (el loop).

## Fase 4 · Hoja de sincronía (música, imagen y voz en el mismo mapa)

Todos los cortes están sobre un pulso (los cortes caen en segundos enteros o en el 13.5). La música marca cada uno.

| Seg | Imagen: el héroe | Música | Voz y efectos | Pasa si… |
|---|---|---|---|---|
| 0.0–0.5 | Vacío rojo, chispa que crece | Silencio casi total, brillo suave | — | El silencio se siente como contener el aliento |
| 0.5–3.0 | La chispa estalla y la cámara cae a la posada; brindis | Sube un *riser* suave hasta el 3.0 | Línea 1 en susurro (0.7–2.8) | Se nota que algo está por pasar |
| **3.0** | Mosaico de productos reales que aparece en onda desde el centro | **Golpe grande** (batería y metales) | Whoosh largo | Es el primer «ah» |
| 6.5 | El contador aterriza en 1.1 M y se sostiene hasta ~8.7 | Golpe corto; después solo pulso suave | Destello | El número llega, no aparece, y se alcanza a leer |
| **9.0** | Escaparates unidos por hilos; el contador sube a +1,000 | Entra el ritmo (cuatro por piso) | Línea 2 (9.6–11.2); chispas por hilo | Se entiende «aliados» sin leerlo |
| 11.4 | +1,000 aterriza y se sostiene 2 s | Golpe grave + campanas | Destello | El número se lee completo antes de salir |
| **13.5** | Tarjeta «Portal de afiliación / autogestión de sellers»: las letras suben por una máscara | Barrido, golpe grave suave y escala de campanas | Whoosh de corte | La frase se lee completa ~1 s antes de subir |
| 16.0–16.8 | Las palabras viajan al encabezado; sube la laptop | Barrido ascendente y destello | — | El título «aterriza» arriba sin saltos |
| 17.0–21.0 | Portal: cursor, escritura, casilla, carga, 3 pantallas; se encienden los 4 chips | El ascenso sigue | Clic suave por acción; campana por chip | Se ve que es el portal real |
| **23.0** | Gráfica dorada +40 % (llega a 25.3) | **Golpe** en la cifra | Línea 3 (23.3–24.8) | La barra sube con el golpe y el número se sostiene |
| **28.0** | El navegador se aleja y México se ilumina | Se abre el estéreo; la melodía sube | Línea 4 (28.3–30.6) | La voz y el mapa se abren a la vez |
| **33.0** | Tarjetas de Plazos fijos | Campanillas | Tintineo | Se lee en un vistazo, sin números |
| **37.0** | Wallet que libera partículas, +250,000 (llega a 39.35) | Pulso constante, sube de nivel | Tintineo por indicador | La cifra se sostiene ≥ 2 s |
| **42.0–47.0** | Cajas con listón llegan; +200,000 (llega a 44.35) | **Punto más alto** (arreglo completo) | Whoosh de cajas | Es el clímax de la música |
| **47.0** | Los 6 logos llegan en arcos continuos, se enlazan y se sostienen ≥ 2 s | La energía baja un escalón, brillante; el logo es protagonista | Línea 5 (47.6–50.0); barrido y campana por logo | Cada logo se lee sin competir con la música |
| 52.9–54.0 | Todo se arremolina en un portal de partículas | Un segundo de tensión | — | Se anticipa el cierre |
| **54.0** | ¡Vamos por más en 2027! y logo | **Golpe final** | Línea 6 (54.5–57.5) | El texto queda quieto ≥ 2 s |
| 56.8–60.0 | El portal se contrae hasta la chispa del segundo 0 | Cola de eco largo que se funde con el shimmer del inicio | — | Al repetirse no se nota dónde empieza |

## Fase 5 · Montaje y animación (`[Claude Code]`) — armonía

Una sola forma de moverse y de sonar en todo el video:

- [ ] **Un solo easing** para todas las entradas (ease-out rápido con un sobrepaso del 4–6 %), y las duraciones en múltiplos de 0.25 s (medio pulso).
- [ ] **Cámara continua:** sin cortes secos ni pantallas negras; las escenas se unen con trazos de luz dorada y partículas. Las mismas partículas aparecen en todas las escenas como hilo conductor.
- [ ] **Un solo etalonaje** y el mismo grano en lo generado por IA y en lo hecho por mí, para que no se note dónde cambia.
- [ ] **Tipografía Manrope**, cifras blancas enormes, textos de apoyo pequeños; mismo ancla y márgenes de seguridad en todas las escenas.
- [ ] **Contadores** con aceleración y freno, y el destello **solo** cuando el número aterriza (no antes).
- [ ] El turquesa `#24C9A9` solo dentro de pantallas e interfaces.
- [ ] Cada cifra se lee **completa y quieta al menos 2 s** (hoy: 1.1 M 2.1 s, +1,000 2.0 s, +40 % 2.7 s, +250,000 2.65 s, +200,000 2.65 s); los seis logos juntos, ≥ 2 s; el cierre, ≥ 2 s.
- [ ] Pocos elementos detrás del texto: si hay dudas, se quita.
- [ ] **Mezcla:** la música baja unos 6 dB bajo cada línea de voz y vuelve a subir; efectos al servicio de los golpes, no tapan la voz.
- [ ] **Loop:** el último cuadro es el primero y la cola de audio se funde con el inicio.

## Fase 6 · Revisión técnica y de contenido (puerta de entrega)

- [ ] Duración exacta: **60.000 s, 1,800 cuadros a 30 fps**.
- [ ] Salidas: **4K (3840 × 2160)** y **1080p**, MP4 H.264, 16:9. Sin banding en los degradados rojos (se agrega grano).
- [ ] Sonido: nivel integrado de unos −14 LUFS, picos por debajo de −1 dBTP, sin saturación en los golpes.
- [ ] Cada cifra comparada con el Word: 1.1 M · +1,000 · +40 % · sitio público · +250,000 · +200,000.
- [ ] Los seis logos sin deformar, con el nombre correcto (Telmov, The Fragrance, NocNoc, Tu Mejor opción) y **sin Alsea**.
- [ ] No aparece nada de «Qué no aparece»: descuentos, porcentajes promocionales, fechas, tasas de plazos fijos, ni a Anabel.
- [ ] Ninguna letra generada por IA en pantalla (se revisa cuadro a cuadro en los clips).
- [ ] La voz no dice cifras y no imita a ninguna persona real.
- [ ] Prueba de tres pasadas pasada con la versión final.
- [ ] Probado en la pantalla grande donde se proyectará, o lo más parecido, para ver el rojo y los graves.

## Fase 7 · Aprobación y entrega

- [ ] `[Alan]` Aprueba la versión.
- [ ] `[Alex]` Aprueba el uso de las marcas y del portal.
- [ ] `[Rafa]` Elige la música (2 o 3 propuestas) y aprueba el teaser.
- [ ] `[Alan]` Envía a Rafa por WhatsApp (yo no envío mensajes).
- [ ] `[Claude Code]` Guarda las fuentes editables (cifras y logos en capas) y registra la entrega en el changelog y en el README de «Presentación líderes 2026».

---

## Orden de versiones

| Versión | Qué lleva | Para qué |
|---|---|---|
| **v0** | Solo Claude: cifras, logos, pantallas, mapa, fondos provisionales y música guía a 120 BPM | Fijar ritmo y lectura. Ya puede ir a Rafa como adelanto si hay prisa |
| **v1** | v0 + los 6 clips de Flow | Ver si lo cinematográfico y lo real conviven |
| **v2** | v1 + voz + música elegida + efectos | Prueba de tres pasadas completa |
| **Final** | v2 con las correcciones de Alan, Alex y Rafa | Entrega |
