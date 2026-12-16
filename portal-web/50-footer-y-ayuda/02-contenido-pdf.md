# 02 · Contenido de los PDF del footer

**Fecha de revisión:** 2026-11-11. **Verificado de nuevo el 2026-11-17:** sin cambios. Los PDF
tienen el mismo tamaño y la misma fecha, y las frases citadas de los dos PDF con texto siguen ahí.
**Qué cubre:** los seis enlaces del footer que llevan a un PDF. Son los cinco de **Servicio al
cliente** (Preguntas frecuentes, Envíos, Métodos de pago, Cambios y Devoluciones, Facturación) y
**Soluciones para Negocios**, en «Vende con nosotros».
**Capturas:** [capturas/](./capturas/), los archivos `pdf-*.png`.

---

## Qué tipo de archivo es cada uno

| PDF | Tipo | Tamaño |
|---|---|---|
| Preguntas frecuentes | Texto real, 3 páginas | 59 KB |
| Cambios y Devoluciones | Texto real, 1 página | 37 KB |
| Envíos | **Una sola imagen JPG**, 1224×1046 px | 163 KB |
| Métodos de pago | **Una sola imagen JPG**, 1041×1600 px | 240 KB |
| Facturación | **Una sola imagen JPG**, 1024×1536 px | 291 KB |
| Soluciones para Negocios | **Una sola imagen JPG**, 1024×1536 px | 376 KB |

**Lo que comparten los cuatro PDF de imagen:**
- No tienen texto, así que no los lee un lector de pantalla, no se pueden buscar y no se puede copiar
  nada.
- Sus botones están dibujados en la imagen: no se pueden pulsar.
- Llevan dibujada una «X» de cerrar: son capturas de un modal, no documentos.

**Indicio, no confirmado:** dos miden 1024×1536 px, el tamaño habitual de algunos generadores de
imagen con IA, y tienen texto pegado donde no corresponde. Hay que preguntarle a TI cómo se hicieron.

---

## Qué dice cada uno

### Preguntas frecuentes · texto, 3 páginas

- **Qué dice:**
  - Pedido exprés en unos 90 min y entrega estándar de 2 a 11 días.
  - Se paga con Préstamo Totalplay o con tarjeta Visa, Mastercard o Amex.
  - Para cancelar o reportar se entra en la app: «Detalle del pedido» → botón de WhatsApp. El horario
    es de lunes a domingo, de 9 a 22 h.
  - Las devoluciones se reportan en un **máximo de 2 días naturales** desde la entrega.
  - Las evidencias se mandan en 5 días naturales y el reembolso tarda **hasta 22 días naturales**.
  - El pedido exprés no tiene garantía de satisfacción.
  - La factura **la pide el cliente directamente al vendedor**, o en la web del vendedor.
- **Problemas:**
  - Habla de la «**App Totalplay Tiendas**» y de «Totalplay Tiendas»: todo está escrito para la app y
    nada para la web.
  - Dos veces dice «dentro de los tiempos que se indican a continuación:» y **no vienen los tiempos**.
  - No menciona el Préstamo BAZ.
  - Errata: «tú pedido».

### Cambios y Devoluciones · texto, 1 página · modificado el 11 nov

- **Qué dice:**
  - En «**Entregas flash**» no hay cambios ni devoluciones si el pedido llegó completo y correcto.
  - En entrega estándar no hay cambios, y la devolución se pide en **7 días naturales**.
  - Las evidencias se mandan en 5 días y el paquete se entrega a la mensajería en 5 días hábiles.
  - El reembolso tarda de **7 a 22 días hábiles**.
- **Problemas:**
  - Es un fragmento de los términos y condiciones («los presentes TÉRMINOS Y CONDICIONES»), en
    mayúsculas legales.
  - Llama a la empresa «**TP GO**» y manda a la aplicación.
  - Dice que el vendedor decide si procede la devolución y que su fallo «será **inapelable**».
  - Errata: «EL USARIO».

### Envíos · imagen

- **Qué dice:**
  - Envío estándar de **3 a 5 días hábiles**, con cobertura nacional.
  - Envío exprés en **unos 45 minutos**, solo en zonas con cobertura.
  - Los tiempos son estimados.
- **Problemas:** la tarjeta de envío estándar tiene un hueco en blanco, como si se hubiera borrado
  contenido.

### Métodos de pago · imagen

- **Qué dice:**
  - Tarjetas Visa, Mastercard y Amex, con plazos fijos.
  - **Préstamo Totalplay**, solo para clientes con una oferta activa, en un plazo o en 3, 5 o 7 pagos.
  - **Préstamo BAZ**, con pagos semanales.
  - Las opciones se confirman al pagar.
- **Problemas:** tiene huecos en blanco en el diseño.

### Facturación · imagen · modificado el 11 nov

- **Qué dice:**
  - Hay que tener a mano número de pedido, RFC, código postal, régimen fiscal y uso de CFDI; el
    correo es opcional.
  - La factura **se pide por teléfono (800 510 0510) o por WhatsApp**.
  - El seller la emite en unas 48 h hábiles y la manda por correo.
- **Problemas:**
  - Los botones «Llamar ahora» y «Solicitar por WhatsApp» son parte de la imagen: **no funcionan**.
  - No da el número de WhatsApp. Solo dice «utiliza el flujo actual de atención de Totalplay Shop».

### Soluciones para Negocios · imagen

- **Qué dice:**
  - Shop: comisión desde el 15 %, con los integradores YUJU, VentiApp, Producteca, Autoazur y
    Multivende.
  - Restaurantes: comisión desde el 25 %, con los integradores Otter, Deliverect, Fudo, SMK, Last App
    y Ambit.
  - Las condiciones se confirman durante la incorporación.
- **Problemas:**
  - **Los integradores no coinciden** con el catálogo del portal de afiliación de Dev (lectura del
    4 nov, ver [docs/sellers.md](../../docs/sellers.md)):
    - Shop: en Dev están T1Comercios, YUJU y VentiApp.
    - Restaurantes: en Dev están Hubster, Deliverect, SMK, Alsea, LastApp y Fudo.
  - Al final trae **dos líneas de Facturación pegadas**: los 48 h de la factura y el envío por correo.
  - No hay un botón para registrarse.
  - Errata: «pedido s».

---

## Contradicciones entre documentos

| Tema | Lo que dice uno | Lo que dice otro |
|---|---|---|
| Plazo para pedir una devolución | 2 días naturales (Preguntas frecuentes) | 7 días naturales (Cambios y Devoluciones) |
| Plazo del reembolso | Hasta 22 días naturales (Preguntas frecuentes) | De 7 a 22 días hábiles (Cambios y Devoluciones) |
| Entrega exprés | 90 minutos (Preguntas frecuentes) | 45 minutos (Envíos) |
| Entrega estándar | De 2 a 11 días (Preguntas frecuentes) | De 3 a 5 días hábiles (Envíos) |
| Nombre de la entrega rápida | Pedido exprés (Preguntas frecuentes) | Entrega flash (Cambios y Devoluciones); Envío exprés (Envíos) |
| Métodos de pago | Préstamo Totalplay y tarjetas (Preguntas frecuentes) | Además, Préstamo BAZ (Métodos de pago); tarjeta y «crédito TP GO», sin BAZ, con llamada de validación en 24 h (Términos y condiciones, revisados el 17 nov) |
| Cómo se pide la factura | Al vendedor, directamente (Preguntas frecuentes) | Por teléfono o WhatsApp de Totalplay Shop (Facturación) |
| Nombre de la tienda | Totalplay Tiendas (Preguntas frecuentes) | TP GO (Cambios y Devoluciones); Totalplay Shop (imágenes); Totalplay Marketplace (título de las páginas) |
| Teléfono | 01-800-510-0510 (footer) | 800 510 0510 (Facturación) |
