# Login, registro, crédito Totalplay y plazos fijos

Documento de trabajo de Alan para la auditoría de login y registro y el discovery de crédito. Indexa las
transcripciones que hablan de cuatro temas:

- login y registro;
- el Préstamo Totalplay (crédito Totalplay);
- los plazos fijos;
- el registro escalonado, en el que el usuario va capturando sus datos poco a poco.

Se armó el 15 dic 2026 revisando todas las transcripciones del repo y las de la carpeta de Descargas.

- **Las transcripciones** viven todas en [`fuentes/transcripciones/`](../../fuentes/transcripciones/), con su
  [índice por fecha y frente](../../fuentes/transcripciones/_indice.md). Las copias que antes había en la carpeta de
  este tema se conservan en `fuentes/transcripciones/_duplicados/`.
- **Las capturas de la demo de plazos fijos** del 10 dic (8, de la 1:44 a la 1:54 pm) están en
  [`capturas-plazos-fijos/`](../40-checkout-y-pago/capturas-plazos-fijos/). Antes estaban en la carpeta `Plazos fijos/` de la raíz y, hasta el 16 dic, junto a este documento.

## Índice

Temas: **L** = login · **R** = registro · **C** = Préstamo Totalplay · **P** = plazos fijos · **E** = registro escalonado.
● = se habla con detalle · ○ = mención breve.

| Fecha | Sesión | L | R | C | P | E |
|---|---|:-:|:-:|:-:|:-:|:-:|
| 28 sep | Consolidación del flujo de autenticación (rediseño de la app) | ● | ● |  |  | ○ |
| 2 oct | Flujos de comercio y validación de cuentas (rediseño de la app) | ● | ● | ○ |  |  |
| 6 oct | Planeación sprint (perfilamiento progresivo) | ○ | ● |  |  | ● |
| 8 oct | Avances registro de perfil progresivo | ● | ● | ○ |  | ● |
| 19 oct | Revisión avance portal web: login y registro en pausa | ● | ○ | ● |  |  |
| 21 oct | Revisión avance portal web: el login se reanuda con el flujo de la app | ● | ● | ○ |  |  |
| 26 nov | Navegación y diseño del marketplace | ● | ○ | ● | ○ | ○ |
| 1 dic | Daily | ○ | ○ | ○ |  |  |
| 3 dic | Daily | ● | ● |  |  | ● |
| 4 dic | Daily | ● | ● | ● |  | ○ |
| 7 dic | Daily · Documentación PLP e investigación de crédito | ○ | ○ | ● |  |  |
| 7 dic | Solicitud de data · Login Marketplace (Diego) | ● | ● | ○ |  |  |
| 7 dic | Dudas · Reglas de negocio (Cris) | ● | ● | ● | ● |  |
| 9 dic | Daily | | ○ | ○ |  |  |
| 10 dic | Experiencia de pagos a plazos (Alex) | | ○ | ● | ● |  |
| 14 dic | Daily | ● | ● | ● | ○ | ● |
| 15 dic | Daily · Product Team | ● | ● | ● | ● | ● |
| 16 dic | Financiamiento y experiencia de compra (Cris y Roberto) |  |  | ● | ● | ○ |

**No se copiaron:**
- Las sesiones de salud (8, 9 y 11 dic): ahí «crédito» quiere decir financiar servicios médicos.
- Las de sellers (3, 4 y 6 nov): hablan del registro de sellers, no del de usuarios.

## Lo que dicen, por tema (diciembre)

### Login y registro
- **Qué hay que auditar** (dailies del 3 y 14 dic):
  - con quién hablar;
  - qué datos mínimos pide el registro;
  - cómo funcionaría el registro progresivo;
  - cómo afecta el login a la compra, hasta el checkout.
- **Medición** (4 y 7 dic):
  - Google Analytics solo mide la compra; la web no mide login ni registro.
  - Diego puede armar una muestra de 3 meses del flujo que se le defina.
  - En la app el login sí se mide, aunque muchos eventos están rotos.
- **Cris** (7 dic):
  - Que se mantenga el teléfono con código, como se planteó.
  - No pedir el registro al agregar al carrito.
  - Pedir teléfono y correo juntos lo deja a propuesta del equipo.
- **Hallazgo de Alan** (14 dic): la dirección se pide hasta 3 veces (registro, compra y checkout), y el cambio que se pidió no se ha hecho.
- **Bloqueo** (15 dic): para validar el flujo de usuario nuevo hace falta que Sheila borre los teléfonos de prueba.

### Préstamo Totalplay (crédito Totalplay)
Las reglas las explicó Cris el 7 dic:
- **Cómo se obtiene:**
  - Es solo por invitación, para clientes con 6 meses o más de Telco.
  - El área de crédito revisa buró y círculo.
  - El monto va de 2,000 a 40,000 pesos, con excepciones de hasta unos 500,000.
- **Cómo se activa:** con un onboarding en la app (INE, validación de rostro, y términos con el contrato). Sin ese onboarding no se puede usar.
- **Cómo se usa:**
  - Modalidad revolvente a 30 días sin interés.
  - Plazos fijos de 3, 5 y 7 con interés. No se pueden adelantar.
  - El mínimo es de 50 pesos por plazo: 150 pesos a 3 plazos, 300 a 5 y 350 a 7.
- **Si se atrasa:** se cobran intereses y se bloquea la cuenta.
- **En la compra:** se debe mostrar con transparencia el precio sin plazo y el precio por plazo.
- **Problemas:**
  - Falta información sobre cómo activarlo.
  - La oferta no está segmentada.
  - Sin sesión iniciada no se ve nada del préstamo.
- **Cuenta de prueba** (Alex, 15 dic): el área de crédito tiene que «sembrar» la cuenta, o no aparece la oferta. Hay que pedirle a Julio que los conecte.
- **Quién lo lleva** (Alex, 15 dic): «toda un área de crédito».
  - El 7 dic, Jess dijo que el dueño era Roberto.
  - Alex lo corrigió: Roberto lleva los plazos fijos con bancos, no el préstamo.
- **Sesión con Cris y Roberto** (16 dic, [transcripción](../../fuentes/transcripciones/2026-12-16_financiamiento-y-experiencia-de-compra.txt); la grabación empieza con la explicación de Cris ya empezada):
  - **Prioridad:** al cliente con préstamo se le muestra primero el Préstamo, en las cards de producto y en el checkout. Le sigue el botón de Azteca y luego los pagos fijos. Al cliente Telco se le muestran ambos, uno con prioridad sobre el otro. Al que no es cliente, solo los pagos fijos.
  - **Plazo por defecto:** el más alto al que ese producto o pedido tenga acceso. El préstamo solo tiene 3, 5 y 7.
  - **Datos que dio Cris, de memoria:** cerca del 94 % de los clientes compra con préstamo. El ticket promedio es de unos 1,000 pesos en la app (clientes Telco) y de unos 4,000 en la web, donde casi todos son invitados. Rafa tiene los números de quienes hacen el onboarding y no usan el préstamo.
  - **Onboarding:** el biométrico facial, la INE y la aceptación del contrato no se pueden quitar (regulación). El orden y el cómo sí se pueden proponer, y el área de crédito lo valida. Dura unos 20 minutos.
  - **Biométrico:** en la app no se pide por debajo de 2,000 pesos. La web no tiene proveedor de biométrico y manda a la app. Cris ve riesgo de fraude en que hoy la web no valide nada.
  - **Oferta:** se retira si no se usa en cierto tiempo y se vuelve a ofrecer pasado un periodo (Julio sabe cuánto). Error en la app: el banner «Utiliza tu préstamo» sale a todos los que tienen oferta, aunque ya la hayan activado. Cris propone un aviso en el checkout para quien no la ha activado.
  - **No Telco:** ofrecerles préstamo ni siquiera está planteado.
  - **Quién sabe:** el equipo de UX que diseñó el flujo (hoy en IPTV), el área de crédito y producto (Adrián), que tiene las pantallas de la app. Julio conecta con crédito. Solo ellos conocen el préstamo; los plazos fijos los lleva el equipo de Roberto.
  - **Pruebas:** no se puede activar una cuenta real. Se pide al equipo de QA que preste una cuenta de prueba con préstamo activo; cancelan el pedido después.
  - **Para la siguiente semana, Cris espera** el journey completo de cómo se muestran pagos fijos y préstamo, del home al checkout, para Telco y no Telco, antes que mejorar la activación. Para ella el problema mayor es cómo se comunica y se usa, no el onboarding.

### Plazos fijos con tarjeta bancaria
Demo de Alex del 10 dic. No hay video, pero sí transcripción.
- **Qué es:**
  - Es un pago nuevo con tarjeta de crédito bancaria que cobra un costo de financiamiento según el plazo.
  - No son meses sin intereses.
- **Cómo funciona:**
  - Las promociones se configuran por seller.
  - Solo se permite una forma de pago por carrito; no se puede combinar con el Préstamo.
  - Si el monto no alcanza, se rechaza el carrito completo.
- **Errores que vio Alex:**
  - Cuando la promoción vence, el carrito la sigue mostrando.
  - El checkout corto «One Click» parece un loader y necesita una experiencia nueva.
- **Responsables:** Roberto lleva la relación con los bancos, la conciliación y la negociación. Jorge está investigando el tema, y Alex avisará cuando esté en producción (15 dic).
- **Sesión del 16 dic (Roberto y Cris):**
  - Ya está activo al 100 %. Para probarlo: productos de la tienda Pacar (zapatos). Hay que agregar más de un producto para llegar al último plazo.
  - Las promociones se identifican por la tarjeta con la que se paga. En la prueba, una Scotiabank mostró pago único, 3 y 6 meses para un ticket de 1,000 pesos. BBVA aún no sale por configuración. Roberto dice que irán todos los bancos nacionales.
  - El costo es una comisión que paga el cliente (por ejemplo, 10,000 pesos financiados cuestan 11,000). La funcionalidad permite que luego sea sin intereses, si un banco o un seller absorbe la sobretasa. Hay planes de 3 a 24 meses.
  - Roberto: la experiencia debe empezar al ver el producto, no en el checkout. Cris: mostrarlo desde la card o la PDP, sin saturar la PLP.
  - Mostrar o no el total con comisión es decisión de negocio y sigue sin definirse. Cris recuerda que legal pide claridad. Falta una sección donde el cliente vea los métodos de pago, las promociones y las reglas: hoy el enlace lleva a un PDF con información incorrecta.
  - **Incidencia:** al comprar como invitado llega un estado de cuenta de «crédito Totalplay» en ceros, y el cliente siente que alguien pidió un crédito a su nombre. Roberto no sabe si ya se corrigió.

### Registro escalonado
- **3 dic:** Jorge lo plantea como duda: cuáles son los datos mínimos y cómo ir sumando información.
- **14 dic:** Jorge lo liga con los biométricos. El registro empieza con lo mínimo y crece según los servicios que pida cada usuario, por ejemplo el crédito.
- **15 dic:** Jorge pide mapear los datos mínimos para dar de alta a un usuario no Telco y los montos mínimos que activan los biométricos.
- **Base anterior:** el perfilamiento progresivo del rediseño de la app (6 y 8 oct), en [`../docs/perfilamiento-progresivo.md`](../../docs/perfilamiento-progresivo.md).

## Dailies de diciembre (1 al 15)

| Día | Transcripción |
|---|---|
| 1, 4, 7, 9, 14 y 15 | Sí, en `fuentes/transcripciones/` |
| 3 | Sí. Se trajo de Descargas el 15 dic (`2026-12-03_daily-temporary.txt`) |
| 2 | No hubo daily. Hubo un «Repaso de entrega» y solo está su resumen de Read AI |
| 8 | Se grabó como «Handoff UX y trazabilidad CLP». Solo está el resumen de Read AI |
| 10 | Read AI no grabó daily ese día |
| 11 | Se grabó como «Flujo ODI y responsabilidades de diseño». Solo está el resumen de Read AI |


## Pendientes

- **Sesión con Cris y Roberto del 16 dic:** ya se hizo (arriba). Falta preparar para la siguiente semana el journey completo de pagos fijos y préstamo, del home al checkout, para Telco y no Telco.
- **Cuenta de prueba del préstamo:** pedírsela a Julio o al equipo de QA (Cris, 16 dic).
- **Sesión con el área de crédito:** pedírsela a Julio (requisitos mínimos para activar el crédito). Pedir a Rafa los números de onboarding sin uso.
- **Usuario nuevo:** confirmar con Sheila que ya borró el número de prueba y reanudar la validación del flujo.
