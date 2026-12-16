# 12 · Preguntas frecuentes, propuesta v1

**Estado (2026-11-19):** primera versión en Figma, solo en escritorio, revisada con capturas.
**Dónde está:** archivo marketplace-UX-UI-refinement (`C3CXTEKITTvZQWXsqnwSg9`), página nueva
«10-preguntas-frecuentes (propuesta)» (`3800:6116`), sección «Preguntas frecuentes · propuesta v1 (19
nov 2026)» (`3800:6117`).

| Frame | Nodo | Contenido |
|---|---|---|
| Preguntas frecuentes · escritorio 1280 | `3800:6120` | Una sola página con los 3 grupos seguidos: grupo 1 `3803:1325` (3 preguntas), grupo 2 `3803:1326` (5) y grupo 3 `3803:1327` (9) |

**Cambio del 19 nov (Alan):** al principio eran 3 frames, uno por pestaña. Ahora es **una sola página
con todo el contenido**, y las píldoras de arriba son **atajos**: cada una lleva a su grupo con un
«Scroll to» en el prototipo. La píldora negra marca el grupo que está en pantalla. Se borraron los
frames 2 y 3.

**Contenido:** el del PDF, literal ([11-preguntas-frecuentes-texto-pdf.md](./11-preguntas-frecuentes-texto-pdf.md)).

**Migas de pan (19 nov, tarde):** perdieron el nivel «Servicio al cliente», aunque el componente estaba
bien. Se cambiaron por una instancia nueva de `mp/breadcrumb-v2` (`3823:7457`). El detalle está en
[14-facturacion-v1.md](./14-facturacion-v1.md).

## Lo que decidió Alan (19 nov)

- **Atajos con los 3 grupos del PDF,** con el mismo estilo de las pestañas de Términos y
  condiciones: píldora negra con flecha hacia arriba en el grupo que está en pantalla y flecha hacia
  abajo en los demás. Llevan a cada grupo en la misma página.
- **Texto del PDF literal.** Al lado van las recomendaciones (recuadro punteado) y lo que está por
  confirmar (amarillo), con el mismo criterio que Métodos de pago.
- **Solo escritorio**, en una página nueva.

## Cómo está armada (consistente con Términos y Métodos de pago v5)

Cada frame parte de una copia de la v5 de Métodos de pago, así que comparte el header y el footer de
Jessica, la franja, la navegación y «Volver arriba».

- **Franja:** gris #F5F5F5 con el brillo de Legales.
  - Migas «Inicio › Servicio al cliente › Preguntas frecuentes».
  - Etiqueta «SERVICIO AL CLIENTE» y título «Preguntas frecuentes» en Sofia Sans ExtraBold 40.
  - Sin descripción, porque el PDF no la trae.
  - Las 3 pestañas.
- **Navegación del documento:** el desplegable del kit, con la primera pregunta del grupo.
- **Fila de lectura:** «SERVICIO AL CLIENTE · PREGUNTAS FRECUENTES / LECTURA CONTINUA · 17 PREGUNTAS»,
  con su línea inferior.
- **Contenido de cada pestaña:**
  - un aviso general: el PDF está escrito para la app y usa el nombre «Totalplay Tiendas»;
  - el encabezado del grupo («GRUPO N DE 3 · X PREGUNTAS»);
  - las preguntas en acordeón (`mp/faq-item-v2`). Desde el 19 nov están **todas abiertas**, a pedido de Alan, para que se lea cada respuesta; en el sitio funcionarían como acordeón.
- **Abajo:** «Volver arriba» y el footer de Jessica.

## Marcas por pregunta

| Pregunta | Marca |
|---|---|
| ¿Qué es un pedido expres? | Por confirmar: «90 aproximadamente» no dice la unidad y Envíos dice 45 min. Recomendación: «90 minutos» y «exprés» con tilde |
| ¿Cómo funciona una entrega estándar? | Por confirmar: de 2 a 11 días frente a los 3 a 5 días hábiles de Envíos |
| ¿Qué formas de pago aceptan? | Por confirmar: no menciona el Préstamo BAZ. Recomendación: «American Express» y un enlace a Métodos de pago |
| ¿Cómo puedo rastrear mi pedido? | Por confirmar: dónde se ve el seguimiento en la web. Recomendación: «tu pedido», sin tilde |
| ¿Cómo puedo cancelar mi pedido? | Por confirmar: si existe en la web el botón «Cancelar pedido» y en qué sección |
| ¿Con quién puedo revisar dudas…? | Por confirmar: el canal en la web, el número y el horario |
| Mi pedido parece entregado, pero no lo recibí | Recomendación: redactarla como pregunta |
| ¿Cómo reporto si mi pedido no llegó…? y ¿…llegó incompleto? | Por confirmar: faltan «los tiempos que se indican a continuación» |
| ¿Cuál es el proceso para devolver un producto? | Por confirmar: 2 días y 22 días naturales frente a los 7 días y de 7 a 22 días hábiles de Cambios y Devoluciones |
| ¿Puedo devolver un producto si no estoy satisfecho…? | Por confirmar: los 2 días frente a 7 |
| ¿Cómo obtengo la factura de mi pedido? | Por confirmar: aquí se pide al vendedor; en Facturación, por teléfono o WhatsApp |

## Pendiente

- **Las respuestas de negocio, Jurídico y TI** a lo que está por confirmar: plazos, canal en la web,
  factura, Préstamo BAZ y nombre de la tienda.
- **Preguntar a TI qué prepara en `/preguntas-frecuentes`** (F-17), que hoy está vacía.
- **Tablet y móvil.**
- **El prototipo:** los atajos ya hacen scroll; faltan el acordeón y la navegación del documento.
- **El acordeón en el kit:** sigue siendo una réplica local; Beto tendría que subirlo.

## Anotaciones fuera de la página (19 nov, pedido de Alan)

La página solo lleva su contenido. Las 16 anotaciones (el aviso general, las recomendaciones y los «por
confirmar») están **fuera del frame**, en una columna a la derecha, dentro del grupo «anotaciones (fuera
de la página)» (`3807:665`).
- **Cómo apunta cada una:** con una línea con un punto que llega a su pregunta; el aviso general llega
  al título.
- **Línea morada punteada:** recomendación.
- **Línea gris continua:** por confirmar.

Para sacar la versión para TI basta con quitar ese grupo: el frame ya no tiene marcas dentro.

## Tablet y móvil en «Marketplace páginas del footer» (24 nov)

Están en el archivo `aXlxq4hu8Uh657I8jMao3l`, página «02-preguntas-frecuentes-(propuesta)», sección
`1:5241`, junto al escritorio (`1:5244`):
- **Tablet 744:** `59:632`.
- **Móvil 440:** `59:1626`.

Siguen los mismos cortes que Métodos de pago v6 y las páginas de Beto (ver
[16-metodos-de-pago-v6.md](./16-metodos-de-pago-v6.md)):
- navbar y footer en su variante de dispositivo;
- márgenes de 119 y 24 px;
- fila de lectura en dos renglones;
- el título de la franja con `mp/section-heading`, lg en tablet y sm en móvil;
- los títulos de grupo, lg en tablet y sm en móvil.

**Lo propio de esta página:**
- **Los atajos** bajan a varios renglones cuando no caben.
- **Sus «Scroll to»** se reasignaron para que cada atajo lleve al grupo de su propia versión, no al del
  escritorio.

**Cómo se comprobó:** con capturas de la franja y del primer grupo, y con un script que no encontró
contenido recortado ni textos de alto fijo.

**Tablet y móvil copian los cambios del equipo en el escritorio,** por ejemplo la etiqueta «El proceso
de tu pedido» del grupo 1 y «60 aproximadamente» en el pedido exprés.
