# 05 · ¿Alcanza el UI kit para Métodos de pago?

**Fecha de revisión:** 2026-11-17, leyendo los archivos de Figma por la API.
- **Shop — Components** (`wFC5MLvBg4E7fEZx0wdhkr`): versión del 17 nov, 18:47 UTC.
- **Shop — Foundations** (`WWrCHQEc8ZNNPRIebm8gl0`).
- **Shop — Icons** (`5KTobJQaHK2WVhH8vPJcOG`).

**Límites de la revisión:**
- No se pueden listar las variables de color: la API las pide con plan Enterprise. Los componentes sí
  las usan.
- Esto describe lo que el kit tiene, no cómo debe quedar la página.

## Respuesta corta

**No está completo.** Alcanza para empezar el wireframe, pero no para cerrar la página en alta
fidelidad:
- **Faltan piezas.** Las que necesita cualquier página de contenido no existen: header y footer del
  Shop, migas de pan, tarjeta de contenido, tabla, acordeón, bloque de contacto y estilo de enlace.
- **Casi nada está publicado.** La última publicación de la librería es del 9 nov y solo incluye 8
  componentes.

## Lo que ya existe

| Necesidad | En el kit | ¿Publicado? |
|---|---|---|
| Títulos y textos | H1, H2, H3, Body Large, Body, Caption y Label (Foundations) | Sí |
| Retícula | grid/desktop, tablet, mobile y drawer-desktop | Sí |
| Botones | `button`, 54 variantes, incluido el estado de carga | Sí |
| Iconos de pago y ayuda | credit-card, payments, account-balance-wallet, security, lock, receipt-long, info, help, call, support-agent, chat, mail, expand-more/less, open-in-new, home (101 iconos) | Sí |
| Aviso de condiciones | `alert-notice`, en info, success y error, con cierre opcional | **No** |
| Icono en baldosa | `icon-tile`, en neutral, success y error | **No** |
| Etiqueta | `chip`, con estado de solo lectura | **No** |
| Pestañas | `tab`, con 6 estados, en la sección de trabajo en curso | **No** |

## Lo que no existe

| Pieza | Situación en el kit |
|---|---|
| Header del Shop | La página `header-publico` está vacía. `navbar-primary` es el header del portal de sellers |
| Footer del Shop | No hay componente |
| Migas de pan | No hay componente |
| Tarjeta de contenido (por ejemplo, una por método de pago) | No hay. `option-card` es un control para elegir, no sirve para mostrar información |
| Tabla o comparador | No hay |
| Acordeón | No hay; solo los iconos expand-more y expand-less |
| Bloque de contacto | No hay |
| Estilo de enlace | No hay estilo de texto para enlaces |
| Logos de Visa, Mastercard, Amex y BAZ | No hay en el kit. Desde el 19 nov hay una pieza local `mp/logo-marca`, solo para mostrar (ver README, «Logos de los medios de pago»). Los oficiales se piden a marca o marketing |
| Icono de WhatsApp | No hay |

Además, hay páginas creadas pero vacías: `product-card`, `branch-address`, `landing-patterns` y
`candidates`.

## Qué tendría que pasar antes de la alta fidelidad

1. **Beto publica** lo que ya existe y la página necesita: `alert-notice`, `icon-tile`, `chip` y
   `tab`.
2. **Beto crea las piezas que faltan** de las que dependa el wireframe de Métodos de pago. Todas
   las páginas de ayuda van a necesitar header, footer, migas de pan, tarjeta de contenido, bloque
   de contacto y estilo de enlace.
3. **Header y footer:** Jessica diseñó la versión nueva del header y del footer del Shop. Hay que
   ver si se suben al kit o si se usan desde su archivo.
4. **Los logos de los medios de pago** se piden a marca o marketing.
