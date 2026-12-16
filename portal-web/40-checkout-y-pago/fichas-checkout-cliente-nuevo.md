# Fichas · Checkout · Cliente nuevo

Tramo de pago de la prueba de compra como cliente nuevo no Telco: escritorio, tienda de prueba TPGO
San Jerónimo, ruta «Comprar ahora» desde la ficha de producto. Las capturas están en el tablero
FigJam "Scratchpad del sprint", sección «prueba de compra TPGO. nuevo cliente».

Las fichas 1 a 3 del tablero (volver al producto, dirección repetida, campos faltantes) cubren el
tramo de registro y direcciones, y la ficha 3 ya reserva la 4 para el aviso «Parece que estás lejos».
Para no chocar, estas van como Checkout 1 a 5 y cubren desde «Comprar ahora» hasta guardar la tarjeta.

Antes de pegarlas en Notion, quita los bloques «Notas»: son para nosotros, no para sistemas.

---

## Checkout 1 · Comprar sin dirección guardada: el error culpa a la disponibilidad

**Tipo:** Problema del flujo · **Flujo:** Compra directa · **Módulo:** Ficha de producto › Confirma tu compra
**Impacto:** Alto, porque lo ve todo cliente nuevo que compra antes de tener dirección
**Criticidad sugerida:** Alta · impide comprar
**Evidencia:** «Confirma tu compra» con «No se pudo crear la canasta temporal»

**1. ¿Qué pasa y dónde?**
Escritorio, cliente nuevo con sesión iniciada y sin dirección de entrega guardada (el header dice
«Actualizar ubicación»). En la ficha de producto, «Comprar ahora» abre «Confirma tu compra» con el
texto rojo «No se pudo crear la canasta temporal. Revisa la disponibilidad del producto.» y el enlace
«Revisar mis direcciones». El producto sí estaba disponible: con la dirección ya guardada, el mismo
producto abrió el resumen sin error. Lo que faltaba era la dirección. El enlace lleva a Mi cuenta y
saca a la persona de la compra.

**2. ¿Qué debe pasar?**
1. Al tocar «Comprar ahora», comprobar si la cuenta tiene una dirección de entrega predeterminada.
2. Si no tiene, abrir dentro del mismo modal el paso «¿A dónde lo enviamos?», con el formulario de
   Mi cuenta › Direcciones.
3. Al guardar la dirección, crear la compra y mostrar el resumen sin cerrar el modal ni salir del producto.
4. Usar un mensaje por causa, cada uno con la acción que la resuelve: sin dirección → capturarla;
   sin existencias → «Este producto se agotó» y «Volver a la búsqueda»; falla del servicio → «No
   pudimos preparar tu compra. Intenta de nuevo» y «Reintentar».
5. No mostrar a la persona el texto «canasta temporal».

**3. ¿Qué no debe cambiar?**
El resumen de «Confirma tu compra» cuando ya hay dirección. La dirección capturada queda como
predeterminada y actualiza «Enviar a» en el header.

**4. ¿Cómo sabemos que quedó bien?**
- Cliente sin dirección toca «Comprar ahora» → ve el paso de dirección en el modal, no un error.
- Guarda la dirección → ve el resumen con esa dirección sin haber salido de la ficha.
- Producto agotado → el mensaje habla de existencias y no ofrece «Revisar mis direcciones».
- Funciona igual en móvil.

**Notas:** supongo que el error salió después de crear la cuenta y antes de guardar la dirección
(sesión iniciada y header sin dirección en la captura). Confírmalo.

---

## Checkout 2 · La compra se vence mientras se agrega la tarjeta

**Tipo:** Problema del flujo · **Flujo:** Compra directa · **Módulo:** Confirma tu compra › Agregar método de pago
**Impacto:** Alto, porque lo vive todo el que paga con una tarjeta que todavía no tiene guardada
**Criticidad sugerida:** Alta · impide comprar
**Evidencia:** «Confirma tu compra» con «La compra directa expiró»

**1. ¿Qué pasa y dónde?**
Escritorio, cliente nuevo con sesión. En «Confirma tu compra», sin métodos de pago, toca «Agregar
método de pago» y llena tarjeta, titular y dirección de facturación. Al volver al resumen aparece
«La compra directa expiró. Vuelve a abrirla desde el producto.» y el enlace «Actualizar resumen».
Nada le avisó antes que tenía un tiempo límite. La pierde en el último paso.

**2. ¿Qué debe pasar?**
1. Que el tiempo de la compra directa no corra mientras el formulario de pago está abierto, o que
   se renueve al guardar la tarjeta. Sistemas define el mecanismo.
2. Si vence de todos modos, renovarla sola al volver al resumen, con el mismo producto, cantidad,
   dirección y la tarjeta recién guardada ya seleccionada.
3. Avisar en el resumen solo si al renovarla cambió el precio o las existencias, antes de pagar.
4. Quitar «Vuelve a abrirla desde el producto». La persona no tiene que salir del modal.

**3. ¿Qué no debe cambiar?**
Que el resumen muestre el precio y las existencias vigentes al momento de pagar.

**4. ¿Cómo sabemos que quedó bien?**
- Cliente que tarda más que el tiempo de expiración en llenar la tarjeta → al guardarla vuelve al
  resumen con la tarjeta seleccionada y puede pagar.
- Si cambió el precio → ve el nuevo precio y un aviso antes de pagar.
- En ningún caso pierde la dirección ni la tarjeta capturadas.

**Notas:** falta el tiempo real de expiración (pregúntalo a sistemas) y saber si esto pasó antes o
después del error al guardar la tarjeta.

---

## Checkout 3 · Agregar tarjeta: no volver a pedir lo que la cuenta ya tiene

**Tipo:** Fricción · **Flujo:** Pago · **Módulo:** Agregar método de pago
**Impacto:** Alto, porque es el formulario más largo de la compra y lo llena todo el que paga con tarjeta nueva
**Criticidad sugerida:** Media · genera fricción y errores de captura
**Evidencia:** «Agregar método de pago» con datos del titular y dirección de facturación

**1. ¿Qué pasa y dónde?**
Escritorio, cliente nuevo con sesión y dirección guardada. «Agregar método de pago» pide nombre,
apellidos, correo, teléfono y la dirección de facturación completa, y nada viene precargado, aunque
la cuenta ya tiene nombre, correo, celular verificado y dirección de entrega. Al escribirla a mano,
la dirección de facturación quedó con otro código postal y otra colonia que la de entrega (04510
contra 04519). El formulario muestra «Código de estado» y «Código de país», que son campos técnicos.
El teléfono acepta «10 a 15 dígitos» y el prefijo +52, mientras que Direcciones pide 10 dígitos sin +52.

**2. ¿Qué debe pasar?**
1. Precargar nombre, apellidos y correo con los datos de la cuenta, editables, con el texto «Tomamos
   estos datos de tu cuenta. Puedes editarlos.»
2. Mostrar la casilla «Usar mi dirección de entrega», marcada por defecto, con esa dirección en una
   línea. El formulario de facturación solo se abre si la desmarcan.
3. Teléfono: precargar el celular verificado y validar igual que en Direcciones (10 dígitos, sin
   espacios ni +52). Si el procesador de pagos lo necesita con prefijo, que lo agregue el sistema.
4. Calcular «Código de estado» y «Código de país» con el código postal y no mostrarlos.
5. Si escriben la dirección a mano, usar el formulario de Direcciones: código postal primero, que
   completa alcaldía, ciudad y estado y deja solo las colonias de ese código.

**3. ¿Qué no debe cambiar?**
Los campos de la tarjeta (número, vencimiento y CVV), el aviso «Tus datos se envían cifrados» y que
todo siga siendo editable.

**4. ¿Cómo sabemos que quedó bien?**
- Cliente con dirección guardada abre el formulario → ve nombre, correo y teléfono llenos y la
  casilla marcada. Solo captura número, vencimiento y CVV.
- Desmarca la casilla → aparece el formulario con el código postal primero.
- No se ven «Código de estado» ni «Código de país».
- Un teléfono con +52 o con 11 dígitos muestra error junto al campo.

**Notas:** complementa la recomendación visual «Precargar datos y métodos de pago del cliente Telco»;
esta cubre al cliente nuevo y la dirección de facturación.

---

## Checkout 4 · Fechas de entrega distintas entre la ficha y el resumen

**Tipo:** Inconsistencia · **Flujo:** Compra directa · **Módulo:** Ficha de producto · Confirma tu compra
**Impacto:** Medio, porque lo ve todo el que compra, aunque no le impide terminar
**Criticidad sugerida:** Media · resta confianza justo antes de pagar
**Evidencia:** ficha de producto y «Confirma tu compra» con la misma dirección

**1. ¿Qué pasa y dónde?**
Escritorio, con sesión y la dirección «Oficina · C.P. 04519» en el header. Para el mismo producto,
la ficha dice «Llega entre el 22 y el 26 de Octubre (Excepto preventa)» y «Confirma tu compra» dice
«Llega entre el 23 y el 28 de Octubre». Las dos fechas se ven a la vez, porque el modal se abre
encima de la ficha.

**2. ¿Qué debe pasar?**
1. Calcular la fecha estimada en un solo lugar y mostrar la misma en ficha, carrito y resumen.
2. Si cambia (por ejemplo, por la hora de corte), el resumen lo explica: «La fecha cambió porque
   [motivo]».
3. Mostrar «(Excepto preventa)» solo en productos de preventa.

**3. ¿Qué no debe cambiar?**
El formato de rango de fechas y su lugar en la ficha y en el resumen.

**4. ¿Cómo sabemos que quedó bien?**
- Con la misma dirección y el mismo producto, la ficha y el resumen muestran el mismo rango.
- Si la fecha cambia entre la ficha y el resumen, el resumen dice por qué.
- Un producto que no es de preventa no muestra «(Excepto preventa)».

---

## Checkout 5 · Pago: mostrar con qué se puede pagar y por qué es seguro

**Tipo:** Fricción · **Flujo:** Pago · **Módulo:** Confirma tu compra › Agregar método de pago
**Impacto:** Alto, porque lo ve todo el que llega a pagar
**Criticidad sugerida:** Media · la desconfianza en el pago es una causa principal de abandono
**Evidencia:** «Confirma tu compra» con «No tienes un método de pago disponible» y «Agregar método de pago»

**1. ¿Qué pasa y dónde?**
Escritorio, cliente nuevo. El resumen dice «No tienes un método de pago disponible» sin decir qué
métodos acepta la tienda. El formulario de tarjeta no muestra qué marcas se aceptan ni quién procesa
el pago. La única señal de seguridad es una franja chica al final: «Tus datos se envían cifrados».

**2. ¿Qué debe pasar?**
1. En el resumen, cambiar «No tienes un método de pago disponible» por la opción «Tarjeta de crédito
   o débito», con los logos de las marcas aceptadas y el botón «Agregar tarjeta».
2. En el formulario, agrupar número, vencimiento y CVV en un bloque con borde propio. Arriba del
   número, dentro del bloque, poner los logos de [marcas aceptadas] y el aviso «Pago seguro · Tus
   datos se envían cifrados» (se sube el aviso de abajo).
3. Si negocio lo autoriza, añadir «Procesado por [procesador de pagos]».
4. No mostrar Préstamo Totalplay a quien no es cliente Totalplay elegible.

**3. ¿Qué no debe cambiar?**
Los campos de la tarjeta y su orden. El texto del aviso de cifrado: solo cambia de lugar.

**4. ¿Cómo sabemos que quedó bien?**
- Cliente nuevo sin tarjeta → el resumen muestra «Tarjeta de crédito o débito» con logos, no un
  estado vacío.
- Al abrir el formulario, los logos y el aviso de seguridad se ven antes de escribir el número.
- Un cliente nuevo no ve Préstamo Totalplay en ningún paso.

**Notas:** faltan las marcas aceptadas y el nombre del procesador (sistemas o negocio). Tu sticky
naranja de «mecanismos de confianza» queda cubierto aquí.

---

## Para el incidente que ya existe (no es ficha nueva)

**Tarjeta que no se guarda.** «No pudimos confirmar el registro con el servicio. Revisa tus tarjetas
antes de reintentar.» Se vio el 21 oct con un cliente Telco y se pidió reportarlo como hipercrítico
(Notion con prioridad máxima y correo a Cristian). Súmale esta evidencia: **también pasa con un cliente nuevo no Telco**, en escritorio, en la misma tienda de prueba.
Mientras se arregla, propone este cambio de texto: el mensaje pide «revisa tus tarjetas», pero en ese
modal no hay ninguna tarjeta que revisar. Mejor: «No pudimos guardar tu tarjeta. Intenta de nuevo en
unos minutos o usa otra tarjeta.», conservando todo lo capturado salvo el CVV.

## Fuera de estas fichas

- **Producto perdido después de guardar la dirección.** Es la segunda pérdida del carrito y una falla
  funcional ya conocida. Va como evidencia en la ficha 1 (volver al producto), no como ficha nueva.
- **«Parece que estás lejos. ¿Deseas cambiar la dirección?»** Es del tramo de direcciones (la ficha 3
  la propone como siguiente), no del pago.
- **«Dirección de instalación: Totalplay · No disponible · No. de cuenta …6013» a un cliente nuevo.**
  Está en Mi cuenta, que dirección dejó para el final. Solo hay que reportar que alguien sin contrato
  no debe verla.
