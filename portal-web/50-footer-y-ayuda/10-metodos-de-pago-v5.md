# Métodos de pago · v5 (tarjetas con el kit)

**Fecha:** 2026-11-18.
**Dónde:** Figma «marketplace-UX-UI-refinement» (`C3CXTEKITTvZQWXsqnwSg9`), página
«09-metodos-de-pago (propuesta)» (`3684:2`), sección «Métodos de pago · propuesta v5 · tarjetas con
el kit (18 nov 2026)» (`3752:593`), a la derecha de la v4.
- Frame de escritorio 1280: `3752:594`. Tablet y móvil todavía no existen.
- Copias locales del kit: frame `3752:1046`, dentro de la misma sección.

**Origen:** copia de la v4 cuando ya tenía solo el contenido del PDF. La v4 no se tocó.

## Qué decidió Alan (tarjetas de preguntas, 18 nov)

| Pregunta | Respuesta |
|---|---|
| ¿Qué recomendaciones se aplican? | Las de Beto y Jessica de la daily del 18 nov, y las de la auditoría como cambios en el texto, sin notas al lado |
| alert-notice, icon-tile y option-card no están publicados, ¿cómo se sigue? | Copias fieles marcadas |
| ¿Con qué tipografía van los títulos? | Los estilos del kit, H1–H3 (Manrope) |
| ¿Cómo se presenta cada método? | Una tarjeta por método, como en el PDF |

## Qué tiene

**Estructura:** la misma de la v4, es decir, el patrón de Legales:
- header de Jessica;
- franja gris con migas de pan, H1 y descripción;
- dropdown de navegación;
- fila de lectura;
- contenido;
- «Volver arriba»;
- footer de Jessica.

**Cada método es una tarjeta,** con esta composición:
- **Tarjeta:** `radius/16`, fondo `core/white` y borde `gray/300`.
- **Cabecera:** degradado de 500 a 300 de su color (amarillo, rosa y morado), con el tono oscuro a
  la izquierda. El ángulo de 45° sale del estilo `gradient/alert/info/45` de Foundations, y los dos
  colores están ligados a sus variables. Dentro lleva el ícono y el título en H2.
- **Cuerpo:** subtítulo del PDF, párrafos, filas y avisos.

**Filas** («Plazos fijos», «Pago a un plazo», «Disponible en pagos semanales» y la de pago seguro):
- Llevan una copia de icon-tile y el título en Body/SemiBold.
- La descripción va en Body/Regular.
- El contenedor usa los tokens de option-card: fondo blanco, borde `gray/300` y `radius/8`.
- **No usan option-card** porque ese componente lleva un radio para elegir, y en esta página no se
  elige nada; un radio haría creer que la fila se puede seleccionar.
- No llevan flecha, porque no llevan a ningún lado.

**Avisos:** son instancias de la copia de alert-notice (info), sin título y sin cierre.

**Íconos:** son de Shop — Icons, que sí está publicado:

| Dónde | Ícono |
|---|---|
| Cabecera de Tarjeta | `credit-card` |
| Cabecera de Préstamo Totalplay | `account-balance-wallet` |
| Cabecera de Préstamo BAZ | `payments` |
| Fila «Plazos fijos» | `payments` |
| Fila de pago seguro | `security` |
| Fila «Pago a un plazo» | `calendar-month` |
| Fila «Disponible en pagos semanales» | `schedule` |

**Textos:** todos usan estilos de Foundations. El H1 y los títulos de tarjeta van en H1 y H2
(Manrope), ya no en Sofia Sans. Todos los colores, espacios y radios están ligados a variables.

## Recomendaciones aplicadas

**De Beto y Jessica (daily del 18 nov):**
- Degradado de 500 a 300, con el tono oscuro a la izquierda y a 45°.
- Bordes de 16 en las tarjetas, como en la landing de sellers.
- Nada de componentes inventados: no se creó ninguna pieza nueva. Solo hay copias de piezas que ya
  existen en el kit, y lo demás se arma con tokens.

**De la auditoría, como cambios en el texto:**

| Punto | Antes (PDF) | En la v5 |
|---|---|---|
| MP-08 | «Tarjetas de crédito y débito» | «Tarjeta de crédito o débito», también en el dropdown |
| MP-04 y MP-08 | «Pago a un plazo: Realiza el pago de tu compra conforme al plazo disponible para tu préstamo.» | «Pago a un plazo: Paga tu compra en un solo pago.» |
| MP-08 | «…condiciones aplicables a tu cuenta…» | «…condiciones aplicables a tu oferta de préstamo…» |
| MP-07 | Bloque «Antes de finalizar tu compra» | Se quitó |

**De forma, que ya venían de antes:**
- un solo H1 y títulos de sección en H2;
- navegación del documento (MP-06);
- botón primario Neutro=on (MP-11);
- migas de pan con «Inicio» como enlace (MP-12).

## Contraste de las cabeceras

Se midió el texto `core/black-primary` contra los dos extremos de cada degradado:

| Cabecera | Negro (el peor de los dos extremos) | Blanco |
|---|---|---|
| Amarillo | 15.75:1 | 1.14:1 |
| Rosa | 5.14:1 | 2.65:1 |
| Morado | 3.41:1 | 3.01:1 |

En el morado, ningún color llega a 4.5:1. Por eso la cabecera solo lleva el título en H2 (Manrope
Bold 32), que cuenta como texto grande y necesita 3:1. El subtítulo pasó al cuerpo blanco en las tres
tarjetas, para que se vean iguales.

## Copias locales (frame `3752:1046`)

| Copia | Del kit | Propiedades |
|---|---|---|
| `copia de alert-notice · tipo=info` (`3752:1048`) | alert-notice `155:1888` (Shop — Components, sin publicar) | Título, Mensaje, Mostrar título y Mostrar cierre; mismo padding, radio, estilo de relleno, borde e íconos |
| `copia de icon-tile · tono=neutral` (`3752:1060`) | icon-tile `340:1887` (sin publicar) | 56 × 56, `gray/50`, `radius/full` e ícono intercambiable |

Cuando Beto publique esas piezas, se cambian por las del kit, y la copia se borra.

## Por confirmar o pendiente

- **«Paga tu compra en un solo pago».** Es la lectura de la auditoría de qué significa «pago a un
  plazo». Hay que confirmarla con negocio antes de pasarla a TI.
- **El mensaje de los avisos va en Caption (12 px),** porque así lo trae alert-notice. Para texto que
  hay que leer, conviene preguntarle a Beto si el kit admite Body.
- **Piezas sin equivalente en el kit:**
  - las migas de pan (`mp/breadcrumb-v2`);
  - el eyebrow con punto del encabezado, que viene de `mp/section-heading` desacoplado;
  - los logos, que siguen como marcadores: faltan los de Visa, Mastercard, American Express,
    Préstamo Totalplay y BAZ.
- **Tablet y móvil:** no están armados.
- **Revisión:** falta revisarla con Beto y Jessica.

## Encabezado igual al de Términos y condiciones (19 nov, pedido de Alan)

El encabezado se alineó con el de Términos y condiciones (página «03 - 👨‍⚖️ Legales» del archivo de
la landing, frame `375:2342`):
- **Franja:** gris #F5F5F5, el mismo de Legales y también sin variable, en lugar de `gray/50`.
- **Brillo difuminado:** es la misma imagen de Legales, con el mismo tamaño, giro, posición, recorte y
  opacidad del 50 %. Está en el frame `3793:6123`.
- **Título:** pasó de Manrope Bold 40 (H1 del kit) a **Sofia Sans ExtraBold 40**, como Términos y la
  v4. La decisión de tipografía con Beto sigue abierta. Si se queda Manrope, hay que cambiarlo también
  en Legales.
- **Fila de lectura:** en mayúsculas, con el texto de la derecha en `gray/500` y una línea inferior de
  1 px en `gray/300` de lado a lado.
- **Lo que se mantiene, por decisión de Alan:** las migas de pan y la descripción. No lleva pestañas.

Además, los logos ya no son marcadores: desde el 19 nov son los de `mp/logo-marca`.
