# 08 · Métodos de pago, propuesta v3

**Estado (2026-11-19):** **ya no está en el archivo.** El 19 nov la página 09 ya no tenía esta
sección: alguien la quitó, y Alan decidió no reconstruirla. Este documento se queda como registro de
lo que fue la v3.

**Estado original (2026-11-18):** construida en Figma y revisada con capturas en los tres tamaños.

**Qué es:** la v2 con el contenido devuelto al PDF.
- **El texto** es el del PDF actual de Métodos de pago, casi literal.
- **La forma** sigue la auditoría (MP-01 a MP-13): índice, jerarquía H1–H3, tarjetas, accesibilidad y
  estados de foco.

**Criterio acordado con Alan (18 nov):**
- **Si el PDF choca con la auditoría, gana el PDF.** Al lado va la recomendación, y negocio decide.
- **Lo que el PDF no dice se queda**, marcado como propuesta de diseño.

**Dónde está:** archivo marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página
[09-metodos-de-pago (propuesta)](https://www.figma.com/design/C3CXTEKITTvZQWXsqnwSg9/marketplace-UX-UI-refinement?node-id=3684-2),
debajo de la alternativa sin BAZ de la v2.

## Nodos

| Qué | Nodo |
|---|---|
| Sección «Métodos de pago · propuesta v3 (18 nov 2026)» | `3718:2948` |
| Escritorio 1280 | `3718:2951` |
| Tablet 744 | `3718:3056` |
| Móvil 440 | `3718:3168` |
| `mp/propuesta` (pieza nueva) | `3718:2942` |
| `mp/recomendacion` (pieza nueva) | `3718:2944` |

Las dos piezas nuevas están en «🧩 Piezas (locales, no publicar)». Son piezas de trabajo y no van a
TI.

## Cómo leer la página

| Marca | Qué significa | Nombre de la capa |
|---|---|---|
| Texto sin marca | Texto del PDF, casi literal | Lleva «(PDF)» |
| Etiqueta morada «Propuesta de diseño · no está en el PDF» | Contenido de la auditoría que el PDF no tiene | Empieza por «✎ propuesta · …» |
| Recuadro punteado morado | Recomendación de la auditoría que choca con el PDF. Decide negocio | Empieza por «↺ recomendación · …» |
| Amarillo | Por confirmar | Empieza por «⚠ por confirmar · …» |

## Qué viene del PDF

- **Encabezado:** «Conoce las opciones de pago disponibles en Totalplay Shop y elige la que mejor se
  adapte a tus necesidades.»
- **Tarjetas de crédito y débito:**
  - «Paga con tu tarjeta de crédito o débito»;
  - «Aceptamos tarjetas de las principales redes:», con los logos;
  - plazos fijos;
  - pago seguro con tarjeta participante.
- **Préstamo Totalplay:**
  - «Compra ahora y paga con Préstamo Totalplay»;
  - «Solo es aplicable para clientes con oferta de préstamo activa»;
  - «Elige la modalidad que mejor se adapte a ti:», con «Pago a un plazo» y «Plazos fijos» (3, 5 o 7
    pagos);
  - la frase de disponibilidad.
- **Préstamo BAZ:**
  - «Si cuentas con un Préstamo BAZ activo…»;
  - «Selecciona esta opción al momento de tu compra…»;
  - «Disponible en pagos semanales. Consulta los términos y condiciones…».
- **Antes de finalizar tu compra:** vuelve, porque está en el PDF.

## Choques con la auditoría

En los cuatro se deja el texto del PDF y al lado va su recomendación:

| Texto del PDF | Recomendación | Punto |
|---|---|---|
| «Tarjetas de crédito y débito» | Usar «Tarjeta de crédito o débito», en singular | MP-08 |
| «Pago a un plazo: realiza el pago de tu compra conforme al plazo disponible…» | Define el término con el mismo término; propuesta: «Paga tu compra en un solo pago» | MP-04 y MP-08 |
| «…condiciones aplicables a tu cuenta…» | «Tu cuenta» se confunde con la cuenta de la tienda; propuesta: «tu oferta de préstamo» o «tu contrato Totalplay» | MP-08 |
| Bloque «Antes de finalizar tu compra» | Quitarlo, porque repite lo que dice cada método | MP-07 |

## Lo que es propuesta (no está en el PDF)

- **Tarjetas:** «Quién puede usarlo», «Cómo pagar» (3 pasos) y «Si algo sale mal».
- **Préstamo Totalplay:** «Cómo pagar» (5 pasos) y «Si algo sale mal».
- **Préstamo BAZ:** «Si algo sale mal».
- **«Por ahora no aceptamos».**
- **Las 6 preguntas frecuentes.**
- **El bloque de contacto.**

El índice, la jerarquía y los estados de foco son forma, no contenido, y siguen la auditoría.

**Lo que se mantiene de la v2:** los avisos por confirmar. Son el nombre del crédito, el CAT y el
total a pagar, si BAZ está activo, bancos y MSI, dónde se consulta la oferta, cómo se autoriza BAZ,
las medidas de seguridad, el horario, el WhatsApp, el correo y el domicilio.

## Qué cambia frente a la v2

- Los títulos y las frases vuelven al PDF: «Tarjetas de crédito y débito», las descripciones de las
  tarjetas y el encabezado.
- Préstamo Totalplay vuelve a sus «Modalidades» del PDF. Ya no hay un bloque «Plazos» con texto de la
  auditoría.
- En BAZ, «Cómo pagar» es la frase del PDF en lugar de los pasos.
- Vuelve «Antes de finalizar tu compra», y el índice suma un enlace a ese bloque (8 enlaces).
- «Pago seguro» lleva la frase del PDF en lugar de un aviso vacío.
- No hay alternativa sin BAZ: la de la v2 sigue sirviendo para la estructura.

## Cómo se comprobó

- **Capturas** de todas las secciones en escritorio, y de tarjetas, Préstamo Totalplay, encabezado y
  contacto en tablet y móvil.
- **Un script** confirmó que ningún contenedor tiene alto fijo y que la sección no se encima con
  otras.
- **En escritorio, las tres tarjetas** miden 324 px, con «Ver detalle» a la misma altura.
- **No se hizo comprobación a 360 px en la v3.** En la v2 el contenido aguantó y solo falló el
  footer.

## Lo que hay que saber del archivo (18 nov)

- **Lo que ya no está:** la v1 y su sección de piezas. También las notas y el texto de estado de la
  v2.
- **Qué falló con eso:** varias instancias de la v2 y de la v3 dependen de componentes que vivían en
  esa sección: `mp/section-heading`, `mp/notice`, `mp/logo-placeholder`. Figma los conserva, pero
  como componentes borrados.
  - Funcionan.
  - Para editarlos hay que restaurarlos desde una instancia («Restore component»).
- **Lo que no hice:** restaurar nada.
- **Por eso la v3 va sin columna de notas ni texto de estado**, igual que quedó la v2.

## Pendiente

- Llevar a negocio los cuatro choques y la lista de lo que está por confirmar.
- Revisar con Beto las piezas y la tipografía de los títulos.
- Decidir si se restauran los componentes borrados o se suben al kit.
- Hacer el prototipo y la ficha para TI.
