# 06 · Propuesta de diseño: Métodos de pago

**Estado (2026-11-17):** versión 1. **La sustituye la v2**, que aplica la auditoría de UX y
accesibilidad (ver [07-metodos-de-pago-v2.md](./07-metodos-de-pago-v2.md)). **El 18 nov la v1 ya no
estaba en el lienzo**, ni su sección de piezas: alguien las borró. Esa misma noche se recuperaron del
historial de versiones (17 nov, 6:48 pm) y quedaron en su lugar original con nodos nuevos:
- sección v1: `3760:1063`;
- piezas: `3760:955`. Tres piezas conservaron su nodo original (`mp/section-heading` `3684:275`,
  `mp/logo-placeholder` `3684:288` y `mp/notice` `3684:303`). Las otras seis son copias nuevas:
  `mp/breadcrumb` `3760:959`, `mp/method-card` `3760:969`, `mp/faq-item` `3760:1022`, `mp/stat`
  `3760:1034`, `mp/contact-card` `3760:1038` y `mp/nota` `3760:1060`.

Los nodos de la tabla de abajo son los originales y ya no existen.
**Base:** la revisión de la landing de sellers y de Legales en Figma, más las respuestas de Alan.

**Dónde está:** archivo marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página
[09-metodos-de-pago (propuesta)](https://www.figma.com/design/C3CXTEKITTvZQWXsqnwSg9/marketplace-UX-UI-refinement?node-id=3684-2).

| Qué | Nodo |
|---|---|
| Sección «Métodos de pago · propuesta v1 (17 nov 2026)» | `3685:103` |
| Escritorio 1280 | `3685:107` |
| Tablet 744 | `3685:847` |
| Móvil 440 | `3685:1533` |
| Notas de origen (al lado de los tres tamaños) | `3685:2191` |
| Sección «🧩 Piezas de la propuesta (locales, no publicar)» | `3684:256` |

## Decisiones

| Tema | Decisión |
|---|---|
| Dónde se construye | En marketplace-UX-UI-refinement, porque el archivo de la landing es de solo lectura para la cuenta con la que se trabajó (Alan eligió este archivo el 17 nov) |
| Header y footer | Los del Shop que hizo Jessica en este mismo archivo, página «06-header y footer», sección «🧩 Componentes»: `navbar` (`3093:11374`) y `footer` (`3105:14923`). Se usan como instancias, sin sesión iniciada |
| Estructura | Migas de pan → encabezado → navegación del documento → tarjetas con todos los métodos visibles → detalle por método → antes de pagar → preguntas frecuentes en acordeón → contacto → volver arriba |
| Contenido | El del PDF actual. Lo dudoso va en avisos amarillos «Por confirmar» |
| Tamaños | Escritorio 1280, tablet 744 y móvil 440 |

**Por qué esta estructura:**
- Amazon México y Mercado Libre muestran todos los métodos de pago a la vez, con logos y condiciones.
- «No aceptaron mi método de pago» es la 4.ª razón de abandono en México (AMVO 2026).
- Se descartó el selector lateral de la landing porque esconde los métodos detrás de clics.

## Qué tiene la página

1. **Header** del Shop (Jessica).
2. **Migas de pan:** Inicio › Ayuda › Métodos de pago. El 19 nov pasó a «Inicio › Servicio al
   cliente › Métodos de pago», porque en el footer la página está en «Servicio al cliente».
3. **Encabezado:** «Centro de ayuda» / «Métodos de pago» y una frase. El 19 nov la etiqueta pasó a
   «Servicio al cliente».
4. **Navegación del documento:** el `dropdown` del kit, con la etiqueta «Ir a la sección» y el
   texto «Elige una sección». Mide 400 px en escritorio y tablet y ocupa todo el ancho en móvil.
5. **Con qué puedes pagar:** tres tarjetas, una por método.
   - Tarjetas de crédito y débito, en amarillo, con los logos Visa, Mastercard y Amex como marcador.
   - Préstamo Totalplay, en rosa, con la condición «solo clientes con oferta de préstamo activa».
   - Préstamo BAZ, en morado, con el aviso de que falta confirmar si está activo.

   Van en fila en escritorio, con la misma altura, y en columna en tablet y móvil.
6. **Detalle por método** («Método 01, 02, 03»):
   - **Tarjetas:** plazos fijos y pago seguro.
   - **Préstamo Totalplay:** pago a un plazo o plazos fijos, con el dato destacado «3 · 5 · 7 pagos
     fijos disponibles».
   - **Préstamo BAZ:** pagos semanales.
7. **Antes de finalizar tu compra:** el texto del PDF.
8. **Preguntas frecuentes:** cuatro, en acordeón, con la primera abierta.
9. **Contacto**, en una banda gris:
   - teléfono 800 510 0510, WhatsApp y el correo que aparece en los Términos;
   - un botón «Llamar al 800 510 0510».
10. **Volver arriba** (`button` del kit) y **footer** del Shop (Jessica).

## Lo que está por confirmar

Va en avisos amarillos dentro del diseño, para que negocio lo vea donde importa.

| Tema | Quién decide |
|---|---|
| Bancos participantes, montos mínimos y si hay meses sin intereses | Negocio |
| Nombre del crédito: los Términos dicen «crédito TP GO» | Crédito o Finanzas |
| Mostrar total a pagar y CAT al anunciar pagos a crédito | Jurídico |
| Llamada de validación en 24 h a las compras a crédito (Términos) | Negocio y TI |
| Si el Préstamo BAZ está activo hoy en el checkout | TI |
| Medidas de seguridad del pago | TI |
| Respuesta a «¿Puedo pagar a meses con mi tarjeta?» y «¿Qué hago si mi pago es rechazado?» | Negocio y TI |
| Horario del teléfono, número de WhatsApp y si el correo de los Términos sigue vigente | Negocio |
| Logos de Visa, Mastercard, Amex y BAZ | Marca o marketing |

## De dónde sale cada pieza

| Pieza | Origen |
|---|---|
| `dropdown`, `button`, iconos, estilos de texto, variables de color, radio y espacio | Kit: Shop — Components, Shop — Icons y Shop — Foundations |
| `navbar` y `footer` | Componentes de Jessica en este archivo |
| `mp/section-heading`, `mp/method-card`, `mp/faq-item`, `mp/stat` y `mp/contact-card` | Réplicas locales de la landing de sellers, pendientes de subir al kit |
| `mp/notice` | Réplica temporal de `alert-notice`, que existe en Shop — Components pero no está publicado |
| `mp/breadcrumb` y `mp/logo-placeholder` | Piezas nuevas |
| `mp/nota` | Nota de trabajo para explicar la propuesta; no es parte de la página |

Todas las piezas `mp/*` están en la sección «🧩 Piezas de la propuesta (locales, no publicar)».
Son componentes locales con propiedades de texto y variantes:
- `mp/section-heading`: tamaños `lg` y `sm`.
- `mp/method-card`: tonos amarillo, rosa y morado.
- `mp/notice`: tipos `info` y `por-confirmar`.
- `mp/faq-item`: abierto y cerrado.

## Lo que la propuesta no resuelve

- **El contenido final:** depende de negocio, de Crédito o Finanzas, de TI y de Jurídico (tabla de
  arriba).
- **Subir al kit las piezas locales:** es trabajo de Beto. Son el encabezado de sección, la tarjeta
  de método, el acordeón, el dato destacado, la tarjeta de contacto, las migas de pan y el aviso. El
  header y el footer son de Jessica.
- **La tipografía de los títulos:** usan Sofia Sans ExtraBold, como la landing y Legales. El H1 de
  Shop — Foundations es Manrope Bold 40. Hay que decidir con Beto cuál queda.
- **Lo que falta para el entregable completo:**
  - el prototipo navegable (el selector y «Ver detalle» llevan a cada método, y el acordeón se abre);
  - la ficha para TI en Notion.

## Detalles visuales pendientes

- En escritorio, la cabecera de la tarjeta de Préstamo BAZ es más baja que las otras dos, porque su
  título cabe en una línea.
- El enlace «Ver detalle» no queda alineado abajo en las tres tarjetas.
