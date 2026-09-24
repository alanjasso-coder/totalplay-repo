# Design System

<!-- Fuente de verdad visual del proyecto.
     Consultar antes de crear cualquier componente nuevo.
     Actualizar cuando se añadan nuevos patrones, componentes o se modifique la identidad visual. -->

---

## Fuente de verdad

El sistema de diseño **no se crea desde cero para este proyecto**: la restricción explícita del
negocio es reutilizar el sistema de diseño de la nueva app de Totalplay (Hibrids, gobernado en
Figma) como base, adaptando componentes, patrones y tokens a una experiencia web responsiva.

Lo que sigue viene de dos entregables de Hibrids — *Guía Estratégica Voz y Tono* y *Propuesta
Look&Feel TP APP* — extraídos de PDF. Varios valores tienen ambigüedad señalada explícitamente
abajo (dos blancos, dos negros, dos lecturas del balance de tono): **antes de construir UI final,
validar contra el archivo Figma fuente**, no solo contra este documento.

**Link al archivo de Figma:** por añadir.

---

## Paleta de colores

Dark mode es el **modo principal** de la app (decisión estratégica, no solo estética — ver
"Tono visual" más abajo). Paleta con nombre de token confirmado en el documento fuente:

| Familia (token) | 100 | 500 | 600 | 1000 |
|---|---|---|---|---|
| gray | #cfd4df | #6e7e9f | #5b6b89 | #1a1f28 |
| blue (primary) | #cdf7ff | #14daff | #00caf0 | #005261 |
| green | #f6fcd9 | #d3f141 | #caee1c | #536207 |
| yellow | #fffbd0 | #feee1e | #f6e501 | #635c01 |
| orange | #ffedd2 | #ffa51d | #f79500 | #633c00 |
| red | #ffd4d1 | #ff291a | #f51000 | #630600 |
| pink | #ffcde6 | #ff1388 | #ef0076 | #610030 |
| purple | #eacfff | #9410ff | #8200ec | #350060 |
| neutrals | #d1d1d1 | #767676 | #5f5f5f | #141414 |

Semánticos: `danger-100 #fb3748` / `danger-200 #d00416` · `warning-100 #ffdb43` /
`warning-200 #dfb400` · `success-100 #84ebb4` / `success-200 #1fc16b`.

Escala completa (10 escalones por familia) disponible en el changelog de inicialización del
proyecto / documentación fuente. **Ambigüedad sin resolver en el documento original:**
- Blanco: aparece `#ffffff` y `#fcfcfc` sin indicar cuál es el oficial.
- Negro/fondo base de dark mode: aparece `#141414` y `#121212` sin indicar cuál prevalece.
- Existe un segundo bloque completo de swatches sin nombre de token (candidato a "paleta
  original" pre-optimización) — no usarlo sin confirmar con el equipo de diseño cuál de los dos
  bloques es el vigente.

No hay mapeo documentado de qué hex corresponde a cada "Servicio Totalplay" (Asistente,
Conexiones, Pagos, Entretenimiento, Shop) aunque el patrón de color-por-servicio sí está descrito
como principio ("el color actúa como guía cognitiva").

| Rol | Fuente | Valor |
|-----|--------|-------|
| Primary | blue | #14daff (500) |
| Background (dark) | neutrals/gray | #141414 o #121212 — confirmar |
| Text primary | — | por confirmar contra Figma (no dar por hecho blanco puro; el doc recomienda evitar `#FFF` puro) |
| Error | red / danger | #f51000 (red-600) o #fb3748 (danger-100) — confirmar cuál es semántico |
| Success | success | #1fc16b (success-200) |

---

## Tipografía

Dos familias nombradas explícitamente, sin asignación heading/body documentada:

- **Manrope** — personalidad "cercana, versátil, con un toque urbano; inclusividad, estabilidad y
  confianza".
- **Montserrat** — personalidad "técnica y depurada; innovación, modernidad limpia y enfoque
  digital".

**No especificado en la fuente:** asignación heading vs. body, pesos (regular/medium/bold),
tamaños en px/pt, line-height. Confirmar contra Figma antes de implementar.

---

## Espaciado y grid

Cobertura mínima requerida: móvil, tablet y escritorio. Breakpoints exactos — por definir. El
documento fuente confirma que existe un proceso de tokenización iniciado para `font-family`,
`font-size`, `font-weight`, `margins`, `paddings`, `opacity`, `elevations`, `strokes`, `colors`,
`border-radius` — pero sin valores numéricos en el texto disponible; los valores reales están solo
en el archivo Figma.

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

**No especificado:** valores de border-radius, tamaño/blur/offset de sombras, grosor de bordes,
padding de botones — solo están nombradas como categorías de tokens a definir.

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

<!-- A medida que se traducen componentes del Figma de la app a código web, documentarlos aquí:
     nombre, propósito, props principales, cuándo usarlo y cuándo no. -->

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
