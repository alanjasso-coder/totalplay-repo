# Benchmark: acceso y compra en marketplaces que operan en México

Cómo resuelven el acceso, el registro y la compra Amazon México, Mercado Libre, Liverpool, Walmart
México y Coppel. Sirve de referencia para revisar el portal de Marketplace de Totalplay.

- **Fecha de observación:** 2026-10-14. Las páginas cambian: revalidar antes de presentar.
- **Método:** páginas públicas de ayuda y de producto, la pantalla de inicio de sesión (solo vista, sin escribir nada) y notas de prensa. **No se creó cuenta, no se inició sesión y no se agregó nada al carrito.** Por eso "cuándo pide la cuenta" queda sin verificar en casi todos los sitios.
- **Bloqueos:** Mercado Libre y Walmart mostraron verificación anti-bot a la navegación automatizada. No se evitó; esos datos vienen de extractos de buscador o de prensa.

**Leyenda de evidencia:** **[O]** observado en página oficial o pública del sitio (fecha arriba) · **[O-ext]** página oficial leída solo como extracto de buscador (la página bloqueó el acceso directo) · **[S]** fuente secundaria (prensa, blog), con año · **[I]** inferido, sin fuente directa · **[NV]** no verificado.

## Tabla comparativa

| | Amazon México | Mercado Libre | Liverpool | Walmart México | Coppel |
|---|---|---|---|---|---|
| **Identificador** | Celular **o** correo, en un solo campo: "Inicia sesión o crea tu cuenta" [O] | "E-mail o teléfono", un solo campo [O] | Correo electrónico [O] | NV ("Inicia sesión o crea una cuenta") [O] | "Correo electrónico o celular", un solo campo [O] |
| **Método** | Contraseña **o** código temporal (sin contraseña), passkey, verificación en dos pasos. Código por SMS, correo y **WhatsApp** [O] | Contraseña. Código para recuperar acceso [O-ext]. Passkey: NV | Contraseña con "Mostrar contraseña" [O]. Código/passkey: NV | NV | NV (paso 1 solo pide el identificador) [O] |
| **Social / alternativas** | Amazon Business aparte [O] | Google [O]. reCAPTCHA visible [O] | Apple. Recuperación para quien entraba con Facebook [O] | NV | Google, Microsoft, Apple y "Continuar con acceso personal" (significado NV) [O] |
| **Compra sin cuenta** | No ofrece compra como invitado [I] | Requiere cuenta [I/S] | NV | Requiere cuenta según guía de compra [S 2021] | NV |
| **Cuándo pide la cuenta** | Ficha, precio, fecha de entrega y CP visibles sin sesión [O]. Momento exacto: NV | NV | Ficha y precio sin sesión. La portada invita a iniciar sesión para personalizar y guardar favoritos [O] | NV | NV |
| **Vendedor en la ficha** | "Envío desde: Amazon / Vendido por: [vendedor]", junto al botón [O] | "Tienda oficial" = marca validada [O-ext]. "Full" = almacén de ML [S] | "Vendido por: [vendedor] · Conoce más información acerca del vendedor · N oferta(s) desde $X" [O] | Nombre del vendedor bajo el título y su garantía [S 2021] | Marketplace con vendedores externos [S]. Etiqueta NV |
| **Envío en la ficha** | Fecha concreta + **cuenta atrás de corte** ("Realiza el pedido en 4 hrs 19 mins") + CP detectado y editable [O] | NV | "Envío gratis a todo el país", domicilio o Click & Collect, CP o tienda [O] | Express < 48 h en 6 ciudades y recoger en tienda [S 2021]. Internacional desde EE. UU. con aranceles en el checkout [S 2026] | NV |
| **Pagos destacados** | Visa, MC, Amex, Carnet, efectivo, cuotas, vales, **pago en quincenas**, Amazon Access, tarjeta de regalo [O]. MSI en la ficha ("x9 meses sin intereses") [O] | Crédito a meses, débito, OXXO/PayCash, saldo Mercado Pago, **Meses sin Tarjeta** [O-ext] | MSI en la ficha ("hasta 6 meses sin intereses") y Tarjetas Liverpool [O] | Tarjetas, PayPal, MSI, pago en tienda con código de barras [S 2021]. Aplazo (quincenas) [S] | Crédito Coppel. Coppel Pay [S] |

## Notas por sitio

### Amazon México
- **Acceso.** La pantalla dice "Inicia sesión o crea tu cuenta". Pide primero el celular o el correo y después lleva por el camino que toque: entrar o registrarse [O, `amazon.com.mx/ap/signin`].
- **Cuentas sin contraseña.** Su ayuda dice que algunas cuentas usan contraseña y otras un código temporal enviado al celular o al correo. Para estas últimas el acceso es dar el número, recibir el código e ingresarlo. Amazon dice que recomienda no usar contraseñas [O, https://www.amazon.com.mx/gp/help/customer/display.html?nodeId=GAM5QWMWMTFCHEQT].
- **Si el código no llega.** Hay "Reenviar contraseña temporal" y, en algunas pantallas, "Enviar contraseña temporal por WhatsApp" al mismo número. Elegir WhatsApp vale solo para esa transacción [O, misma URL].
- **Passkeys.** Se configuran en Mi Cuenta → Inicio de sesión y seguridad. Hay una passkey por cada cuenta del proveedor (Apple, Google), y la contraseña sigue disponible. Requisitos mínimos: iOS 16, Android 9, Windows 10 y macOS Big Sur [O, https://www.amazon.com.mx/gp/help/customer/display.html?nodeId=TPphmhSWBgcI9Ak87p].
- **Vendedores externos.** Pedir a un vendedor sigue los mismos pasos que comprar a Amazon. Si el producto dice "Envío desde (vendedor)", el vendedor da el servicio al cliente. Si dice "Envíos desde Amazon" o lleva Prime, lo da Amazon [O, https://www.amazon.com.mx/gp/help/customer/display.html?nodeId=GEF528GN65XSJ7V8].
- **Devoluciones y reembolsos de vendedor.** La devolución va al vendedor, y su política está en la página del vendedor. Hay Garantía de la A a la Z si el vendedor no responde en 2 días hábiles [O, misma URL].
- **Ficha de producto, sin sesión** [O, producto de muestra, 2026-10-14]:
  - Precio y MSI.
  - "Entrega GRATIS el viernes, 16 de octubre", con opción de entrega hoy y cuenta atrás de la hora de corte.
  - "Se entregará a Toluca, 50010: actualizar ubicación". El CP se infiere sin login.
  - "Envío desde Amazon · Vendido por UGREEN GROUP LIMITED".
  - "Devolución sin costo durante 30 días" y "Transacción segura".
- **Pagos.** Lista oficial: Visa, Mastercard, American Express, Carnet, pago en efectivo, pago en cuotas, vales de despensa, pago en quincenas, Amazon Access y tarjetas de regalo. Solo se puede dividir el pago entre una tarjeta y una tarjeta de regalo [O, https://www.amazon.com.mx/gp/help/customer/display.html?nodeId=GFBWMNXEPYVJAY9A].
- **Condiciones de pago** [O-ext]:
  - MSI solo con bancos participantes y monto mínimo, no disponible con 1-Clic.
  - Efectivo: 72 h para pagar y comisión de $17 en OXXO.
- **Compra como invitado.** No se encontró página oficial que lo diga [I].

### Mercado Libre México
- **Acceso.** "Ingresa tu e-mail o teléfono para iniciar sesión", con un solo campo, "Crear cuenta" e "Iniciar sesión con Google". Al pie aparece "Protegido por reCAPTCHA" [O, `mercadolibre.com/jms/mlm/lgz/login`].
- **Registro.** Pasos: agregar e-mail, elegir nombre, validar teléfono y crear contraseña. El teléfono validado también sirve para entrar [O-ext, vendedores.mercadolibre.com.mx, respondió 403].
- **Validación de identidad.** Se hace con identificación y reconocimiento facial desde el Perfil. Según el extracto, no siempre es obligatoria para comprar [O-ext, `/ayuda/33107`].
- **Tiendas oficiales.** Espacio vinculado a una marca registrada que solo abre el titular o alguien autorizado, validado con documentación. No tiene costo extra ni da exclusividad [O-ext, https://www.mercadolibre.com.mx/ayuda/1087].
- **Full.** Es el almacén y envío de Mercado Libre [S].
- **Pagos.** Crédito a meses (la propia página dice 24 o 36 según la versión), débito, efectivo en OXXO y PayCash, saldo de Mercado Pago y Meses sin Tarjeta (Mercado Crédito). Este último puede pedir confirmar el celular y validar identidad [O-ext, `mercadolibre.com.mx/gz/home/payments/methods`].
- **Anti-bot, no evidencia de diseño.** Al abrir un listado, la navegación automatizada fue redirigida a "Para continuar, ingresa a tu cuenta". Parece una medida anti-bot y no se debe citar como diseño.

### Liverpool
- **Acceso.** Pantalla alojada en `login.liverpool.com.mx` con correo electrónico, contraseña con "Mostrar contraseña", "¿Olvidaste tu contraseña?", "Crear cuenta", "Continuar con Apple" y recuperación para quien entraba con Facebook. Muestra los logos de las tiendas del grupo e indica que con una sola cuenta se entra a todas [O].
- **Propuesta de valor de la cuenta.** La portada dice que iniciar sesión sirve para recibir recomendaciones personalizadas y guardar favoritos [O].
- **Ficha de producto de marketplace** [O]:
  - "Vendido por: SWISS CODE", con enlace a información del vendedor.
  - "1 oferta(s) desde $299.00".
  - "Envío gratis a todo el país", con domicilio o Click & Collect, y "ingresa tu código postal".
  - "hasta 6 meses sin intereses".
- **Plataforma.** Usa Mirakl para su marketplace, con más de 520 vendedores [S, blog de Mirakl, año NV].
- **No verificado.** Compra como invitado, momento en que pide la cuenta y lista completa de pagos. La lista de pagos de 2015 (PayPal, transferencia, efectivo) es antigua [S 2015].

### Walmart México
- **Acceso.** En la portada aparece "Inicia sesión o crea una cuenta" [O]. El Centro de Ayuda mostró un reto anti-bot ("Verifica tu identidad") y no se evitó, así que identificador y método quedan NV.
- **Guía de compra** [S, Xataka 2021]:
  - Asume que el comprador ya tiene cuenta.
  - El vendedor externo aparece bajo el nombre del producto, junto con su garantía.
  - Las devoluciones en tienda excluyen a los vendedores externos.
  - Express en menos de 48 h en 6 ciudades.
  - Pagos: tarjetas, PayPal, MSI de hasta 24 meses y pago en tienda con código de barras.
- **Internacional.** Desde el 11 de junio de 2026, Walmart.com (EE. UU.) vende a México. Los aranceles, impuestos y cargos estimados se muestran en el checkout para que el cliente vea el total antes de pagar [S/oficial, https://corporate.walmart.com/news/2026/06/11/walmart-opens-walmartcom-to-international-customers-unlocking-access-to-hundreds-of-thousands-of-items-with-shipping-available-to-mexico].

### Coppel
- **Acceso.** Pantalla en `login.coppel.com` con un campo "Correo electrónico o celular", "Regístrate" y las opciones Google, Microsoft, Apple y "Continuar con acceso personal". No se comprobó qué es esta última [O].
- **Paralelo con Totalplay (cliente con producto financiero previo).** La cuenta digital se vincula con el Crédito Coppel usando número de cliente, teléfono y fecha de nacimiento [S, Mediotiempo, año NV].
- **Marketplace.** Acepta vendedores externos formalizados [S].

## Patrones comunes

1. **Primero el identificador, en un solo campo, con celular o correo.** Lo hacen Amazon, Mercado Libre y Coppel [O]. Amazon une además acceso y registro en una sola pantalla. Liverpool es la excepción y sigue con correo y contraseña [O].
2. **Se abandona la contraseña.** Amazon ya ofrece cuentas sin contraseña con código y passkeys, y manda el código por SMS, correo o WhatsApp [O]. Baymard 2026 confirma la tendencia (https://baymard.com/blog/accounts-and-self-service-ux-research-2026).
3. **Acceso social como alternativa.** Mercado Libre ofrece Google, Liverpool Apple y Coppel Google, Microsoft y Apple [O].
4. **La ficha es pública y responde sin sesión**: precio, MSI, fecha de entrega y código postal inferido o editable (Amazon, Liverpool) [O].
5. **"Vendido por" junto al botón de compra** (Amazon, Liverpool [O]; Walmart [S]). Amazon separa además "Envío desde", que decide quién atiende al cliente [O].
6. **Fecha concreta de entrega y hora de corte** (Amazon) [O]. Liverpool destaca el envío gratis y Click & Collect [O].
7. **Pagos locales a la vista**: MSI en la ficha, efectivo en tiendas de conveniencia y crédito sin tarjeta o en quincenas (Amazon "Pago en quincenas", ML "Meses sin Tarjeta", Walmart con Aplazo) [O/S].
8. **Cuenta del comercio ligada a un producto financiero o cliente previo** (Crédito Coppel [S], Tarjetas Liverpool [O]). Es el paralelo más cercano a "cliente Totalplay elige su contrato".

## Qué implica para Totalplay

Cada punto dice en qué se apoya. Ninguno decide por negocio: los que tocan reglas de negocio o
decisiones "por definir" del proyecto se marcan **por confirmar**.

1. **Teléfono + código está en línea con el mercado.** Amazon, Mercado Libre y Coppel aceptan el celular como identificador [O].
   - Cinco cosas que el portal debe cumplir:
     - Pegar el código y autollenado (`one-time-code`, WCAG 3.3.8).
     - Reenvío.
     - Mostrar el número enmascarado y poder corregirlo.
     - Un canal alterno (correo o WhatsApp, como Amazon).
     - Mensajes de error específicos.
   - Por confirmar con Seguridad: NIST SP 800-63B-4 clasifica el SMS como "restricted" y pide una alternativa. La documentación del proyecto ya advierte del riesgo de depender solo de OTP. Amazon MX ofrece passkeys como precedente local.
2. **Sin compra como invitado (regla de negocio).** Los grandes también parecen exigir cuenta [I/S], así que la regla no es atípica en México.
   - Lo que el benchmark sí muestra [O]: ficha, precio y entrega visibles sin sesión.
   - Mitigación con fuente: pedir el acceso lo más tarde posible, dentro del checkout y sin perder el carrito (Baymard, NN/g).
3. **Riesgo con Google Shopping, por confirmar.** Merchant Center prohíbe exigir cuenta para ver productos, precios o navegar. Exige que cualquier cliente pueda comprar al precio enviado "sin inscribirse en un programa de membresía". Su función opcional de enlace directo al checkout pide que el carrito o el checkout no requieran sesión.
   - Hay que confirmar con quien gestione Merchant Center si una cuenta gratuita obligatoria al pagar choca con esa política.
   - Fuentes: https://support.google.com/merchants/answer/6150244 · https://support.google.com/merchants/answer/6324386 · https://support.google.com/merchants/answer/13945960
4. **Precio distinto para clientes Totalplay.** Si existe, el feed debe llevar el precio que ve un visitante anónimo. Google exige el mismo precio sin importar las cookies o el dispositivo (https://support.google.com/merchants/answer/4752265). Por confirmar si existe tal precio diferenciado.
5. **Selección de contrato.** No hay referente público directo; el más cercano es la vinculación del Crédito Coppel [S]. Con base en NN/g (2025):
   - Pedirla después de identificar al cliente.
   - Recordar la última elección.
   - Permitir cambiarla sin volver a iniciar sesión.
   - Pedirla solo si la compra depende del contrato, cosa que hay que confirmar con negocio.
6. **Vendedor y envío.** Adoptar la separación de Amazon entre "Vendido por" y "Envío desde", y decir quién atiende, devuelve y reembolsa [O].
   - La tienda oficial debe significar marca verificada (como Mercado Libre).
   - Si hay varias ofertas, indicarlo, como hace Liverpool.
   - Por confirmar con Legal quién es el "proveedor" ante la LFPC (art. 76 Bis fr. III: domicilio y teléfonos antes de la transacción).
7. **Entrega express y programada.** Fecha concreta por opción y hora de corte con cuenta atrás. Lo hace Amazon [O], y Baymard 2025 mide que el 48 % y el 83 % de los sitios no lo hacen.
8. **Productos internacionales.** Aranceles e impuestos estimados antes de pagar (precedente de Walmart.com 2026 [S]; LFPC art. 7 Bis exige el monto total).
9. **Pagos.** "No aceptaron el método de pago" es la razón número 4 de abandono en México (AMVO 2026).
   - Comparar los métodos del portal con la mezcla medida por AMVO: débito 69 %, crédito 54 %, efectivo en cadenas 23 %, entre otros.
   - Préstamo Totalplay se muestra solo a clientes elegibles, por regla del proyecto [M-06].
10. **Botones que se mueven al hacer scroll.** Es un fallo de CLS medible (web.dev: el scroll no cuenta como entrada del usuario). Reportarlo con su valor del percentil 75 en móvil, no como opinión.

## Lo que no se pudo verificar

- **Cuándo pide la cuenta cada sitio** (al agregar o al pagar). No se agregó nada al carrito: es una acción sobre el sitio que se evitó en esta investigación.
- **Mercado Libre:** si tiene passkeys o acceso con código sin contraseña (no se encontró anuncio oficial).
- **Walmart y Coppel:** métodos de acceso y lista vigente de pagos, más allá de la primera pantalla de Coppel.
- **Liverpool:** compra como invitado y métodos de pago completos.
- **Baymard sobre etiquetas de vendedor y carrito multi-vendedor:** no hay artículo público. Puede existir en Baymard Premium.
