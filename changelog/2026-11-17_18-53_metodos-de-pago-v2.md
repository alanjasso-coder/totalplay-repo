# Métodos de pago, propuesta v2 en Figma

**Fecha:** 2026-11-17 18:53
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **La v2 de la página Métodos de pago:**
  - Se construyó en Figma en escritorio, tablet y móvil, con un frame de comprobación a 360 px.
  - Aplica la auditoría de UX y accesibilidad, puntos MP-01 a MP-13.
  - Está en marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página `3684:2`, sección
    `3694:2006`.
- **La alternativa sin Préstamo BAZ** está en la sección `3695:3817`. Solo cambian el índice y «Con
  qué puedes pagar».
- **La v1** sigue sin cambios.
- **Los cambios principales:**
  - se corrigió el corte de tarjetas en tablet;
  - se quitó el dato «3 · 5 · 7» y quedó un bloque «Plazos» con aviso de CAT;
  - cada método se explica en «Quién puede usarlo», «Cómo pagar» y «Si algo sale mal»;
  - se añadió el bloque «Por ahora no aceptamos»;
  - un índice visible sustituye al desplegable;
  - se quitaron las repeticiones y las preguntas frecuentes pasaron a ser 6;
  - los términos están unificados;
  - el contacto tiene enlaces;
  - el botón del kit tiene contraste;
  - las migas de pan llevan «Ayuda» sin enlace;
  - las cabeceras miden lo mismo y «Ver detalle» queda alineado.
- **Las piezas nuevas** están en la sección `3693:1964` y no se tocó ninguna pieza de la v1:
  - `mp/anchor-link`, `mp/paso`, `mp/por-confirmar`, `mp/breadcrumb-v2` y `mp/contact-card-v2`;
  - copias v2 de `faq-item` y `method-card`, con estado focus.
- **Las notas en Figma:**
  - accesibilidad para TI;
  - para Beto: índice, piezas y botón;
  - para Jessica: el WhatsApp del footer y el footer a 360 px;
  - para negocio: lo que está por confirmar;
  - el contraste medido.
- **Cómo se comprobó:** con capturas de cada frame, de la alternativa y del de 360. Además, scripts
  que buscan contenedores de alto fijo (no encontraron ninguno) y que buscan términos prohibidos en
  los textos.

## Qué se modificó

- `Footer/07-metodos-de-pago-v2.md` (nuevo): nodos, piezas, qué se hizo en cada punto y cómo se
  comprobó, lo que no se cumplió del todo, las notas y cómo sacar la versión para TI.
- `Footer/06-propuesta-metodos-de-pago.md`: estado (la sustituye la v2).
- `Footer/README.md`: estado, tabla de archivos y pendientes.

## Por qué

- **Qué pidió Alan:** una v2 que aplicara los hallazgos de la auditoría, sin tocar la v1, el kit ni
  el header y el footer de Jessica.
- **Lo que queda abierto:**
  - **El footer de Jessica se rompe a 360 px:** parte palabras y recorta el logo y los enlaces
    legales. Queda en una nota para Jessica.
  - **El contenido de negocio sigue por confirmar.**
