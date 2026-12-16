# 15 · Facturación, propuesta v2 (sin tarjetas)

**Estado (2026-11-19):** en Figma, solo en escritorio, revisada con capturas.
**Por qué existe:** Alan vio la v1 y le parecieron bien las tarjetas, pero pensó que no correspondían a
esta sección. Pidió quitarlas y hacer una propuesta nueva. La v1 se queda como está
([14-facturacion-v1.md](./14-facturacion-v1.md)).
**Dónde está:** archivo marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página
«12-facturacion (propuesta)» (`3818:6116`), sección «Facturación · propuesta v2 · sin tarjetas (19 nov
2026)» (`3825:549`), a la derecha de la v1.

| Pieza | Nodo | Contenido |
|---|---|---|
| Facturación v2 · escritorio 1280 | `3825:550` | La página, con 2,730 px de alto |
| anotaciones (fuera de la página) | `3830:656` | Las mismas 10 de la v1: 8 a la derecha y 2 a la izquierda |

**La v1 ya no está en la página 12.** Su sección desapareció la tarde del 19 nov, después de que se armó
la v2. No la quitó esta sesión y no se repuso; su descripción queda en
[14-facturacion-v1.md](./14-facturacion-v1.md).

## Qué cambió frente a la v1

- **Sin tarjetas:** ya no hay tarjetas con cabecera morada. Cada apartado del PDF lleva un título de
  sección de `mp/section-heading`, el mismo que usan los grupos de Preguntas frecuentes:
  - la etiqueta, «APARTADO N DE 3»;
  - el título del PDF;
  - la frase del PDF que lo introduce, como descripción.
- **Contenido directo en la página:** cada título va seguido de su contenido, con 56 px entre
  apartados, como en Preguntas frecuentes.
- **Apartado 1, «¿Qué necesito para solicitar mi factura?»:**
  - los 6 datos en 2 columnas, ahora a todo el ancho;
  - el aviso «Tip»;
  - las filas de tiempo de emisión y de envío por correo.
- **Apartado 2, «¿Cómo solicito mi factura?»:** los canales de teléfono y WhatsApp, con sus botones.
  - **Margen interno de 32 px** (token `spacing/32`) entre el borde de cada cuadro y su contenido; antes
    era de 16. Lo pidió Alan el 19 nov.
  - Las anotaciones se rehicieron para que sus líneas sigan llegando a su sitio (grupo `3830:656`).
- **Apartado 3, «Información importante»:** pasa de aviso a apartado, con su título y sus dos
  párrafos. Así la navegación y la fila de lectura («3 apartados») apuntan a tres títulos iguales.

Se quedan igual que en la v1:
- el header y el footer de Jessica;
- la franja con migas, etiqueta, título y descripción;
- el desplegable de navegación;
- la fila de lectura;
- «Volver arriba»;
- el texto literal del PDF.

## Anotaciones

Son las mismas de la v1, con las mismas reglas: morada punteada para las recomendaciones y gris
continua para lo que está por confirmar. Dos cambios:
- la del título dice que los títulos de sección son los de Preguntas frecuentes;
- la de «quién emite la factura» apunta al título del apartado 3.

## Abierto

- **Migas de pan:** en la página 12, las de la v1 y la v2 volvieron a perder el nivel «Servicio al
  cliente». Ya se había repuesto en la v1 esa misma tarde.
  - **Lo que sigue bien:** las de Preguntas frecuentes, Métodos de pago v5 y Envíos tienen los tres
    niveles, y el componente también.
  - **Por qué no se repusieron otra vez:** falta saber si alguien las está cambiando a propósito.
- **Pendiente:** el mismo de la v1 (respuestas a lo que está por confirmar, prototipo y ficha para TI).
  Tablet y móvil se hicieron el 24 nov (ver abajo).

## Tablet y móvil en «Marketplace páginas del footer» (24 nov)

Están en el archivo `aXlxq4hu8Uh657I8jMao3l`, página «04-facturacion-(propuesta)», sección `1:7253`,
junto al escritorio (`1:7254`):
- **Tablet 744:** `60:559`.
- **Móvil 440:** `60:1505`.

Siguen los mismos cortes que Métodos de pago v6 y las páginas de Beto (ver
[16-metodos-de-pago-v6.md](./16-metodos-de-pago-v6.md)).

**Lo propio de esta página:**
- **Los 6 datos** pasan a **una columna**, en tablet y en móvil. A 506 px, dos columnas dejarían
  «Correo electrónico (Opcional)» muy apretado.
- **Las tarjetas de teléfono y WhatsApp** van **una debajo de la otra**, cada una con su alto.
- **El bloque de texto de WhatsApp:** en el escritorio del equipo tiene un alto fijo. En tablet y
  móvil se ajusta al contenido, para que el botón quede a la misma distancia que en la tarjeta de
  teléfono.

**Cómo se comprobó:** con capturas completas de los dos frames, y con un script que no encontró
contenido recortado ni textos de alto fijo.

**Tablet y móvil copian los cambios del equipo en el escritorio,** como las etiquetas «Toma en cuenta
esto», «el proceso para solicitarla» (en minúscula) y «Algo extra».
