# Métodos de pago · v4 (patrón de Legales)

**Fecha:** 2026-11-18.
**Dónde:** Figma «marketplace-UX-UI-refinement» (`C3CXTEKITTvZQWXsqnwSg9`), página
«09-metodos-de-pago (propuesta)» (`3684:2`), sección «Métodos de pago · propuesta v4 · patrón Legales
(18 nov 2026)» (`3744:5671`). Frame de escritorio 1280: `3744:5672`. Tablet y móvil todavía no existen.
**Origen:** copia de la v3 (`3718:2951`); la v3 no se tocó.

## Por qué existe

En la daily del 18 nov ([transcripción](../../fuentes/transcripciones/2026-11-18_avances-de-sellers-y-marketplace.txt))
Beto y Jessica señalaron tres cosas de la v3:
- los degradados iban al revés y en el tono equivocado;
- los bordes redondeados no seguían lo de la landing;
- había componentes inventados.

Alan pidió revisar el UI kit y la página «03 - Legales» de Beto (archivo «Landing onboarding y
correos», `2NzMBuJHrpQgSGhs1hW6lb`, nodo `375:2341`) para ver qué se podía retomar.

## Qué cambió frente a la v3

| Cambio | De dónde sale |
|---|---|
| **Franja gris arriba**, con las migas de pan y el título (eyebrow «SERVICIO AL CLIENTE», H1 y descripción). Usa la variable `gray/50`. | Patrón de Legales, que usa `#f5f5f5` sin variable. `gray/50` es el token más cercano y Foundations lo marca como «propuesto» |
| **Navegación del documento con el `dropdown` de Shop** («NAVEGACIÓN DEL DOCUMENTO»), en lugar de los 8 enlaces de ancla locales (`mp/anchor-link`) y su título «En esta página» | Patrón de Legales; el dropdown es componente publicado de Shop |
| **Fila «Servicio al cliente · Métodos de pago / Lectura continua · 8 apartados»**, con el estilo Label/SemiBold y las variables `core/black-primary` y `gray/700` | Patrón de Legales, que lo tiene con texto sin estilo |
| **Degradados de las 3 tarjetas de método:** 500 → 300 de su color (amarillo, rosa y morado), con el tono oscuro primero y el ángulo de 45° copiado del estilo `gradient/alert/info/45` de Foundations | Comentario de Beto y Jessica; el «45» de Beto es el ángulo de los degradados de Foundations |
| **Tarjetas de método y de contacto con `radius/16`**, en lugar de `radius/8` | La landing usa 16 en sus tarjetas |
| **Indicador de los títulos con `radius/full`**, en lugar de un radio fijo de 7 | Tokens de Foundations |
| **Los 3 avisos tipo «info» con el estilo `gradient/alert/info/45`** | El mismo relleno que usa `alert-notice` de Shop |

**«Servicio al cliente» en lugar de «Ayuda» (18 nov, decisión de Alan).** «Centro de ayuda» era una
propuesta nuestra del alcance del 11 nov, apoyada en las rutas ocultas `/ayuda`, `/contacto` y
`/preguntas-frecuentes` (F-17), pero negocio no la ha validado. Hoy Métodos de pago es un PDF en la
columna «Servicio al cliente» del footer. En la v4 cambiaron las migas («Inicio › Servicio al cliente ›
Métodos de pago»), el eyebrow del H1 («SERVICIO AL CLIENTE») y la fila de lectura. Se quedan «¿Necesitas
ayuda?» y «Estamos para ayudarte», porque son texto y no el nombre de la sección.

Se queda igual: el header y el footer de Jessica, y el botón «Volver arriba» (button de Shop,
primario con Neutro=on).

## Solo lo que dice el PDF (18 nov, pedido de Alan)

Alan pidió quitar de la v4 todo lo que no venga en el PDF de Métodos de pago. Lo quitado estaba en la
v3, pero la noche del 18 nov la v3 ya no estaba en el archivo, porque alguien borró su sección. Se
puede recuperar del historial de versiones de Figma. La v5
([10-metodos-de-pago-v5.md](./10-metodos-de-pago-v5.md)) parte de esta v4.

**Se quitó:**
- **El resumen de arriba,** «Con qué puedes pagar»: las tres tarjetas con degradado y sus enlaces «Ver
  detalle». El PDF presenta cada método una sola vez, y su texto ya está en cada sección. Con él se
  fueron los degradados 500 → 300 y el `radius/16` de las tarjetas.
- **El aviso «Por ahora no aceptamos».**
- **Bloques de propuesta,** que no están en el PDF:
  - «Quién puede usarlo» de tarjetas;
  - los dos «Cómo pagar» con pasos (tarjetas y Préstamo Totalplay);
  - los tres «Si algo sale mal».
- **Las preguntas frecuentes y el bloque de contacto.**
- **Todas las marcas de «por confirmar»:** las notas «Nombre del crédito», «CAT y total a pagar» y
  «¿Está activo?», y los textos entre corchetes.
- **Las cuatro recomendaciones de la auditoría:** MP-04, MP-07 y las dos de MP-08.
- **Las etiquetas «MÉTODO 01/02/03»** de los títulos de sección. Se ocultaron en la instancia de
  `mp/section-heading`.
- **Los subtítulos que inventamos para los bloques:** «Redes que aceptamos», «Pago seguro», «Quién
  puede usarlo», «Modalidades», «Disponibilidad» y «Cómo pagar». Sin ellos, los bloques pasaron a una
  sola columna. Solo se quedan los subtítulos que trae el PDF: «Plazos fijos» y «Disponible en pagos
  semanales».

**Se corrigió para que diga lo mismo que el PDF:** el bloque de BAZ. Ahora el título es «Disponible en
pagos semanales» y el texto, «Consulta los términos y condiciones de tu Préstamo BAZ en todo
momento.». Antes el título era «Pagos semanales».

**Se queda, aunque no está en el PDF.** Es la estructura de la página y no contenido:
- el header y el footer;
- las migas de pan;
- el eyebrow «SERVICIO AL CLIENTE»;
- el dropdown de navegación, que ahora muestra «Tarjetas de crédito y débito»;
- la fila «Lectura continua · 4 apartados»;
- «Volver arriba».

Si también se quitan, es decisión de Alan.

**Diferencia de puntuación:** los subtítulos de cada método llevan punto final y el PDF no. Viene de
la v3.

## Lo que sigue pendiente

- **Piezas locales sin equivalente publicado:**
  - `mp/notice`: espera a que Beto publique `alert-notice`.
  - `mp/section-heading`: su equivalente (`heading`) vive solo en el archivo de Beto, que no es
    librería.
  - `mp/breadcrumb-v2`: no existe en ningún lado.
  - `mp/method-card-v2`, `mp/faq-item-v2`, `mp/contact-card-v2` y `mp/paso` ya no se usan en la v4.
- **Títulos:** están en Sofia Sans ExtraBold sin estilo, igual que en la landing y en Legales, pero el
  H1 del kit es Manrope. Lo decide Beto.
- **Logos:** los de las tarjetas, del Préstamo y de BAZ siguen como marcadores.
- **Tablet y móvil:** no están armados.
- **Revisión:** falta revisarlo con Beto y Jessica.

## Encabezado igual al de Términos y condiciones (19 nov, pedido de Alan)

El encabezado se alineó con el de Términos y condiciones (página «03 - 👨‍⚖️ Legales» del archivo de
la landing, frame `375:2342`):
- **Franja:** gris #F5F5F5, el mismo de Legales y también sin variable, en lugar de `gray/50`
  (#E7EAEF, azulado).
- **Brillo difuminado:** es la misma imagen de Legales (`90ec4e8f…`), con el mismo tamaño, giro
  (82.8°), posición, recorte y opacidad del 50 %. Va detrás del contenido, en el frame
  `3793:6122`.
- **Fila de lectura:** en mayúsculas, con el texto de la derecha en `gray/500` y una línea inferior de
  1 px en `gray/300` de lado a lado.
- **Lo que se mantiene, por decisión de Alan:** las migas de pan y la descripción. No lleva pestañas,
  porque los métodos de pago no cambian por vertical, que se sepa.

Además, los logos ya no son marcadores: desde el 19 nov son los de `mp/logo-marca`.
