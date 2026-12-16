# 03 · Hallazgos del footer

**Fecha:** 2026-11-11.
**Todavía no hay prioridades:** el alcance del proyecto está por definir (ver [README](./README.md)).
**IDs fijos:** no se renumeran. Un hallazgo descartado se queda en la lista, marcado «Descartado» y
con el motivo.
**Requisitos legales:** son la lectura de la referencia legal de la skill `experto-marketplace`
(`.claude/skills/experto-marketplace/references/legal-mexico.md`), no una opinión jurídica. Hay que
validarlos con Jurídico.

| ID | Hallazgo | Bloque | Tipo | Estado |
|---|---|---|---|---|
| F-01 | Servicio al cliente vive en PDF | Servicio al cliente | Contenido / UX | Sin ficha |
| F-02 | Cuatro PDF son una imagen plana | Servicio al cliente, Vende con nosotros | Accesibilidad | Sin ficha |
| F-03 | Las políticas se contradicen entre documentos | Servicio al cliente | Contenido | Sin ficha |
| F-04 | Plazo de devolución y cláusula de «fallo inapelable» | Servicio al cliente | Legal | Sin ficha |
| F-05 | La ayuda solo existe dentro de la app | Servicio al cliente, Contacto | UX / Legal | Sin ficha |
| F-06 | Contacto incompleto | Contacto | Legal / UX | Sin ficha |
| F-07 | Contenido que falta, sobra o está roto | Servicio al cliente, Vende con nosotros | Contenido | Sin ficha |
| F-08 | Nombres inconsistentes | Todo el footer | Contenido | Sin ficha |
| F-09 | «Vende en Totalplay Shop» lleva a Totalplay Restaurantes | Vende con nosotros | Navegación | Sin ficha (cambio ya acordado) |
| F-10 | Soluciones para Negocios no coincide con el alta real | Vende con nosotros | Contenido | Sin ficha |
| F-11 | Conoce Totalplay saca al usuario del Shop | Conoce Totalplay | Navegación | Sin ficha |
| F-12 | Descargar la app no funciona en móvil | Descarga la app | UX / Accesibilidad | Sin ficha |
| F-13 | Explora Totalplay Shop no sigue al header | Explora Totalplay Shop | Navegación | Sin ficha |
| F-14 | Lo publicado no es lo acordado en diseño | Todo el footer | Diseño | Sin ficha |
| F-15 | En móvil el footer es muy largo | Todo el footer | UX | Sin ficha |
| F-16 | Los documentos se están editando ahora | Servicio al cliente | Riesgo | Sin cambios del 11 al 17 nov |
| F-17 | Hay páginas de ayuda vacías que nadie enlaza | Fuera del footer: /ayuda, /contacto, /preguntas-frecuentes | Dependencia / Navegación | Sin ficha (nuevo, 17 nov) |
| F-18 | Políticas de compra es una página vacía | Barra legal | Contenido / Legal | Sin ficha (nuevo, 17 nov) |
| F-19 | El Aviso de privacidad no corresponde a la tienda | Barra legal | Legal | Sin ficha (nuevo, 17 nov) |

---

## Verificación del 17 nov

Se volvió a revisar el sitio publicado el 2026-11-17, sin sesión iniciada.

**Qué sigue igual:**
- La estructura del footer, sus 23 enlaces y sus destinos.
- El fondo oscuro, el teléfono con «01» y el icono de WhatsApp sin enlace.
- El modal de la app, que sigue sin `role="dialog"` y con las insignias sin enlace.
- Los seis PDF: misma fecha en el servidor, mismo tamaño y mismas fechas internas (13 oct). Las huellas
  de cada archivo están en [01-inventario.md](./01-inventario.md).
- En los dos PDF con texto se volvieron a comprobar todas las frases citadas en
  [02-contenido-pdf.md](./02-contenido-pdf.md), y siguen ahí.

| Hallazgo | Estado al 17 nov |
|---|---|
| F-01 a F-15 | **Siguen igual.** F-12 y F-15 (móvil) no se pudieron volver a medir porque el navegador estaba oculto; el código del footer es idéntico |
| F-03 | Sigue, y **se suma una cuarta versión** de los métodos de pago: la de los Términos (ver F-03) |
| F-06 | Sigue. **Matiz:** el domicilio y un correo sí existen, pero solo dentro de los Términos (ver F-06) |
| F-16 | **Corregido:** los PDF no han cambiado desde el 11 nov. La fecha del 16 nov que se vio ese día venía de una consulta en caché |
| F-17, F-18 y F-19 | **Nuevos** |

---

## Verificación del 19 nov

Se revisó otra vez el sitio publicado el 2026-11-19 a las 17:00, sin sesión iniciada, para saber si
había más secciones del footer en PDF.

**Siguen siendo seis PDF, los mismos:**
- **El footer:** sus enlaces a PDF son los mismos seis: Preguntas frecuentes, Envíos, Métodos de
  pago, Cambios y Devoluciones, Facturación y Soluciones para Negocios.
- **El código del sitio:** los 98 scripts que carga la página de inicio solo mencionan esas seis
  rutas de `documentos/`.
- **Las páginas legales:** Términos de uso y Aviso de privacidad son páginas con texto; no incrustan
  ni enlazan un PDF.
- **PDF sin enlace:** se probaron 30 nombres posibles en `/documentos/` (términos, aviso, políticas,
  garantías, cancelaciones y otros), y ninguno es un PDF. Para cualquier ruta que no existe, el
  servidor responde 200 con la página del sitio, así que se comprobó el tipo de archivo.
- **Los seis archivos:** pesan lo mismo que el 17 nov. La fecha del servidor cambió al 19 nov,
  05:13 UTC, porque se volvieron a publicar.

**Lo único que cambió:** el icono de WhatsApp del bloque Contacto **ya es un enlace**.
- **A dónde lleva:** `wa.me/5215566110060`, con el mensaje «Hola, Asistente Virtual Totalplay
  Shop», y abre en una pestaña nueva.
- **Lo que no cambió:** el teléfono sigue diciendo «01-800-510-0510».
- **Lo que esto deja desfasado:**
  - F-06;
  - la anotación de WhatsApp de Facturación v2, que dice que no hay número;
  - el «000 567 3456» del footer de diseño de Jessica, que no coincide con este número.

**La sección que falta en el reparto del 19 nov:** el **Aviso de privacidad** de la barra legal.
- **Cómo está:** no es un PDF, sino una página con texto (`/aviso-de-privacidad`), y sigue siendo la
  de TP GO, S.A. de C.V. (ver F-19).
- **Las otras secciones de la barra legal:**
  - Términos de uso ya está hecho (página Legales de Beto).
  - Políticas de compra queda fuera porque no tiene contenido (F-18).

---

## F-01 · Servicio al cliente vive en PDF

- **Qué pasa:**
  - Los cinco enlaces de Servicio al cliente abren un PDF en otra pestaña.
  - En móvil se leen mal, no los indexa el buscador del sitio ni Google y el usuario sale de la tienda.
- **Evidencia:** [01-inventario.md](./01-inventario.md).
- **Por qué importa:** es la información que un comprador consulta justo antes o después de pagar
  (envíos, pagos, devoluciones, factura). Hoy queda fuera del sitio.

## F-02 · Cuatro PDF son una imagen plana

- **Qué pasa:**
  - Envíos, Métodos de pago, Facturación y Soluciones para Negocios son una sola imagen JPG cada uno.
  - No tienen texto, y sus botones están dibujados («Llamar ahora», «Solicitar por WhatsApp»).
  - Llevan una «X» de cerrar dibujada.
- **Evidencia:** [02-contenido-pdf.md](./02-contenido-pdf.md), capturas `pdf-*.png`.
- **Por qué importa:**
  - No lo puede leer un lector de pantalla, ni se puede buscar o copiar, por ejemplo el teléfono.
  - El usuario intenta pulsar botones que no hacen nada.
- **Indicio, no confirmado:** el tamaño y los errores de las imágenes apuntan a que se generaron con
  IA. Hay que preguntarle a TI.

## F-03 · Las políticas se contradicen entre documentos

- **Qué pasa:** cada documento promete plazos distintos:
  - devolución: 2 o 7 días;
  - reembolso: 22 días naturales, o de 7 a 22 días hábiles;
  - entrega exprés: 45 o 90 minutos;
  - entrega estándar: de 2 a 11 días, o de 3 a 5 días hábiles.

  Además, no coinciden en los métodos de pago (con o sin Préstamo BAZ) ni en cómo se pide la factura.
- **Añadido el 17 nov:** los Términos y condiciones son una cuarta versión de los métodos de pago.
  - Hablan de tarjeta y de «**crédito TP GO**» (crédito en cuenta revolvente, cobrado en el estado de
    cuenta Totalplay o TP GO). No dicen «Préstamo Totalplay», ni Préstamo BAZ, ni meses sin intereses.
  - Agregan una regla que no está en ningún otro lado: **las compras a crédito reciben una llamada
    de validación en 24 h (3 de 5 preguntas), y si no se contesta el pedido se cancela**.
  - Dan otro teléfono, el 800 810 40 40.
- **Evidencia:** la tabla de contradicciones de [02-contenido-pdf.md](./02-contenido-pdf.md).
- **Por qué importa:**
  - Lo que se le promete al cliente depende del documento que abra.
  - Con un reclamo, cualquiera de los dos plazos se puede usar en contra de la tienda.
  - Hace falta una fuente única para cada política, y negocio tiene que decidir cuál es el valor
    correcto.

## F-04 · Plazo de devolución y cláusula de «fallo inapelable»

- **Qué pasa:**
  - Las Preguntas frecuentes dan **2 días naturales** para iniciar una devolución.
  - Cambios y Devoluciones dice que el fallo del vendedor sobre la devolución «será **inapelable**».
- **Requisito legal (a validar):**
  - En una venta a distancia, el consumidor puede revocar la compra en **5 días hábiles** desde la
    entrega (LFPC art. 56; NMX 5.2.1.4).
  - La LFPC prohíbe las cláusulas abusivas, y la referencia de la skill liga los T&C con los arts. 85
    y 90.
- **Por qué importa:** es un riesgo ante PROFECO, no solo de experiencia.

## F-05 · La ayuda solo existe dentro de la app

- **Qué pasa:**
  - Las Preguntas frecuentes y Cambios y Devoluciones mandan a la app: «Detalle del pedido» → botón
    de WhatsApp.
  - En el footer, el icono de WhatsApp no es un enlace.
  - Los botones de Facturación están dibujados.
  - Un comprador de la web sin la app no tiene un canal descrito para cancelar, reportar o devolver.
- **Requisito legal (a validar):** en ventas a distancia, las reclamaciones y devoluciones deben poder
  hacerse por medios similares a los de la venta (LFPC art. 53, fr. II).
- **Por qué importa:**
  - Es la diferencia entre resolver un problema y abandonar la tienda.
  - Además, esa app se llama de dos formas, «App Totalplay Tiendas» y «app Totalplay» (ver F-08 y
    F-12).

## F-06 · Contacto incompleto

- **Qué pasa:**
  - Solo hay un teléfono, y escrito con el prefijo «01», que en México dejó de usarse en 2019. En
    Facturación aparece ya sin él.
  - El icono de WhatsApp no tiene enlace.
  - No hay correo, horario, domicilio, razón social ni RFC.
- **Requisito legal (a validar):**
  - Dar antes de la compra un domicilio físico, teléfonos y medios para reclamar (LFPC art. 76 Bis,
    fr. III).
  - La identidad del proveedor: nombre comercial, razón social, domicilio, RFC, teléfono y correo
    (NMX 5.2.1).
- **Por qué importa:** es confianza para quien compra por primera vez y, además, una obligación.
- **Matiz del 17 nov:** algunos de esos datos sí existen, pero escondidos y sin coincidir entre sí.
  - Los Términos fijan el domicilio de TP GO, S.A. de C.V. en Av. San Jerónimo 252 y dan el correo
    `contactotienda@totalplay.com.mx` y el 800 510 0510, opción 5.
  - El Aviso de privacidad da otro domicilio, Insurgentes Sur 3579, solo para temas de datos
    personales.
  - Ninguno de los dos aparece en el footer, y el RFC no aparece en ningún lado.
- **Cambio del 19 nov:** el icono de WhatsApp ya enlaza a `wa.me/5215566110060` («Asistente Virtual
  Totalplay Shop»). Lo demás sigue igual: el teléfono con «01», y sin correo, horario, domicilio,
  razón social ni RFC.

## F-07 · Contenido que falta, sobra o está roto

- **Qué pasa:**
  - Las Preguntas frecuentes dicen dos veces «los tiempos que se indican a continuación:» y los
    tiempos no vienen.
  - Soluciones para Negocios trae pegadas dos líneas de Facturación.
  - Envíos y Métodos de pago tienen huecos en blanco.
  - Hay erratas: «tú pedido», «EL USARIO», «pedido s».
- **Evidencia:** [02-contenido-pdf.md](./02-contenido-pdf.md).

## F-08 · Nombres inconsistentes

- **Qué pasa:**
  - **La tienda** aparece como Totalplay Tiendas, TP GO, Totalplay Shop y, en el título de las
    páginas, Totalplay Marketplace.
  - **La entrega rápida** se llama pedido exprés, entrega flash o envío exprés.
  - **Los términos:** el enlace dice «Términos de uso» y la página «Términos y condiciones».
  - **«On Demand»** es en el footer el servicio de video de Totalplay, y en sellers una modalidad de
    venta («Restaurantes y On Demand»).
- **Antecedente:** el hallazgo de nombres del 14 oct (Alan): el buscador decía «tpmarketplace» y el
  footer «Explora Shop».

## F-09 · «Vende en Totalplay Shop» lleva a Totalplay Restaurantes

- **Qué pasa:** el enlace lleva a `totalplay.com.mx/sociosrestaurantes` («Conoce el nuevo Delivery:
  Totalplay Restaurantes»). Una tienda o un distribuidor aterriza en una página de delivery de comida.
- **Ya acordado:** el 29 oct se decidió que lo sustituya la nueva landing de sellers. Está entregada a
  TI desde el 6 nov, pero no publicada (ver [docs/sellers.md](../../docs/sellers.md)).
- **Qué falta:** confirmar con TI la fecha y la URL final.

## F-10 · Soluciones para Negocios no coincide con el alta real

- **Qué pasa:**
  - Los integradores del PDF no coinciden con el catálogo del portal de afiliación de Dev.
  - No tiene un botón para registrarse, porque es una imagen.
  - Las comisiones (desde el 15 % y desde el 25 %) sí coinciden con lo acordado en sellers.
- **Por qué importa:** un seller elige su integrador aquí y luego no lo encuentra en el registro.

## F-11 · Conoce Totalplay saca al usuario del Shop

- **Qué pasa:** sus seis enlaces llevan a totalplay.com.mx en la misma pestaña, y quien estaba
  comprando sale de la tienda.
- **Por qué importa:** es una salida sin retorno en medio de una sesión de compra.

## F-12 · Descargar la app no funciona en móvil

- **Qué pasa:**
  - En móvil, el footer muestra un QR que no se puede escanear con el mismo teléfono, y el botón abre
    otra vez el QR en lugar de llevar a la tienda de apps.
  - Las insignias de App Store y Google Play no son enlaces.
  - El modal no se declara como diálogo (`role="dialog"`).
  - Promociona la app Totalplay de servicios, mientras las Preguntas frecuentes hablan de la «App
    Totalplay Tiendas».
- **Evidencia:** [capturas/modal-descargar-app.png](./capturas/modal-descargar-app.png) y
  [capturas/footer-movil-2.jpg](./capturas/footer-movil-2.jpg).

## F-13 · Explora Totalplay Shop no sigue al header

- **Qué pasa:**
  - Muestra seis categorías (Tecnología, Hogar, Moda, Deportes, Bebés y Entretenimiento) que no
    coinciden con los accesos del header (Tecnología, Supermercado, Farmacia y Entretenimiento).
  - Las URL son técnicas (`SF_totalplaymall-…`).
  - «Más» no muestra más enlaces: abre el menú lateral.

## F-14 · Lo publicado no es lo acordado en diseño

- **Qué pasa:**
  - El footer publicado es oscuro, y la versión que cerró Jessica el 26 oct era clara.
  - No hay una franja de beneficios (pago seguro, entrega confiable, encuentras todo), como pidió
    Anabel el 22 oct.
- **Qué falta:** comparar con el Figma de Jessica y confirmar con TI si esa versión está en su lista.
  Ver [04-contexto.md](./04-contexto.md).

## F-15 · En móvil el footer es muy largo

- **Qué pasa:** en 375 px los bloques van en dos columnas sin acordeones, y el footer mide unos
  1,100 px.
- **Evidencia:** [capturas/footer-movil-1.jpg](./capturas/footer-movil-1.jpg) y
  [capturas/footer-movil-2.jpg](./capturas/footer-movil-2.jpg).

## F-16 · Los documentos se están editando ahora

- **Qué pasa:** Cambios y Devoluciones y Facturación se modificaron en el servidor el 11 nov.
- **Por qué importa:** lo que dice [02-contenido-pdf.md](./02-contenido-pdf.md) puede cambiar. Hay que
  volver a revisarlos antes de escribir las fichas y preguntar quién los mantiene.
- **17 nov:** no hay cambios desde el 11 nov. Los seis tienen la misma fecha en el servidor y el mismo
  tamaño. Una consulta del 17 nov mostró «16 nov» como fecha de los seis, pero venía de la caché;
  pedidos sin caché, conservan sus fechas originales.

## F-17 · Hay páginas de ayuda vacías que nadie enlaza

- **Qué pasa:** el sitio tiene tres páginas que no están enlazadas desde el footer ni desde la home:
  - `/ayuda` («Centro de ayuda»), que dice que está en construcción y manda a escribir desde
    Contacto;
  - `/contacto`, que dice «Estamos preparando nuestros canales de contacto»;
  - `/preguntas-frecuentes`, que dice «Estamos preparando las preguntas frecuentes».

  La ayuda remite a Contacto, y Contacto también está vacío: es un callejón sin salida. Además, el
  sitemap solo lista la página de inicio.
- **Evidencia:** revisión del 17 nov, rutas abiertas una por una. `/metodos-de-pago`, `/envios`,
  `/facturacion` y `/centro-de-ayuda` dan 404.
- **Por qué importa:**
  - **Es una dependencia directa del proyecto:** TI ya reservó rutas para el centro de ayuda.
  - Antes de diseñar hay que preguntarle a TI qué está construyendo ahí, para no duplicar el trabajo
    ni chocar con su estructura.
  - Si alguien llega a esas páginas (por un buscador o un enlace viejo), no encuentra nada.

## F-18 · Políticas de compra es una página vacía

- **Qué pasa:** el enlace «Políticas de compra» de la barra legal lleva a una página que solo dice que
  las políticas «están en preparación y se publicarán próximamente». Así estaba el 11 nov y así sigue
  el 17 nov.
- **Requisito legal (a validar):** el procedimiento de compra, las devoluciones, los reembolsos y la
  facturación forman parte del contenido mínimo de los T&C (NMX 5.2.1).
- **Por qué importa:**
  - Es la página legal que más se solapa con Cambios y Devoluciones.
  - Está publicada vacía, enlazada desde todas las páginas.

## F-19 · El Aviso de privacidad no corresponde a la tienda

- **Qué pasa** (lectura completa del 17 nov):
  - Es el aviso de privacidad **del crédito de TP GO**: sus finalidades son tramitar la apertura de
    crédito, consultar el buró, hacer visitas de verificación y estudios socioeconómicos.
  - No menciona lo que hace una tienda en línea: datos de entrega, pago con tarjeta, ni compartir
    datos con los vendedores del marketplace.
  - Dice «Última actualización, junio 2022».
  - Cita la ley de datos de 2010 y al INAI.
  - Recomienda Internet Explorer para gestionar las cookies.
- **Requisito legal (a validar):** según la referencia legal de la skill, una nueva LFPDPPP (DOF
  20-03-2025) abrogó la de 2010, y la autoridad ya no es el INAI sino la Secretaría Anticorrupción y
  Buen Gobierno. Un aviso de privacidad tiene que describir las finalidades reales del tratamiento.
- **Por qué importa:** es un riesgo legal que no se arregla con diseño. Va directo a Jurídico. Para
  el proyecto cuenta como contenido que diseño no puede reescribir.
