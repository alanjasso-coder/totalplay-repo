# Métodos de pago, propuesta v3: texto del PDF con la forma de la auditoría

**Fecha:** 2026-11-18 10:14
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **La v3 de Métodos de pago** está en Figma, en escritorio, tablet y móvil (sección `3718:2948`).
  Parte de la v2.
- **Qué lleva:**
  - el texto del PDF actual, casi literal;
  - la forma de la auditoría: índice, jerarquía, tarjetas y estados de foco.
- **El criterio**, que Alan eligió con tarjetas de preguntas:
  - si el PDF choca con la auditoría, gana el PDF y al lado va la recomendación;
  - lo que el PDF no dice se queda, marcado como propuesta.
- **Las piezas nuevas:** `mp/propuesta`, la etiqueta morada «Propuesta de diseño · no está en el
  PDF», y `mp/recomendacion`, el recuadro punteado.
- **Los cuatro choques marcados:**
  - el nombre «Tarjetas de crédito y débito»;
  - «Pago a un plazo»;
  - «tu cuenta»;
  - «Antes de finalizar tu compra».
- **Cómo se comprobó:** capturas de los tres tamaños, más un script que busca contenedores de alto
  fijo (no encontró ninguno) y encimes con otras secciones (tampoco).
- **Lo que cambió en el archivo desde el 17 nov:** ya no están la v1 y su sección de piezas. También
  faltan las notas y el texto de estado de la v2, y se renombró la sección de piezas. No se restauró
  nada, y la v3 sigue esa limpieza: va sin notas ni texto de estado.

## Qué se modificó

- `Footer/08-metodos-de-pago-v3.md` (nuevo).
- `Footer/README.md`: estado, tabla de archivos y pendientes.
- `Footer/06-propuesta-metodos-de-pago.md` y `Footer/07-metodos-de-pago-v2.md`: estado.

## Por qué

- **Qué pidió Alan:** una v3 «ligada más al PDF en cuanto al contenido» que siguiera tomando en
  cuenta las recomendaciones.
- **El problema de la v2:** el texto venía casi todo del encargo de la auditoría, no del PDF.
