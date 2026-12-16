# Panel «Imperdibles en Experiencias» en tonos navideños

**Fecha:** 2026-12-11 08:30
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió vestir de Navidad el panel «Imperdibles en Experiencias» del nivel 1 (Navegabilidad
`MWkhxOKC4UyTPqy5XH61sA`, panel `1190:14141`), con colores de la paleta de la librería. Solo
cambian rellenos y trazos. No se tocó ningún componente ni se cambió la estructura.

Los colores salen de las variables de la librería «Shop — Foundations» (colección
`color/primitive`). Esa paleta tiene rojo, amarillo y verde lima. No tiene dorado ni verde
navideño, así que se usaron el rojo y el amarillo:

| Parte | Antes | Ahora |
|---|---|---|
| Encabezado (degradado, `1190:14141`) | `red/300` → `red/500` | `red/700` → `red/900` |
| Título (`1190:14143`) | negro `#131113`, sin variable | `yellow/100` |
| Flecha (`1190:14145`) | negra, sin variable | `yellow/100` |
| Cuerpo (`1190:14146`) | `red/100` | `yellow/50` |
| Filete del cuerpo | lima `#ccd81d` de 1 px, sin variable | `yellow/500` de 2 px |

Todos los colores quedan ligados a variables. Se comprobó leyendo cada relleno y trazo después de
aplicarlos.

También se actualizó la viñeta de Imperdibles en la nota del nivel 1.

## Archivos modificados

- Figma Navegabilidad, nivel 1 `1190:13688`: panel `1190:14141` y nota.
- `docs/roadmap.md`: estado del prototipo.

## Notas

- **Etiquetas «25% OFF» y «2x1»:** son instancias de la librería y siguen en su rojo. No se
  tocaron.
- **Verde:** el verde de la librería es lima, no navideño, así que no se usó.
- **Verificación:** se revisó con una captura del panel. El título crema sobre el rojo
  profundo se lee bien.
- **Créditos de IA:** este cambio no usó créditos de IA de Figma.

## Por qué

El resto del nivel 1 ya va en la línea roja y dorada de «¡La magia de Shop!», y este panel seguía
en el coral anterior. Se usaron variables de la librería para que el color siga siendo del
sistema y no un valor suelto.
