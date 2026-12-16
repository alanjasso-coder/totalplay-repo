# Design System

<!-- Fuente de verdad visual del proyecto.
     Consultar antes de crear cualquier componente nuevo.
     Actualizar cuando se añadan nuevos patrones, componentes o se modifique la identidad visual. -->

---

## Fuente de verdad

El sistema de diseño **no se crea desde cero para este proyecto**: la restricción explícita del
negocio es reutilizar el sistema de diseño de la nueva app de Totalplay (Hibrids, gobernado en
Figma) como base, adaptando componentes, patrones y tokens a una experiencia web responsiva.

Este documento es la **fuente de verdad única para todo el proyecto** — no está organizado por
flujo ni por feature. Cualquier parte del producto (login, registro, vinculación, invitaciones,
perfilado, checkout, etc.) consulta y extiende este mismo documento.

**Tokens y colores:** extraídos directamente vía API REST de Figma del archivo
**`tp-foundations`** (`ecdaaD2VkGjvYb2TuXm5ss`) — son valores reales, no aproximados. Resuelven las
ambigüedades que venían de los PDFs de marca (ver nota en "Paleta de colores").

**Componentes:** extraídos del archivo **`tp-design-system`** (`J0tvhyTKbjPl4C2H1QDMSo`) — índice
completo en "Componentes definidos"; detalle a profundidad se añade progresivamente conforme se
necesita en cualquier parte del proyecto.

**Voz/tono/ilustración** siguen viniendo de los PDFs de marca de Hibrids (*Guía Estratégica Voz y
Tono*, *Propuesta Look&Feel TP APP*) — esas secciones no tienen archivo Figma equivalente todavía.
Los dos PDFs son entregables de Hibrids y no están en el repo por su peso (más de 100 MB): se consultan en
el Drive, con enlaces en [`fuentes/documentacion-contextual/_indice.md`](../fuentes/documentacion-contextual/_indice.md).

**Links a los archivos de Figma:**
- Fundamentos (tokens): `https://www.figma.com/design/ecdaaD2VkGjvYb2TuXm5ss/tp-foundations`
- Design System (componentes): `https://www.figma.com/design/J0tvhyTKbjPl4C2H1QDMSo/tp-design-system`
- Flujos de trabajo: `https://www.figma.com/design/A5b8m755x46FlWW2Qb5YXL/`

---

## Paleta de colores

Dark mode es el **modo principal** de la app (decisión estratégica, no solo estética — ver
"Tono visual" más abajo). Escala completa real, extraída de `tp-foundations` vía API (9 familias
+ neutrales + semánticos):

| Familia | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 1000 |
|---|---|---|---|---|---|---|---|---|---|---|
| gray | #cfd4df | #b6bfcf | #9ea9bf | #8694af | #6e7e9f | #5b6b89 | #4b5871 | #3b4559 | #2b3240 | #1a1f28 |
| neutral | #d1d1d1 | #bbbbbb | #a4a4a4 | #8d8d8d | #767676 | #5f5f5f | #494949 | #323232 | #1b1b1b | #141414 |
| blue (primary) | #cdf7ff | #9cf0ff | #6ae8ff | #38e0ff | #14daff | #00caf0 | #00accc | #008ea8 | #007085 | #005261 |
| green | #f6fcd9 | #edf9b3 | #e5f78d | #dcf467 | #d3f141 | #caee1c | #b1d210 | #92ad0d | #72880a | #536207 |
| yellow | #fffbd0 | #fff8a1 | #fef472 | #fef143 | #feee1e | #f6e501 | #d1c301 | #aca001 | #887e01 | #635c01 |
| orange | #ffedd2 | #ffdba5 | #ffc977 | #ffb74a | #ffa51d | #f79500 | #d27e00 | #ad6800 | #885200 | #633c00 |
| red | #ffd4d1 | #ffa9a3 | #ff7f76 | #ff5448 | #ff291a | #f51000 | #d00e00 | #ac0b00 | #870900 | #630600 |
| pink | #ffcde6 | #ff9bcd | #ff69b3 | #ff379a | #ff1388 | #ef0076 | #cb0065 | #a80053 | #840041 | #610030 |
| purple | #eacfff | #d49fff | #bf70ff | #a940ff | #9410ff | #8200ec | #6f00c9 | #5c00a6 | #480083 | #350060 |

Neutrales adicionales: `neutral-50 #e8e8e8` · **`white #fcfcfc`** (confirmado — no `#ffffff`).

Semánticos:
- **danger:** `danger-100 #fb3748` / `danger-200 #d00416`
- **warning:** `warning-100 #ffdb43` / `warning-200 #dfb400`
- **success:** `success-100 #84ebb4` / `success-200 #1fc16b`

**Ambigüedades previas (de los PDFs de marca) ya resueltas con datos reales de Figma:**
- ~~Blanco: #ffffff vs #fcfcfc~~ → **`#fcfcfc` es el oficial.**
- ~~Negro/fondo base: #141414 vs #121212~~ → **`neutral-1000 #141414` es el oficial**, `#121212`
  no aparece en `tp-foundations`.
- El "segundo bloque de swatches sin nombre" de los PDFs de marca no aparece en el archivo real —
  se descarta, la tabla de arriba es la única vigente.

No hay mapeo documentado de qué hex corresponde a cada "Servicio Totalplay" (Asistente,
Conexiones, Pagos, Entretenimiento, Shop) — sigue pendiente, no estaba en `tp-foundations`.

| Rol | Token | Valor |
|-----|--------|-------|
| Primary | blue-500 | #14daff |
| Background (dark) | neutral-1000 | #141414 |
| Superficie/blanco | white | #fcfcfc |
| Error | danger-100 | #fb3748 |
| Success | success-200 | #1fc16b |
| Warning | warning-100 | #ffdb43 |

---

## Tipografía

**Corrección importante:** `tp-foundations` confirma **una sola tipografía de producto: Manrope**
(`type/family/sans`). Montserrat aparecía en el PDF de marca como comparativa/candidata, pero el
archivo de tokens real del producto no la declara — no usar Montserrat en Web Commerce salvo que
el equipo de diseño confirme lo contrario.

**Escala de tamaños (`type/size`, px):**
`xxs` 12 · `xs` 14 · `sm`/`md` 16 · `lg` 18 · `xl` 20 · `2xl` 24 · `3xl` 30 · `4xl` 36 · `5xl` 48 ·
`6xl` 60 · `7xl` 72 · `8xl` 96 · `9xl` 128.
*(Nota: `sm` y `md` comparten el mismo valor, 16px, en el archivo fuente — no es error de
transcripción, así está definido.)*

**Pesos (`type/weight`):**
`thin` 100 · `extralight` 200 · `light` 300 · `normal` 400 · `medium` 500 · `semibold` 600 ·
`bold` 700 · `extrabold` 800 · `black` 900.

**Line-height (`type/lineHeight`, px):**
`1` 16 · `2` 20 · `3` 24 · `4` 28 · `5` 32 · `6` 36 · `7` 40 · `8` 48 · `9` 64 · `10` 80 · `11` 96 ·
`12` 128 · `13` 160.

**Sigue sin especificar:** qué combinación exacta de tamaño+peso+line-height forma cada nivel
semántico (H1, H2, body, caption, etc.) — el archivo da la escala completa de valores posibles,
pero no un type-ramp con nombres semánticos ya armado. Definir esto es trabajo de la próxima
sesión que construya componentes de texto.

---

## Espaciado y grid

**Breakpoints (confirmados con negocio, no vienen de Figma):**
- `md` — 48rem / 768px — layout de tablet
- `lg` — 64rem / 1024px — layout de escritorio
- Ancho máximo de contenedor — 1280px

**Escala de tamaño/espaciado (`sizing`, px, de `tp-foundations`):**
`0` · `2` · `4` · `8` · `12` · `16` · `20` · `24` · `28`.

`margin`/`padding` en el archivo fuente solo documentan explícitamente el caso `0`
(`margin/m-0`, `padding/p-0`) — el resto de la escala de spacing usa los mismos valores que
`sizing` de arriba (no hay una escala de margin/padding separada y distinta documentada en Figma).

---

## Estilo de componentes

Principios de dark mode citados textualmente por el documento fuente (aplican a cualquier
componente que se construya, incluida la web):

- Usar tonalidades de gris con matiz, nunca binarios absolutos (ni negro ni blanco puros).
- Mantener contraste mínimo WCAG AA entre texto y fondo.
- Paleta de acentos propia para dark mode, no reutilizar la de light mode sin ajustar.
- Diferenciar contenedores por variación de color, no por bordes duros.
- Sombras suaves y brillos sutiles para dar jerarquía entre capas, evitando "flat black" sin
  matices.

Patrón de card recurrente en los mockups: card de "Servicio Totalplay" con etiqueta superior,
nombre del servicio y CTA "Ver más".

### Tokens de superficie y forma (valores reales, `tp-foundations`)

**Border radius (px):**
`none` 0 · `xs` 2 · `sm` 4 · `md` 6 · `lg` 8 · `xl` 12 · `2xl` 16 · `3xl` 24 · `full` 999.

**Border width (px):** `0` · `2` · `4` · `8` · `DEFAULT` 1.

**Opacity (%):** escala completa de 5 en 5 desde `0` hasta `100` (0, 5, 10, 20, 25, 30, 40, 50,
60, 70, 75, 80, 90, 95, 100).

**Blur (px):** `none` 0 · `sm` 4 · `DEFAULT` 8 · `md` 12 · `lg` 16 · `xl` 24 · `2xl` 40 · `3xl` 64.

**Shadow** (formato `offsetX offsetY blur spread color alpha`, dos capas cuando aplica):
- `xs`: `0px 1px 2px 0px #000000 5%`
- `2xs`: `0px 1px 0px 0px #000000 5%`
- `sm`: capa1 `0px 1px 3px 0px #000000 10%` + capa2 `0px 1px 2px -1px #000000 10%`
- `DEFAULT`: capa1 `0px 4px 6px -1px #000000 10%` + capa2 `0px 2px 4px -2px #000000 10%`
- `md`: capa1 `0px 10px 15px -3px #000000 10%` + capa2 `0px 4px 6px -4px #000000 10%`
- `lg` / `xl`: capa1 `0px 20px 25px -5px #000000 10%` + capa2 `0px 8px 10px -6px #000000 10%`
  *(nota: `lg` y `xl` tienen exactamente los mismos valores en el archivo fuente)*
- `2xl`: `0px 25px 50px -12px #000000 25%`
- `inner`: `0px 2px 4px 0px #000000 5%`
- `none`: sin sombra

Relevante para decidir el componente de identificación (drawer/modal): con estos valores, un
drawer o modal elevado debería usar `shadow/lg` o `shadow/xl` (son idénticos) para separarse
visualmente del contenido de fondo.

---

## Tono visual

**Voz de marca (constante en todos los canales):** "profesional, accesible y humana". El
documento fuente usa un modelo propio de 4 dimensiones (seriedad, formalidad, respeto, mesura) y
resume el balance como **~57-60% formal/serio/respetuoso/mesurado vs. ~40-43%
informal/entusiasta/cómplice** (el propio documento reporta las dos cifras en distintas
secciones, sin explicar la diferencia) — en síntesis, un tono "**formal-accesible**".

Regla de coherencia cross-canal citada textualmente: **"la voz no cambia, solo el volumen con que
se expresa."**

**Reglas de estilo aplicables a copy de Web Commerce:**
- Tuteo por defecto ("tú"); "usted" solo en contextos B2B/ejecutivo.
- Máximo 25 palabras por oración; máximo una exclamación por mensaje.
- Evitar tecnicismos sin explicar. Ejemplo citado: no *"latencia simétrica optimizada"* → sí
  *"nuestra red minimiza el retraso entre tu acción y la respuesta"*.
- Sin mayúsculas sostenidas como énfasis; sin adjetivos absolutos ("el mejor", "el único") salvo
  respaldo comprobable.
- CTAs preferentes: Conéctate, Descubre, Mejora, Disfruta, Elige, Cambia, Explora, Suma.
- Anglicismos solo si no hay equivalente en español, y en cursiva (streaming, gamer, router).

**Tono específico para app/web de producto** (vs. web corporativa o redes): "directo, funcional y
humano. Mensajes breves y positivos. Tono empático en notificaciones; en soporte o errores,
serenidad y claridad." Ejemplo citado de notificación: *"Tu pago se realizó con éxito."*

**Nombre del asistente de IA transversal del ecosistema: "Onna"** (On + Ahora) — relevante si Web
Commerce integra el mismo asistente o hace referencia a él en soporte/checkout.

Este tono resuelve la "falta de narrativa de marca unificada" detectada en la experiencia actual
de la app (research: se percibe como herramienta utilitaria, no como extensión de la marca) —
para la web, esto se traduce en mantener la misma narrativa y no tratar Totalplay Shop como un
storefront genérico desconectado del resto del ecosistema.

---

## Ilustración y fotografía

- **Ilustración isométrica** como recurso visual principal — "aporta claridad, legibilidad y
  consistencia frente a la variabilidad del contenido fotográfico".
- Fotografía: debe mantener coherencia con la paleta y el tono visual de marca; sin especificación
  de estilo fotográfico concreto (iluminación, encuadre) en la fuente disponible.
- Iconografía: existe una librería en Figma (referenciada como "ver LIBRERÍA" en el documento
  fuente); estilo de trazo/grosor/esquinas no está documentado en el texto disponible —
  consultar la librería directamente.

---

## Componentes definidos

Fuente: archivo `tp-design-system` (`J0tvhyTKbjPl4C2H1QDMSo`). **88 páginas totales, 76 son
componentes reales** (el resto: introducción, separadores, portada).

### Índice completo (76 componentes)

| Componente | Categoría |
|---|---|
| view header | NAVIGATION |
| block header | NAVIGATION |
| nav bar | NAVIGATION |
| smart access | NAVIGATION |
| ia header | NAVIGATION |
| wizard footer | NAVIGATION |
| tabs | NAVIGATION |
| buttons | DATA ENTRIES |
| boton carritos | DATA ENTRIES |
| inline snack | DATA ENTRIES |
| dialog | DATA ENTRIES |
| icon buttons | DATA ENTRIES |
| derivative icon button | DATA ENTRIES |
| ia textarea | DATA ENTRIES |
| ia input | DATA ENTRIES |
| menu items | DATA ENTRIES |
| list item toggle | DATA ENTRIES |
| list item counter | DATA ENTRIES |
| toggle | DATA ENTRIES |
| checkbox | DATA ENTRIES |
| texto largo accionable | DATA ENTRIES |
| input | DATA ENTRIES |
| input masked | DATA ENTRIES |
| dropdown | DATA ENTRIES |
| pop up | DATA ENTRIES |
| calendar | DATA ENTRIES |
| header cards | DATA DISPLAYS |
| header home | DATA DISPLAYS |
| header tienda | DATA DISPLAYS |
| header contenido | DATA DISPLAYS |
| card secundaria | DATA DISPLAYS |
| card terciaria | DATA DISPLAYS |
| card recomendaciones ia | DATA DISPLAYS |
| card primaria | DATA DISPLAYS |
| card ia [widgets] | DATA DISPLAYS |
| card shortcuts ia | DATA DISPLAYS |
| card categoria | DATA DISPLAYS |
| card grid universo | DATA DISPLAYS |
| chip perfilamiento | DATA DISPLAYS |
| chip | DATA DISPLAYS |
| card multimedia grid | DATA DISPLAYS |
| notificaciones | DATA DISPLAYS |
| card multimedia | DATA DISPLAYS |
| card programa | DATA DISPLAYS |
| colapsables | DATA DISPLAYS |
| card opciones | DATA DISPLAYS |
| card producto | DATA DISPLAYS |
| full hero | DATA DISPLAYS |
| card reseña | DATA DISPLAYS |
| bloque contenido | DATA DISPLAYS |
| variante producto | DATA DISPLAYS |
| detalle producto | DATA DISPLAYS |
| conversacion | DATA DISPLAYS |
| card menu | DATA DISPLAYS |
| card permisos | DATA DISPLAYS |
| card resumen restaurante | DATA DISPLAYS |
| header restaurante | DATA DISPLAYS |
| card carrito | DATA DISPLAYS |
| card servicios | DATA DISPLAYS |
| card dispositivo | DATA DISPLAYS |
| card finanzas | DATA DISPLAYS |
| card entretenimiento | DATA DISPLAYS |
| canal | DATA DISPLAYS |
| card resumen finanzas | DATA DISPLAYS |
| recorrido guiado | DATA DISPLAYS |
| previerw foto | DATA DISPLAYS |
| chip TP | FEEDBACK |
| ia loader | FEEDBACK |
| stepper | FEEDBACK |
| snackbar | FEEDBACK |
| progress bar | FEEDBACK |
| badge | FEEDBACK |
| stepper | FEEDBACK |
| loader | FEEDBACK |
| keyboard | OS |
| keyboard_numbers | OS |

### Detalle de componentes documentados

<!-- Se llena progresivamente conforme se necesita en cualquier parte del proyecto — no está
     acotado a un flujo específico. Cada entrada: props reales, variantes, y qué tokens de la
     sección "Tokens de superficie y forma" / "Paleta de colores" consume. -->

#### `button`

Componente tipo `COMPONENT_SET` con **36 variantes** (3 × 2 × 3 × 2):
- `variant`: `primary` · `secondary` · `tertiary`
- `state`: `default` · `disabled`
- `tamaño`: `md` · `sm` · `xs`
- `universo`: `off` · `on`

Estructura interna: icono izquierdo (opcional, instance-swap) + label de texto + icono derecho
(opcional, instance-swap). Propiedades expuestas: `label` (texto), `show left icon` / `Show right
icon` (booleanos), `Instance L` / `Instance R` (instance-swap para el ícono).

Confirmado por instancia real: usa **variables** (no valores fijos) para `paddingTop/Bottom`,
`itemSpacing`, `size`, `rectangleCornerRadii`, `fills` y `strokes` — ligado a los tokens de
`tp-foundations` de esta misma página, no a valores hardcodeados.

---

## Estados requeridos en todos los flujos

Requisito explícito del negocio (no específico de un componente): todo flujo de la web debe
contemplar, como mínimo:

- Estado vacío
- Estado de carga
- Estado de error (mensaje específico, nunca "Error" genérico — falla de usabilidad detectada
  explícitamente en la app actual)
- Estado de éxito
- Accesibilidad básica (objetivo sugerido: WCAG 2.1 AA, por validar — ver
  [prd.md](./prd.md#requisitos-no-funcionales))

---

## Referencias visuales

- Diseños existentes de la app de Totalplay en Figma (fase de refinamiento actual, base de la
  visión "Super App" — ver [business.md](./business.md)).
- Referencia de mercado citada por negocio: Baz (Grupo Salinas), como ejemplo de super app que
  integra banca, retail y contenido en una sola experiencia coherente.
- Benchmarks de voz de marca citados en la guía fuente: Vodafone, Claro LATAM, Orange, Izzi
  México, Netflix LATAM — usados para justificar el balance de tono, no como referencia visual.
- El documento de Look&Feel no nombra referencias visuales externas explícitas (a diferencia del
  de voz y tono); solo alude genéricamente a "tendencias actuales de diseño de producto digital".
