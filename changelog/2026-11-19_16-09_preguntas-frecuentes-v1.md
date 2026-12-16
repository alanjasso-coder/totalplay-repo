# Preguntas frecuentes: texto del PDF y propuesta v1 en Figma

**Fecha:** 2026-11-19 16:09
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **El texto del PDF:** se leyó completo desde el navegador, sin descargarlo.
  - Es el mismo PDF del 17 nov, con la misma huella.
  - Se guardó literal en `Footer/11-preguntas-frecuentes-texto-pdf.md`: 3 grupos y 17 preguntas.
  - Junto al texto va lo que el diseño tiene que resolver: está escrito para la app, tiene huecos,
    contradicciones de plazos, la factura, el Préstamo BAZ, el nombre de la tienda y erratas.
- **La propuesta v1 en Figma:** está en marketplace-UX-UI-refinement, página nueva
  «10-preguntas-frecuentes (propuesta)» (`3800:6116`), y son 3 frames de escritorio, uno por pestaña.
  - Parte de la v5 de Métodos de pago, para ser consistente con ella y con Términos y condiciones.
  - Encabezado de Términos: franja con brillo, migas, etiqueta, título y pestañas tipo píldora.
  - Navegación del documento, fila de lectura, «Volver arriba» y el header y el footer de Jessica.
  - Preguntas en acordeón con el texto literal, y al lado recomendaciones y marcas de «por
    confirmar».
- **Lo que decidió Alan con tarjetas:**
  - pestañas con los 3 grupos;
  - el PDF literal, con marcas;
  - solo escritorio, en una página nueva.
- **Cómo se comprobó:** con capturas, y un script que busca contenedores de alto fijo (no encontró
  ninguno).

**Ajuste del mismo día (Alan):**
- **Una sola página:** los 3 frames pasaron a ser uno solo (`3800:6120`) con todo el contenido, y los 3
  grupos van seguidos.
- **Atajos:** las píldoras de arriba llevan a cada grupo con un «Scroll to» en el prototipo.
- **Limpieza:** se borraron los frames 2 y 3.

## Qué se modificó

- `Footer/11-preguntas-frecuentes-texto-pdf.md` (nuevo).
- `Footer/12-preguntas-frecuentes-v1.md` (nuevo).
- `Footer/README.md`: tabla de archivos.

## Por qué

Es la segunda sección del footer que Alan pidió. Tiene que ser consistente con la UI y los componentes
de Términos y condiciones y de Métodos de pago.

**Segundo ajuste (Alan):**
- **Fuera de la página:** las 16 anotaciones (aviso general, recomendaciones y «por confirmar»)
  salieron del frame y van en una columna a la derecha.
- **Cómo apuntan:** cada una con una línea y un punto que llega a su pregunta; el aviso general llega
  al título.
- **El frame:** quedó solo con el contenido de la página y pasó de 3,861 a 3,021 px de alto.

**Tercer ajuste (Alan):**
- **Preguntas:** las 17 quedaron abiertas para que se vea cada respuesta; antes solo estaba abierta la
  primera de cada grupo.
- **Anotaciones:** se reacomodaron a la altura de su pregunta, con sus líneas.
- **El frame:** mide 5,613 px de alto.
