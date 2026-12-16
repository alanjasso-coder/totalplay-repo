# 07 · Métodos de pago, propuesta v2

**Estado (2026-11-18):** la sustituye la v3, que devuelve el contenido al PDF (ver
[08-metodos-de-pago-v3.md](./08-metodos-de-pago-v3.md)).
- La noche del 18 nov la v2 ya no estaba en el archivo. Se recuperó del historial de versiones
  (17 nov, 6:48 pm) en su lugar original, con nodos nuevos: sección v2 `3760:1253` y alternativa sin
  BAZ `3760:1715`. Sus piezas siguen en el frame «piezas v2» (`3693:1965`), que nunca se borró. Los
  nodos de la tabla de abajo son los originales.
- El 18 nov ya no estaban sus notas ni su texto de estado, y la v1 se había borrado del lienzo.
- Lo de «Notas que quedaron en Figma» describe cómo se entregó el 17 nov.

**Estado original (2026-11-17):** construida en Figma y revisada con capturas. Aplica la auditoría de UX y
accesibilidad (MP-01 a MP-13) sobre la v1, que sigue intacta
([06-propuesta-metodos-de-pago.md](./06-propuesta-metodos-de-pago.md)).
**Dónde está:** archivo marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página
[09-metodos-de-pago (propuesta)](https://www.figma.com/design/C3CXTEKITTvZQWXsqnwSg9/marketplace-UX-UI-refinement?node-id=3684-2),
debajo de la v1.

## Nodos

| Qué | Nodo |
|---|---|
| Sección «Métodos de pago · propuesta v2 (17 nov 2026)» | `3694:2006` |
| Escritorio 1280 | `3694:2010` |
| Tablet 744 | `3694:2069` |
| Móvil 440 | `3694:2128` |
| Móvil 360 · comprobación | `3695:4064` |
| Notas v2 (al lado de los frames) | `3696:4552` |
| Sección «v2 · alternativa sin Préstamo BAZ» | `3695:3817` |
| Sin BAZ: escritorio, tablet y móvil | `3695:3821`, `3695:3902`, `3695:3983` |
| Sección «🧩 Piezas v2 (locales, no publicar)» | `3693:1964` |

## Piezas nuevas

Las piezas de la v1 no se tocaron. Las v2 son piezas nuevas o copias de las de la v1.

| Pieza | Nodo | Qué es |
|---|---|---|
| `mp/anchor-link` | `3693:1994` | Enlace del índice. Estados normal, hover y focus. Alto mínimo de 24 px en escritorio y 44 px en móvil |
| `mp/paso` | `3693:1971` | Paso numerado de «Cómo pagar», con un pendiente opcional |
| `mp/por-confirmar` | `3693:1967` | Marca amarilla en línea para lo que está por confirmar. Es una pieza de trabajo |
| `mp/breadcrumb-v2` | `3693:2018` | «Inicio» es un enlace de 24 px y el segundo nivel va sin enlace. Desde el 19 nov dice «Servicio al cliente», no «Ayuda». Estados normal y focus |
| `mp/contact-card-v2` | `3693:2128` | Cada canal es un enlace visible. Incluye horario, domicilio y el botón del kit `primary` con `Neutro=on`. Estados normal y focus |
| `mp/faq-item-v2` | `3693:2129` | Copia de `mp/faq-item` con estado focus |
| `mp/method-card-v2` | `3693:2152` | Copia de `mp/method-card` con cabecera de 96 px de alto mínimo, «Ver detalle» al fondo y estado focus |

**Foco:** contorno de 2 px en `purple/700` (#6F00C9), a 2 px del elemento. Es un rectángulo
absoluto que no mueve el layout.

## Qué se hizo en cada punto

| ID | Qué se hizo | Cómo se comprobó |
|---|---|---|
| MP-03 | El contenedor de tarjetas tiene alto «hug» en los tres tamaños. Ningún frame de la v2, de la alternativa ni del de 360 tiene contenedores de alto fijo | Captura de tablet y móvil con las tres tarjetas completas, y un script que recorre todos los frames y no encontró ninguno |
| MP-01 | Se quitó `mp/stat`. Ahora un bloque «Plazos» con texto de cuerpo y el aviso «CAT y total a pagar» | Captura del detalle de Préstamo Totalplay en escritorio y 360 |
| MP-02 | Se mantiene BAZ con su aviso «¿Está activo?», y hay una alternativa sin BAZ en tres tamaños. En escritorio son dos tarjetas del mismo ancho (497 px) y del mismo alto | Captura de los tres frames de la alternativa |
| MP-04 | Cada método tiene los bloques «Quién puede usarlo», «Cómo pagar» y «Si algo sale mal». Tarjeta suma «Plazos» y «Pago seguro», y Préstamo Totalplay suma «Plazos». Ya no aparece «pago a un plazo» | Capturas de los tres métodos y auditoría de textos |
| MP-05 | Un aviso `info` «Por ahora no aceptamos», justo después de las tarjetas, marcado por confirmar | Captura en los tres tamaños |
| MP-06 | Un índice «En esta página» con 7 enlaces: en fila que baja de línea en escritorio y tablet, en lista de 44 px en móvil. Lleva la nota para Beto | Capturas de escritorio, tablet, móvil y 360 |
| MP-07 | Se quitó «Antes de finalizar tu compra». Las tarjetas tienen una frase y «Ver detalle». Hay 6 preguntas frecuentes, cerradas y con respuesta «[Por confirmar]» | Captura de escritorio |
| MP-08 | Los términos se unificaron. «Amex» solo aparece en el logo y «crédito TP GO» solo en su aviso por confirmar. No se usa «tu cuenta» | Script que busca los términos en los textos de los cuatro frames |
| MP-09 | Tarjeta de contacto v2 con teléfono, WhatsApp y correo como enlaces, horario y domicilio por confirmar. Lleva la nota para Jessica | Captura de escritorio y 360 |
| MP-10 | Nota «Accesibilidad · para TI» y variantes focus en las 5 piezas interactivas | Captura de las notas y de las piezas |
| MP-11 | Se usa `button` `primary` con `Neutro=on`: su fondo da 12.86:1 sobre blanco. La nota para Beto explica por qué el `Neutro=off` no sirve como límite del botón | Captura del contacto y medición de colores del kit |
| MP-12 | Migas de pan v2: «Inicio» es un enlace de 24 px y el segundo nivel va sin enlace. Desde el 19 nov dice «Servicio al cliente», como en el footer | Captura |
| MP-13 | Las tres cabeceras miden 96 px, «Ver detalle» queda alineado abajo (las tres tarjetas miden 296 px) y la tipografía no se cambió | Medición y captura de escritorio |

**Contraste del título de BAZ:** se calculó sobre los colores reales del degradado, de `purple/100` a
`purple/500`, y el título es #0E101B.
- El mínimo es 3.62:1 en el tramo que ocupa el título, con la tarjeta de 326 px de escritorio.
- En el extremo del degradado baja a 3.41:1.
- Pasa 3:1.

En las otras tarjetas, la rosa da un mínimo de 5.29:1 y la amarilla 15.87:1.

## Lo que no se cumplió del todo

- **El footer de Jessica falla a 360 px:**
  - parte palabras en la franja de beneficios («confia-bles», «seguri-dad»);
  - recorta a la derecha el logo y el enlace «Políticas de compra».

  No se tocó, por la regla del encargo. Queda en la nota para Jessica. El contenido de la página no
  se corta ni se encima a 360 px.
- **Una frase sigue con «o»:** la de «Quién puede usarlo» de Tarjeta dice «una tarjeta Visa,
  Mastercard o American Express», como pide el copy de MP-04. Con «y» la frase no tendría sentido. En
  el resto del texto se usa «Visa, Mastercard y American Express».
- **Los enlaces no tienen estilo propio:** el subrayado se aplicó sobre «Body/SemiBold» sin desligar
  el estilo, porque el kit no tiene un estilo de texto para enlaces (ver
  [05-ui-kit.md](./05-ui-kit.md)).
- **«Ver detalle» no lleva subrayado:** se distingue por la flecha.

## Notas que quedaron en Figma

- **Para TI:** «Accesibilidad · para TI».
- **Para Beto:**
  - el índice rompe el precedente del desplegable de Legales;
  - las piezas nuevas que hay que subir al kit y la tipografía pendiente;
  - el contraste del botón.
- **Para Jessica:** el WhatsApp «000 567 3456» del footer contradice el contacto, y el footer se
  rompe a 360 px.
- **Para negocio:** la lista de todo lo que está por confirmar.
- **Otras:** el contraste medido, y que la v1 sigue con su contenedor de alto fijo en tablet.

## Cómo sacar la versión para TI

Todas las capas cuyo contenido está por confirmar se llaman «⚠ por confirmar · …». Hay que
seleccionarlas por nombre y retirarlas. Varias de esas capas están dentro de instancias, como el
pendiente de `mp/paso` o el horario, el número de WhatsApp, el correo y el domicilio de
`mp/contact-card-v2`; esas se ocultan.

**Ojo:** si se retiran todas, también desaparecen:
- las 6 preguntas frecuentes, porque sus respuestas están por confirmar;
- el bloque «Por ahora no aceptamos» y su enlace del índice.

## Pendiente

- Revisar la v2 con Beto: el índice, las piezas nuevas y la tipografía.
- Llevar a negocio la lista de lo que está por confirmar.
- Hacer el prototipo navegable (es otra tarea).
- Hacer la ficha para TI.
