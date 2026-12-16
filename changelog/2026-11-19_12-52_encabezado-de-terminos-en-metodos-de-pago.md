# Encabezado de Términos y condiciones en Métodos de pago (v4 y v5)

**Fecha:** 2026-11-19 12:52
**Tipo:** Fix
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **Qué pidió Alan:** que la parte de arriba de Métodos de pago use el mismo encabezado que Términos y
  condiciones, para que la UI sea consistente. La referencia es la página «03 - 👨‍⚖️ Legales» del
  archivo «Landing onboarding y correos», frame `375:2342`.
- **Lo que decidió Alan:**
  - aplicarlo en la v4 y la v5;
  - sin pestañas;
  - conservar las migas de pan y la descripción.
- **Lo que cambió en las dos versiones:**
  - **Franja:** gris #F5F5F5, como en Legales.
  - **Brillo difuminado:** es la imagen de Legales, bajada por la API y subida a marketplace-UX-UI-refinement, con la misma geometría, recorte y opacidad. La imagen tiene el mismo hash.
  - **Fila «Lectura continua»:** en mayúsculas, con el texto de la derecha en `gray/500` y una línea de 1 px en `gray/300`.
  - **Título de la v5:** pasó a Sofia Sans ExtraBold 40, como Legales y la v4.
- **Cómo se comprobó:** con capturas, y midiendo la luminosidad junto al borde de la imagen. Es igual
  a la de Legales.
  - La primera captura salió del estado anterior porque se tomó en paralelo con el cambio.

**Ajuste en los slides:** la captura de la propuesta en el slide 2/3 del deck de estatus
(`1ivXvj9TTNIR55ATcQAvWe`) era de la v2, que no tiene el encabezado de Términos. Se cambió:
- **Imagen:** ahora es la parte de arriba de la v5, exportada por la API. Se ve la franja con su brillo,
  la navegación, la fila de lectura y la primera tarjeta.
- **Barra de dirección:** pasó a «Propuesta v5 · Métodos de pago (Figma)».

## Qué se modificó

- `Footer/09-metodos-de-pago-v4.md` y `Footer/10-metodos-de-pago-v5.md`: sección nueva con el
  encabezado.

## Por qué

Términos y condiciones ya está hecho. Para que la UI sea consistente, Métodos de pago tiene que verse
igual en la parte de arriba.
