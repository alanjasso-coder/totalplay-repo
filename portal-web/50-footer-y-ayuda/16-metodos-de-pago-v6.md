# 16 · Métodos de pago, propuesta v6 (patrón común)

**Estado (2026-11-19):** en Figma, solo en escritorio, revisada con capturas.
**Por qué existe:** Alan la pidió para que se note la consistencia con las demás páginas del footer:
Preguntas frecuentes v1 y Facturación v2.
**Dónde está:** archivo marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página
«09-metodos-de-pago (propuesta)» (`3684:2`), sección «Métodos de pago · propuesta v6 · patrón común
(19 nov 2026)» (`3843:1527`), a la derecha de lo que ya había. La v4, la v5 y el frame «escritorio 1281»
no se tocaron.

| Pieza | Nodo | Contenido |
|---|---|---|
| Métodos de pago v6 · escritorio 1280 | `3843:1528` | La página, con 2,644 px de alto |
| anotaciones (fuera de la página) | `3844:1997` | 9 anotaciones, cada una con su línea y su punto |

## Qué la hace igual a las demás

Parte de una copia de la v5, pero sin tarjetas, y se armó igual que Facturación v2:
- **Encabezado de Términos:** franja con brillo, migas, etiqueta «SERVICIO AL CLIENTE», título y
  descripción del PDF.
- **Migas de dos niveles,** «Inicio › Métodos de pago», como Envíos, Cambios y devoluciones y
  Facturación. Es una copia de las migas de Facturación v2.
- **Navegación del documento y fila de lectura,** con «3 apartados».
- **Un título de sección por método** (`mp/section-heading`, tamaño lg):
  - la etiqueta «APARTADO N DE 3»;
  - el título del PDF;
  - el subtítulo del PDF como descripción.
- **El contenido va directo en la página,** con 56 px entre apartados:
  - las filas con icon-tile y los tokens de option-card;
  - los logos reales;
  - los avisos de información.
- **Texto literal del PDF.** Es el de la v4, así que vuelven las palabras que la v5 había cambiado:
  - «Tarjetas de crédito y débito»;
  - «Realiza el pago de tu compra conforme al plazo disponible para tu préstamo»;
  - «…aplicables a tu cuenta…».

  También vuelve el aviso «Antes de finalizar tu compra».
- **Las recomendaciones de la auditoría ya no van en el texto:** van en anotaciones fuera de la
  página, como en Preguntas frecuentes y Facturación.

## Anotaciones

- **Línea morada punteada:** recomendación.
- **Línea gris continua:** por confirmar.

| Apunta a | Tipo | Qué dice |
|---|---|---|
| Título | Recomendación | El PDF es una imagen plana; aquí es una página con el patrón de Preguntas frecuentes y Facturación |
| Apartado 1 | Recomendación (MP-08) | «Tarjeta de crédito o débito», en singular, también en el desplegable |
| Logos | Recomendación | Son solo para mostrar la propuesta; para TI, los archivos oficiales de cada marca |
| Plazos fijos (tarjeta) | Por confirmar (negocio) | El PDF no dice qué plazos hay ni con qué bancos |
| «Solo es aplicable…» | Por confirmar (negocio y TI) | Cómo sabe el cliente si tiene una oferta de préstamo activa y dónde la ve en la web |
| Pago a un plazo | Recomendación (MP-04 y MP-08) | «Paga tu compra en un solo pago», a confirmar con negocio |
| Aviso de disponibilidad | Recomendación (MP-08) | «tu oferta de préstamo» en lugar de «tu cuenta» |
| Apartado 3, Préstamo BAZ | Por confirmar (negocio) | Si ya se puede usar en la web; Preguntas frecuentes no lo menciona |
| «Antes de finalizar tu compra» | Recomendación (MP-07) | Quitar el bloque, como en la v5 |

## Cómo se comprobó

- Capturas del frame y de la sección completa.
- Un script que no encontró hijos que se salen de su contenedor ni anotaciones encimadas.

## Pendiente

- **Las respuestas** de negocio y TI a lo que está por confirmar.
- **Elegir versión** entre la v5 y la v6.
- **Tablet y móvil:** hechos el 24 nov en el archivo «Marketplace páginas del footer» (ver abajo).
- **Migas:** confirmar si se quedan en dos niveles en todas las páginas. Preguntas frecuentes y la v5
  siguen con tres.

## Tablet y móvil en el archivo «Marketplace páginas del footer» (24 nov)

El equipo pasó las páginas del footer a un archivo propio, **Marketplace páginas del footer**
(`aXlxq4hu8Uh657I8jMao3l`), con una página para cada sección (01 a 06). La v6 de Métodos de pago está
en «01-metodos-de-pago-(propuesta)», sección `29:3642`:
- **Escritorio:** `29:3643`.
- **Tablet 744:** `56:576`, nuevo.
- **Móvil 440:** `56:1523`, nuevo.

**Cómo se armaron:** copian el escritorio de ese archivo y siguen los cortes que Beto ya usa en Envíos,
Cambios y devoluciones y Soluciones para negocios:

| | Tablet 744 | Móvil 440 |
|---|---|---|
| Navbar y footer | Variante `Device=Tablet` | Variante `Device=Mobile` (footer con acordeón cerrado) |
| Margen lateral | 119 px | 24 px |
| Franja | 32 px arriba y abajo | 24 px |
| Título de la página | `mp/section-heading` lg, como en Envíos | `mp/section-heading` sm (32 px) |
| Títulos de apartado | lg, igual que en escritorio | sm |
| Fila de lectura | En dos renglones | En dos renglones |

- **En la franja,** el título pasó a ser una instancia de `mp/section-heading`, como en las páginas de
  Beto. Así baja a «sm» en móvil sin cambiar estilos a mano. Se ve igual que en escritorio.
- **Lo demás se mantiene:**
  - las migas;
  - el desplegable de navegación;
  - las filas;
  - los logos;
  - los avisos;
  - «Volver arriba».

  Se adaptan al ancho con auto layout.
- **Anotaciones:** se quedan solo junto al escritorio.
- **Cómo se comprobó:** con capturas de los dos frames, y con un script que no encontró textos de alto
  fijo, contenido recortado ni nada más ancho que la pantalla.

**Cambios del equipo en el escritorio de ese archivo, que tablet y móvil copian tal cual:**
- **El orden:** los apartados van Préstamo Totalplay, Préstamo BAZ y Tarjetas.
- **Las etiquetas:** dicen «Opción 2», «Opción 3» y «Opción 1», en ese orden.
- **El desplegable** sigue mostrando «Tarjetas de crédito y débito», que ahora es el último apartado.
