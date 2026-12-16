# 14 · Facturación, propuesta v1

**Estado (2026-11-19):** primera versión en Figma, solo en escritorio, revisada con capturas.
**Ya no está en Figma:** su sección desapareció de la página 12 la tarde del 19 nov, después de que
Alan pidió quitar las tarjetas. La sustituye la v2 ([15-facturacion-v2.md](./15-facturacion-v2.md)).
Los nodos de abajo son los que tenía.
**Dónde está:** archivo marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página nueva
«12-facturacion (propuesta)» (`3818:6116`), sección «Facturación · propuesta v1 (19 nov 2026)»
(`3818:6117`). Va en la página 12 porque la 11 ya es «11-envíos-(propuesta)», que no hizo esta sesión.

| Pieza | Nodo | Contenido |
|---|---|---|
| Facturación · escritorio 1280 | `3818:6118` | La página: header de Jessica, franja, navegación del documento, fila de lectura, 2 tarjetas, el aviso «Información importante», «Volver arriba» y el footer de Jessica. Mide 2,648 px de alto |
| anotaciones (fuera de la página) | `3820:616` | 10 anotaciones, cada una con su línea y su punto |

**Contenido:** el del PDF, literal ([13-facturacion-texto-pdf.md](./13-facturacion-texto-pdf.md)).
El PDF es la imagen de un modal; aquí pasa a ser una página.

## Cómo está armada (consistente con Términos, Métodos de pago v5 y Preguntas frecuentes)

Parte de una copia de la v5 de Métodos de pago (la v5 no se tocó). Por eso comparte el header y el
footer de Jessica, la franja con el brillo de Legales, la navegación del documento, la fila de
lectura y «Volver arriba».

- **Franja:**
  - migas «Inicio › Servicio al cliente › Facturación»;
  - etiqueta «SERVICIO AL CLIENTE» y título «Facturación»;
  - descripción: el subtítulo y la introducción del PDF, seguidos.
- **Navegación del documento:** el desplegable del kit, con «¿Qué necesito para solicitar mi
  factura?».
- **Fila de lectura:** «SERVICIO AL CLIENTE · FACTURACIÓN / LECTURA CONTINUA · 3 APARTADOS».
- **Tarjeta 1, «¿Qué necesito para solicitar mi factura?»** (cabecera morada 500 → 300 a 45°, ícono
  `receipt-long`):
  - la frase del PDF;
  - los 6 datos en una cuadrícula de 2 columnas, cada uno con un ícono del kit:

    | Dato | Ícono |
    |---|---|
    | Número de pedido | `shopping-bag` |
    | RFC | `account-circle` |
    | Código Postal | `pin-drop` |
    | Régimen fiscal | `account-balance-wallet` |
    | Uso de CFDI | `description` |
    | Correo electrónico (Opcional) | `mail` |

  - «Tip», como aviso de información (copia de alert-notice);
  - «Tiempo de emisión y entrega» (`schedule`) y «Envío por correo electrónico» (`mail`), como filas
    con descripción.
- **Tarjeta 2, «¿Cómo solicito mi factura?»** (cabecera morada, ícono `support-agent`):
  - la frase del PDF;
  - **dos canales lado a lado, del mismo alto:**
    - **Por teléfono** (`call`): «Llama al», el número en grande y la indicación del PDF.
    - **Por WhatsApp** (`chat`): sus dos líneas del PDF.
  - **Botones:** cada canal lleva el botón primario negro del kit, el mismo de «Volver arriba»:
    «Llamar ahora» y «Solicitar por WhatsApp».
- **«Información importante»:** aviso de información con sus dos párrafos.

Las filas, la cuadrícula y los canales usan los tokens de option-card de la v5 (blanco, borde
gray/300, radio 8, espaciado 16).

**Íconos:** el kit no tiene ícono de WhatsApp, así que se usó `icon/chat`.

## Lo que se decidió sin preguntar (para revisar con Alan)

- **Las dos cabeceras van moradas.** En la v5 cada método tenía su color; aquí ninguna sección tiene un
  color propio.
- **Los datos van en 2 columnas y sin descripción,** porque el PDF solo da los nombres.
- **«Tip» e «Información importante» van como avisos del kit.**
- **El texto es literal,** incluso «seller» y «(Opcional)». Los cambios propuestos van en las
  anotaciones.

## Anotaciones fuera de la página

Siguen el patrón de Preguntas frecuentes:
- **Dónde van:** fuera del frame, cada una con una línea y un punto que llegan a lo que anotan.
- **Línea morada punteada:** recomendación.
- **Línea gris continua:** por confirmar.

Ocho van en la columna de la derecha. Las dos del canal de teléfono van **a la izquierda**, porque su
línea cruzaría por encima de la tarjeta de WhatsApp.

| Apunta a | Tipo | Qué dice |
|---|---|---|
| Título | Recomendación | El PDF es la imagen de un modal; aquí es una página con el encabezado de Términos y Métodos de pago |
| Cuadrícula de datos | Por confirmar (Jurídico o área fiscal) | El CFDI 4.0 también pide el nombre o la razón social y el código postal del domicilio fiscal; el PDF no pide el nombre |
| Correo electrónico (Opcional) | Por confirmar (negocio y TI) | Es opcional, pero la factura se envía al correo |
| Tiempo de emisión y entrega | Por confirmar (negocio y área fiscal) | No dice hasta cuándo se puede pedir la factura |
| Tiempo de emisión y entrega | Recomendación | Decir «vendedor» en lugar de «seller» |
| Cabecera de la tarjeta 2 | Por confirmar (TI) | `/facturacion` da 404 y no hay formulario en línea |
| Número de teléfono (izquierda) | Recomendación | Un solo formato en todo el sitio: el footer publicado dice «01-800-510-0510»; el «01» ya no se marca desde 2019 |
| Botón «Llamar ahora» (izquierda) | Recomendación | En la web, «Llamar ahora» es un enlace `tel:` y «Solicitar por WhatsApp» abre el chat |
| Canal de WhatsApp | Por confirmar (negocio) | No da número ni horario; el footer muestra «000 567 3456» y Preguntas frecuentes da de 9:00 a 22:00 h |
| Información importante | Por confirmar (negocio) | Aquí la factura se pide a Totalplay Shop y la emite el vendedor; Preguntas frecuentes dice que se pide directo al vendedor |

Para sacar la versión para TI basta con quitar ese grupo: el frame no tiene marcas dentro.

## Cómo se comprobó

- Capturas del frame, de la franja y de la sección completa.
- Un script que busca hijos que se salen de su contenedor y textos de alto fijo: no encontró ninguno.
- Las 10 anotaciones no se enciman, y cada una tiene su línea y su punto.

## Arreglo de paso: migas de pan (19 nov)

Las migas de pan de Facturación y de Preguntas frecuentes perdieron el nivel «Servicio al cliente»
mientras se armaba esta página.
- **Lo que estaba bien:** el componente `mp/breadcrumb-v2` y las migas de Envíos.
- **El arreglo:** se cambiaron las dos instancias por otras nuevas del mismo componente.
  - Facturación: `3823:6578`.
  - Preguntas frecuentes: `3823:7457`.
- **La causa:** no se sabe. El archivo lo editan varias personas a la vez.

## Pendiente

- **Las respuestas** de negocio, Jurídico o el área fiscal, y TI, a lo que está por confirmar.
- **Tablet y móvil.**
- **El prototipo:** la navegación del documento y los enlaces de los dos botones.
- **La ficha para TI en Notion.**
