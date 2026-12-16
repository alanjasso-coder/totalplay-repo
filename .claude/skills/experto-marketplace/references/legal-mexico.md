# Marco legal mexicano que condiciona el UX de un marketplace

**Fecha de consulta:** 2026-10-14 · **Uso:** referencia para la skill "experto en marketplace (e-commerce) en México".

> **No es asesoría legal; validar con el área jurídica de Totalplay.** Los artículos se citan del texto vigente publicado por la Cámara de Diputados o del DOF en la fecha de consulta. Lo que dice "Qué exige" está parafraseado. "Certeza" indica si el dato se leyó en el texto oficial.

## Contenido
1. [LFPC: Ley Federal de Protección al Consumidor](#1-lfpc)
2. [Reglamento de la LFPC](#2-reglamento-de-la-lfpc)
3. [NMX-COE-001-SCFI-2018: comercio electrónico](#3-nmx-coe-001-scfi-2018)
4. [Datos personales (LFPDPPP 2025)](#4-datos-personales)
5. [Menores de edad y productos restringidos](#5-menores-y-productos-restringidos)
6. [Comprobantes fiscales (CFDI) e IVA de plataformas](#6-cfdi-e-iva-de-plataformas)
7. [Dark patterns: base legal mexicana y referencias internacionales](#7-dark-patterns)
8. [Contratos de adhesión, contratación electrónica y conservación](#8-contratos-y-conservacion)
9. [Resumen: pantalla del funnel → obligaciones](#9-resumen-por-pantalla)
10. [Lo que NO pude verificar](#10-lo-que-no-pude-verificar)

---

## 1. LFPC
Texto vigente: **última reforma publicada en el DOF el 12-12-2025**. Los montos de multas los actualizó un Acuerdo publicado en el DOF el 23-12-2025, vigente para 2026. Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPC.pdf. Multas 2026: art. 127, de $760.89 a $2,434,847.42; art. 128 (incluye 7, 10, 76 Bis y 92), de $1,093.02 a $4,274,960.73.

**LFPC art. 7: informar y respetar condiciones**
- Qué exige: el proveedor debe informar y respetar precios, cargos, plazos, restricciones y demás condiciones ofrecidas. No puede negar el bien ni la información a nadie.
- UX: PDP, carrito, checkout, confirmación (el precio mostrado tiene que sostenerse hasta el cobro).
- Hallazgo típico: si el precio cambia entre la PDP y el pago, o la promoción "desaparece" en el checkout, se incumple el art. 7.
- Fuente: LFPC (URL arriba) · verificado en texto oficial.

**LFPC art. 7 Bis: monto total a pagar**
- Qué exige: mostrar de forma notoria y visible el total a pagar, con impuestos, comisiones, intereses, seguros y cualquier otro cargo, sea de contado o a crédito.
- UX: tarjeta de listado, PDP, carrito, resumen de checkout, simulador del Préstamo.
- Hallazgo típico: si el costo de envío o la "comisión por servicio" aparece hasta el último paso (*drip pricing*), se infringe el 7 Bis.
- Fuente: LFPC · verificado en texto oficial.

**LFPC art. 10 (2º párr.): cargos y servicios no consentidos**
- Qué exige: prohíbe prácticas coercitivas o desleales y cláusulas abusivas. Prohíbe agregar servicios no solicitados ni aceptados expresamente y cobrar cargos sin consentimiento previo.
- UX: carrito y checkout (garantía extendida, seguro, instalación, donativos).
- Hallazgo típico: si el seguro o la garantía extendida vienen **preseleccionados** en el carrito ("agregamos protección; quítala si no la quieres"), se arriesgan el art. 10 y el art. 53 del Reglamento (§ 2).
- Fuente: LFPC · verificado en texto oficial.

**LFPC art. 15: no cobrar antes de entregar**
- Qué exige: un cargo directo a tarjeta o cuenta solo procede a la entrega, salvo consentimiento expreso del consumidor para cobrar antes.
- UX: checkout de entrega programada, preventas, productos internacionales con entrega larga.
- Hallazgo típico: si se cobra al confirmar una entrega programada a 15 días sin un consentimiento expreso visible, hay riesgo bajo el art. 15.
- Fuente: LFPC · verificado en texto oficial.

**LFPC arts. 16, 17, 18 y 18 Bis: uso de datos con fines publicitarios**
- Qué exige: informar gratis qué datos se tienen y con quién se compartieron (respuesta en 30 días). La publicidad enviada debe identificar al proveedor y a PROFECO. El consumidor puede pedir no ser contactado y que sus datos no se cedan. No se puede enviar publicidad a quien la rechazó o está inscrito en el registro de PROFECO (REPEP).
- UX: preferencias de comunicación, pie de correos y SMS, alta de *opt-in* en el registro.
- Hallazgo típico: si los SMS promocionales no traen la identidad del remitente ni una forma de baja, se infringe el art. 17.
- Fuente: LFPC · verificado en texto oficial.

**LFPC art. 32 (y 37): información y publicidad veraz**
- Qué exige: la información y la publicidad deben ser veraces, comprobables y claras. Prohíbe las que induzcan a error por ser inexactas, exageradas, parciales o tendenciosas, aunque sean verdaderas. Si no se cumple lo ofrecido, el art. 37 obliga a cumplirlo o a reponer gastos y a bonificar.
- UX: banners, PDP, badges ("más vendido", "envío gratis"), reseñas, contadores, comparativos.
- Hallazgo típico: si se muestra "Solo quedan 2" o un contador que se reinicia sin base real, se arriesga el art. 32.
- Fuente: LFPC · verificado en texto oficial.

**LFPC arts. 33, 34, 38, 39 y 40: información específica del producto**
- Qué exige: (33) en importados, el país de origen, dónde repararlo, instrucciones y garantía. (34) los datos van en español y el precio en moneda nacional. (38) las restricciones de uso deben ser claras. (39) hay que avisar si el producto es usado, reconstruido o tiene defectos. (40) quien diga "garantía" debe explicar en qué consiste y cómo se hace válida.
- UX: PDP de productos internacionales y reacondicionados, PDP en general.
- Hallazgo típico: si un producto internacional se muestra en USD o sin país de origen, se incumplen los arts. 33 y 34.
- Fuente: LFPC · verificado en texto oficial.

**LFPC arts. 42 y 43: entrega conforme a lo ofrecido y existencias**
- Qué exige: entregar en los términos anunciados. Si un producto se anuncia como disponible, la ley presume que existe. No se puede condicionar una venta a la compra de otro producto o servicio.
- UX: disponibilidad en PDP, promesas de entrega express o programada, *bundles*.
- Hallazgo típico: si un producto marcado "disponible" se cancela por falta de stock, o una compra exige contratar un servicio Totalplay, se arriesga el art. 43. Ofrecer el Préstamo solo a clientes elegibles es otro asunto (ver § 4 y § 10).
- Fuente: LFPC · verificado en texto oficial.

**LFPC arts. 46 a 50: promociones y ofertas**
- Qué exige: "oferta" o "descuento" significa un precio inferior al normal del establecimiento (46). El anuncio debe indicar condiciones y plazo o volumen; si no los indica, se presume vigencia indefinida (48). No se puede anunciar un valor notoriamente superior al de mercado (49). Si se incumple, el consumidor elige cumplimiento, un equivalente o la rescisión, y cobra la diferencia (50).
- UX: precio tachado, banners de Hot Sale o Buen Fin, cupones, letra chica de la promoción.
- Hallazgo típico: si el precio "antes" tachado nunca se cobró, o el banner no dice vigencia ni restricciones, se arriesgan los arts. 46 a 49.
- Fuente: LFPC · verificado en texto oficial.

**LFPC arts. 51 a 55: ventas fuera del establecimiento ("mediatas o indirectas")**
- Qué exige: en ventas a distancia el proveedor debe asegurar la entrega al consumidor identificado. Debe permitir reclamaciones y devoluciones por medios similares a los de la venta. Debe cubrir el envío en devoluciones o reparaciones por garantía, salvo pacto en contrario. Debe informar antes el precio, la fecha aproximada de entrega, el seguro, el flete y la marca (53). Debe advertir los cargos automáticos (54) y llevar registros que identifiquen cada transacción (55).
- UX: checkout (fecha estimada, costo de envío), flujo de devoluciones *online*, número de pedido.
- Hallazgo típico: si la compra es *online* pero la devolución exige ir a tienda o llamar, se arriesga el art. 53 fr. II.
- Fuente: LFPC · verificado en texto oficial. Que el capítulo aplique al e-commerce es una interpretación, apoyada en la NMX 5.2.1.4.

**LFPC art. 56: revocación (retracto) en 5 días hábiles**
- Qué exige: el consumidor puede revocar sin responsabilidad dentro de los **5 días hábiles** siguientes a la entrega o a la firma, lo que ocurra al último. Lo hace con aviso, entregando el bien o por otro medio fehaciente. El proveedor reintegra el precio y el consumidor paga flete y seguro. En servicios no aplica si el servicio se presta a 10 días hábiles o menos de la orden.
- UX: política de devoluciones, botón "Cancelar o devolver" en "Mis pedidos", T&C.
- Hallazgo típico: si la política dice "no hay devoluciones salvo defecto", o exige justificar el motivo dentro de los 5 días, contradice el art. 56.
- Fuente: LFPC · verificado en texto oficial.

**LFPC art. 66: operaciones a crédito (aplica al Préstamo Totalplay si lo otorga un proveedor no financiero)**
- Qué exige: informar antes el precio de contado, los cargos, el número y la periodicidad de los pagos y el derecho a liquidar por adelantado. Indicar la diferencia entre contado y crédito, el total a pagar desglosado y la tasa. Enviar un estado de cuenta al menos bimestral.
- UX: selector de método de pago, simulador de plazos, resumen previo a la autorización biométrica.
- Hallazgo típico: si el Préstamo muestra "$X al mes" sin el total a pagar ni el precio de contado, se incumplen el art. 66 y el 7 Bis.
- Fuente: LFPC · verificado en texto oficial. **Ojo:** el art. 5 excluye los servicios regulados por leyes financieras que prestan entidades supervisadas, así que si el crédito lo otorga una entidad financiera aplica otra regulación (ver § 10).

**LFPC art. 76 Bis: transacciones electrónicas (reformado el 12-12-2025)**
- Qué exige: (I) confidencialidad: los datos no pasan a proveedores ajenos a la transacción sin autorización expresa. (II) medidas de seguridad, informando sus características generales **antes** de la transacción. (III) dar antes de la compra domicilio físico, teléfonos y medios para reclamar. (IV) evitar prácticas engañosas. (V) derecho a conocer términos, costos, cargos adicionales y formas de pago. (VI) respetar cantidad y calidad elegidas y la decisión de no recibir avisos comerciales. (VII) no usar estrategias sin información clara, sobre todo hacia niños, adultos mayores y enfermos, con avisos cuando el contenido no sea apto.
- **Nuevas (DOF 12-12-2025, vigentes desde el día siguiente):** (VIII) informar de forma destacada los cobros recurrentes (periodicidad, monto, fecha), con consentimiento expreso e informado; las renovaciones automáticas se avisan con al menos **5 días naturales** de anticipación y se cancelan sin penalización. (IX) mecanismo de cancelación inmediata de servicios, suscripciones o membresías.
- UX: footer y "Contacto" (III), sello o mensaje de pago seguro (II), checkout, preferencias, suscripciones digitales del marketplace (VIII y IX).
- Hallazgo típico: si una suscripción digital se contrata con un clic pero solo se cancela por teléfono, o se renueva sin aviso previo, se incumplen las fracciones VIII y IX.
- Fuente: LFPC · verificado en texto oficial.

**LFPC arts. 77 a 79 y 92 a 93: garantías, devolución y bonificación**
- Qué exige: la garantía no puede ser menor a **90 días** desde la entrega (77). La póliza debe ser clara y entregarse con el bien (78). Se puede exigir indistintamente al productor, importador o distribuidor (79). Si el bien no corresponde a lo ofrecido, procede reposición o devolución más una bonificación de al menos 20% (92 y 92 Ter). La devolución se hace **por el mismo medio de pago**, salvo que el consumidor acepte otro (92, reforma 2019). La reclamación se presenta en 2 meses desde la recepción y se atiende en 15 días (93).
- UX: PDP (garantía), "Mis pedidos" (reportar problema), reembolsos.
- Hallazgo típico: si el reembolso se da solo en "saldo o monedero del marketplace" sin opción a la tarjeta original, se arriesga el art. 92.
- Fuente: LFPC · verificado en texto oficial.

**Reformas e iniciativas sobre plataformas digitales**
- Vigente: solo la reforma al art. 76 Bis (fracciones VIII y IX; DOF 12-12-2025). La LFPC **no** define "marketplace" ni "intermediario"; esa figura existe en la NMX (§ 3).
- Iniciativa, **no ley**: art. 32 Bis, que obligaría a mostrar en la ficha el historial de precios de productos con descuento (dip. Yerico Abramo Masso, Gaceta del 12-11-2025: https://gaceta.diputados.gob.mx/PDF/66/2025/nov/20251112-II-5.pdf). Certeza: verificado que es iniciativa; estado actual no verificado.
- Iniciativas reportadas por prensa sobre precio final desde el inicio y *drip pricing* (reforma al art. 7): fuente secundaria (https://dplnews.com/monreal-propone-plataformas-muestren-precio-final/); no verificadas en el texto oficial.

## 2. Reglamento de la LFPC
Publicado en el DOF el 19-12-2019. Fuente: https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LFPC_191219.pdf

**Reglamento LFPC art. 6: precio total y CAT**
- Qué exige: el precio total incluye impuestos, comisiones, intereses, seguros, cargos de administración y **envío**. En operaciones a crédito hay que informar el **Costo Anual Total (CAT)** antes de contratar, y señalarlo de forma notoria en la publicidad. El comprobante se entrega por medios electrónicos si el consumidor lo elige.
- UX: Préstamo Totalplay (CAT visible en la PDP y en el checkout), carrito con envío incluido en el total.
- Hallazgo típico: si se anuncian "pagos chiquitos" sin CAT, se incumple el art. 6.
- Fuente: Reglamento LFPC · verificado en texto oficial.

**Reglamento LFPC art. 53 (servicios adicionales) y arts. 60 y 61 (REPEP)**
- Qué exige: un servicio adicional requiere consentimiento previo y expreso, y el silencio ante una oferta no cuenta como aceptación (53). El consentimiento expreso que el consumidor da a un proveedor para recibir publicidad prevalece sobre su inscripción en el REPEP, solo para ese proveedor, y es revocable (60).
- UX: complementos en el carrito; casilla de *opt-in* de marketing en el registro, expresa y revocable.
- Hallazgo típico: si el registro da por hecho el permiso de marketing, ese permiso no podrá invocarse frente al REPEP.
- Fuente: Reglamento LFPC · verificado en texto oficial.

## 3. NMX-COE-001-SCFI-2018
Declaratoria de vigencia en el DOF el 30-04-2019; vigente desde el 01-05-2019. La Secretaría de Economía la lista como VIGENTE. Texto completo: https://platiica.economia.gob.mx/normalizacion/wp-content/uploads/sites/2/PDF_Normas_Publicas/NMX-COE-001-SCFI-2018.pdf · Declaratoria: https://sidof.segob.gob.mx/notas/docFuente/5559015

**Carácter (voluntaria, con matices).** Es Norma Mexicana, no NOM. Según el art. 73 de la Ley de Infraestructura de la Calidad, los estándares son voluntarios por regla general. Hay excepciones: cuando quien vende **declara** que cumple (fr. IV) o cuando una ley la hace obligatoria (fr. V) (https://www.diputados.gob.mx/LeyesBiblio/pdf/LICal_010720.pdf). Además, el art. 76 Bis 1 de la LFPC dice que quien vende por medios electrónicos "se guiará" por esta norma, y le fija contenidos mínimos: especificaciones, verificar la intención de compra, aceptar, prueba de la transacción, seguridad, quejas, identidad, pago y entrega. La propia NMX (4.1) pide indicar en el sitio si se cumple. Certeza: textos verificados; el grado en que es exigible es interpretación jurídica, no verificada. **No aplica a servicios financieros (1.2).**

**NMX 3.12, 3.16, 4.4, 5.1.7 y 5.3.6: figura de marketplace**
- Qué exige: define al **Proveedor intermediario** (opera la plataforma que conecta a terceros con consumidores) y al **Tercero proveedor** (el vendedor). Los T&C deben delimitar las obligaciones de cada uno, sin quedar por debajo de la LFPC. El intermediario debe exigir al vendedor que cumpla los requisitos de información de producto.
- UX: T&C, PDP ("Vendido por…"), centro de ayuda.
- Hallazgo típico: si los T&C dicen "el marketplace no responde por los productos de terceros" sin decir quién responde y cómo, se falla la 4.4 y se arriesga el art. 90 de la LFPC.
- Fuente: NMX · verificado en texto oficial.

**NMX 5.2.1 y 5.2.2: contenido mínimo de los T&C y su aceptación**
- Qué exige: identidad (nombre comercial, razón social, domicilio en México, RFC, teléfono, correo); responsabilidad si el sistema falla; procedimiento de compra; revocación en 5 días hábiles (5.2.1.4); devoluciones, reembolsos y cómo obtener o corregir el CFDI; reclamaciones con horarios y plazos; restricciones de edad; requisitos de registro; seguridad; pago y facturación; importados; reposición y bonificación. Además, un mecanismo para aceptar los T&C **distinto** del consentimiento de datos personales (5.2.2).
- UX: footer, registro, paso de aceptación en el checkout.
- Hallazgo típico: si una sola casilla dice "Acepto T&C y aviso de privacidad", se falla la 5.2.2.
- Fuente: NMX · verificado en texto oficial. **Ojo:** la 5.2.1.4 condiciona la revocación (sin uso, empaque original, comprobante) y excluye bienes que no pueden devolverse por su naturaleza o hechos a la medida "conforme al reglamento". No encontré esa base en el Reglamento de 2019 (ver § 10).

**NMX 5.3.2 a 5.3.4: información de producto, reseñas y tiempo límite**
- Qué exige: en bienes, descripción y especificaciones (y si es nuevo, reparado o usado), GTIN opcional, disponibilidad, total en MXN con cargos, descuentos y su vigencia, garantía, forma, costo, plazo y opciones de entrega, fotos y manuales; en servicios, además, los cargos recurrentes. Un mecanismo de calificaciones y opiniones (5.3.3). Si hay tiempo límite o la sesión expira, avisarlo e informar si la compra se completó (5.3.4).
- UX: PDP, reseñas, carrito con reserva temporal, *timeout* del checkout.
- Hallazgo típico: si la PDP no muestra el costo ni el plazo de envío antes del carrito, se falla la 5.3.2.1 f).
- Fuente: NMX · verificado en texto oficial.

**NMX 5.4.1: perfilado y marketing**
- Qué exige: para perfilar, analizar el comportamiento *online* o hacer publicidad hay que informarlo en el aviso de privacidad, **pedir consentimiento con un mecanismo previo y separado** del aviso, e informar cómo revocarlo.
- UX: banner de cookies y preferencias, *opt-in* de marketing, recomendaciones personalizadas.
- Hallazgo típico: si se rastrea y perfila desde la primera visita sin un mecanismo de consentimiento, se falla la 5.4.1.
- Fuente: NMX · verificado en texto oficial.

**NMX 6.1, 6.2 y 7.1: verificar la intención de compra**
- Qué exige: poder modificar la selección y seguir explorando antes de aceptar. Ver un resumen de producto, entrega, precio y costo de envío antes de aceptar. Poder revisar, aceptar, modificar o cancelar la transacción.
- UX: carrito editable y paso "Revisa tu pedido".
- Hallazgo típico: si el botón "Comprar ahora" cobra sin pantalla de resumen, se fallan la 6.2 y la 7.1.
- Fuente: NMX · verificado en texto oficial.

**NMX 7.2 y 7.3: cuenta, compra como invitado e identidad**
- Qué exige: al transaccionar se ofrece **alguna** de estas opciones: cuenta existente, crear cuenta o comprar sin cuenta. La compra como invitado es opcional, no obligatoria. Hay que proteger las cuentas y permitir restablecer el acceso, usar HTTPS/TLS y desarrollo seguro. Los mecanismos de identidad pueden ser A (anónimo), B (usuario y contraseña, pidiendo solo los datos indispensables) o **C (contraseña dinámica de un solo uso con vigencia)**.
- UX: registro con teléfono y OTP (equivale al tipo C), recuperación de cuenta, datos que pide el registro.
- Hallazgo típico: si el registro pide fecha de nacimiento, CURP u otros datos no indispensables para la compra, se contradice la 7.3 b) y el principio de proporcionalidad (§ 4).
- Fuente: NMX · verificado en texto oficial.

**NMX 7.4: prueba de la transacción (confirmación)**
- Qué exige: número de transacción al autorizarse, detalle y dirección de envío, seguimiento por número o desde la cuenta, medios de ayuda ante errores y el medio por el que llegará el CFDI o comprobante.
- UX: pantalla y correo de confirmación, "Mis pedidos".
- Hallazgo típico: si la confirmación no dice cómo pedir la factura ni muestra el número de pedido, se falla la 7.4.
- Fuente: NMX · verificado en texto oficial.

**NMX 8.1: datos personales y de pago**
- Qué exige: privacidad por defecto como buena práctica (b); dejar que el usuario decida si se guardan sus datos (c); seguridad equivalente a PCI-DSS y, de preferencia, no almacenar la tarjeta (d); suprimir datos financieros innecesarios tras la compra (e); canal para dudas de privacidad (h); autogestión ARCO como buena práctica (i); consentimiento de padres o tutores para datos de menores (l).
- UX: casilla "Guardar tarjeta" desmarcada, centro de privacidad.
- Hallazgo típico: si la tarjeta se guarda por defecto sin preguntar, se falla la 8.1 c).
- Fuente: NMX · verificado en texto oficial.

**NMX 9.1 y 9.2: pago y entrega**
- Qué exige: antes de aceptar se informa costo total con descuentos y cargos, impuestos distintos al IVA, envío, cargos por el medio de pago, frecuencia y condiciones de pago, y cargos por cancelación en servicios. Se muestran los medios de pago, se comunica si el pago fue autorizado o rechazado y hay prevención de fraude. En la entrega: métodos, costos y plazos estimados; responsabilidades por retrasos y **cargos aduanales** (9.2.1); responsabilidades de la paquetería; **rastreo** (9.2.3); instrucciones de descarga para productos digitales (9.2.4).
- UX: checkout (envío express o programado, internacional), pantalla de pago rechazado, rastreo, entrega digital.
- Hallazgo típico: si un producto internacional no advierte posibles impuestos o aranceles al recibir, se falla la 9.2.1.
- Fuente: NMX · verificado en texto oficial.

**NMX 10 y 11: reclamaciones, cancelaciones y devoluciones**
- Qué exige: atención sin costo, domicilio y medios de contacto, resolución conforme a los T&C, y condiciones, plazos, restricciones e instrucciones de devolución y reembolso.
- UX: centro de ayuda, flujo de devolución.
- Hallazgo típico: si el único canal de reclamos es un número con costo, se falla la 10.1.
- Fuente: NMX · verificado en texto oficial.

## 4. Datos personales
**Nueva Ley Federal de Protección de Datos Personales en Posesión de los Particulares**, publicada en el DOF el **20-03-2025** y vigente desde el día siguiente. Abrogó la ley de 2010 y su última reforma es del DOF 14-11-2025. **Autoridad: Secretaría Anticorrupción y Buen Gobierno** (art. 2 fr. XV), en sustitución del INAI, que fue extinguido. Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf

**LFPDPPP 2025, arts. 14 a 16: aviso de privacidad**
- Qué exige: el aviso integral contiene identidad y domicilio del responsable, los datos tratados (marcando los sensibles), las finalidades (distinguiendo las que requieren consentimiento), las opciones para limitar uso o divulgación, el procedimiento ARCO y cómo se avisan los cambios (15). Si los datos se recaban por medios electrónicos, se da el **aviso simplificado** con las fracciones I a IV del art. 15 y un enlace al integral (16 fr. II), a partir de que se recaban los datos.
- UX: pantalla de registro (teléfono), checkout como invitado, formularios de dirección, chat.
- Hallazgo típico: si el registro pide el teléfono sin un aviso simplificado visible ni enlace al integral, se infringe el art. 16.
- Fuente: LFPDPPP 2025 · verificado en texto oficial.

**LFPDPPP 2025, arts. 7, 8, 11 y 12: consentimiento y finalidades**
- Qué exige: el consentimiento tácito vale por regla general, pero los **datos financieros o patrimoniales requieren consentimiento expreso** (art. 7) y los sensibles, expreso **y por escrito** con firma autógrafa, firma electrónica o un mecanismo de autenticación (art. 8). Una finalidad nueva exige un consentimiento nuevo (11); solo se trata lo necesario (12); el consentimiento es revocable.
- UX: solicitud del Préstamo (ingresos, historial), autorización biométrica, *opt-in* de marketing, cuestionarios de perfilamiento progresivo.
- Hallazgo típico: si la evaluación del Préstamo usa datos patrimoniales con solo un "al continuar aceptas", falta el consentimiento expreso del art. 7.
- Fuente: LFPDPPP 2025 · verificado en texto oficial. Si la biometría cuenta como dato sensible: no verificado (§ 10).

**Reglamento LFPDPPP (2011), art. 14: negativa a finalidades secundarias y cookies**
- Qué exige: el aviso debe incluir un mecanismo para negarse a las finalidades no necesarias, como el marketing. Si se usan tecnologías que recaban datos automáticamente (cookies, *beacons*), hay que informarlo al momento del contacto y explicar cómo deshabilitarlas.
- UX: banner de cookies, casilla "No deseo recibir promociones" en el aviso simplificado.
- Hallazgo típico: si no hay forma de rechazar el marketing sin dejar de comprar, se falla el art. 14.
- Fuente: https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LFPDPPP.pdf (aparece como "texto vigente") · verificado en el texto oficial del Reglamento. **No verificado** si sigue aplicando bajo la ley de 2025.

**LFPDPPP 2025, arts. 21 a 34: derechos ARCO**
- Qué exige: derechos de acceso, rectificación, cancelación y oposición; oposición también ante decisiones automatizadas con efectos significativos (26). Hay que designar a una persona o un departamento de datos (29). Plazo: 20 días hábiles para responder y 15 para hacerlo efectivo, ampliables una vez (31). Es **gratuito**, salvo costos de reproducción (34).
- UX: centro de privacidad en la cuenta (descargar datos, eliminar cuenta, oponerse al perfilado).
- Hallazgo típico: si "Eliminar mi cuenta" no existe o exige ir a sucursal sin alternativa, se dificulta el ejercicio ARCO (art. 58 fr. XVII).
- Fuente: LFPDPPP 2025 · verificado en texto oficial.

**LFPDPPP 2025, arts. 18 a 20 y 35 a 36: seguridad, vulneraciones y transferencias**
- Qué exige: medidas de seguridad, aviso inmediato de vulneraciones relevantes y confidencialidad. Toda transferencia comunica el aviso al receptor (35). Hay excepciones sin consentimiento, por ejemplo dentro del mismo grupo o cuando es necesario para el contrato (36).
- UX: compartir los datos del comprador con el vendedor tercero (envío). El art. 76 Bis I de la LFPC exige autorización expresa para pasar datos a proveedores ajenos a la transacción.
- Hallazgo típico: si se comparten los datos del comprador con otros vendedores para publicidad, se arriesgan el art. 76 Bis I de la LFPC y el art. 58 fr. XII de la LFPDPPP.
- Fuente: LFPDPPP 2025 y LFPC · verificado en texto oficial. Sanciones (art. 59): hasta 320,000 UMA, y el doble con datos sensibles.

**Ley para Regular las Sociedades de Información Crediticia, art. 28: consulta a buró**
- Qué exige: consultar el historial crediticio requiere autorización expresa del cliente con firma, autógrafa o electrónica según las reglas de Banxico. El cliente debe conocer la naturaleza de la consulta y que podrá repetirse.
- UX: paso de solicitud del Préstamo Totalplay.
- Hallazgo típico: si se consulta el buró con solo aceptar los T&C generales, se arriesga el art. 28.
- Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/LRSIC.pdf · verificado en texto oficial. Aplica solo si el Préstamo consulta un buró: por confirmar.

## 5. Menores y productos restringidos
- **Código Civil Federal, art. 646:** la mayoría de edad empieza a los 18 años. Esto sirve de base para el *age gate* y para la capacidad de contratar. Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/CCF.pdf · verificado en texto oficial.
- **Ley General de Salud, art. 220:** prohíbe vender o suministrar bebidas alcohólicas a menores, de ninguna forma. UX: verificación de edad en la PDP y el checkout de alcohol, y al entregar. Hallazgo típico: si se vende alcohol sin ninguna verificación de edad, hay riesgo grave. Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf (últimas reformas DOF 15-01-2026) · verificado en texto oficial.
- **LGS, arts. 282 Ter y 282 Quáter (adicionados el 15-01-2026):** prohíben comercializar, vender y anunciar vapeadores y cigarrillos electrónicos por cualquier medio digital. UX: catálogo y moderación de vendedores terceros. Hallazgo típico: si un vendedor publica vapeadores, el marketplace difunde un producto prohibido. · verificado en texto oficial.
- **Ley General para el Control del Tabaco, art. 16 fr. IV y art. 17 fr. I:** prohíben vender tabaco al consumidor final **por internet** y vender a menores. UX: categoría bloqueada. Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/LGCT.pdf · verificado en texto oficial.
- **NMX 5.1.4 y 5.2.1.9; LFPC art. 76 Bis fr. VII:** advertir cuando un contenido no es apto para población vulnerable. Si el giro es solo para adultos, bloquear el acceso o pedir una manifestación de mayoría de edad. **NMX 8.1 l):** consentimiento de padres o tutores para tratar datos de menores. · verificado en texto oficial.
- **Código de Ética de PROFECO en Comercio Electrónico (DOF 26-02-2021), art. 10:** avisos para que los menores no den datos sin autorización y prohibición de incitarlos a comprar. Es de **adhesión voluntaria** y vinculante si se adopta. Fuente: https://www.dof.gob.mx/nota_detalle.php?codigo=5612351&fecha=26/02/2021 · verificado en texto oficial.

## 6. CFDI e IVA de plataformas
**Código Fiscal de la Federación, arts. 29 y 29-A** (última reforma DOF 09-04-2026; https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf)
- Qué exige: quien adquiere bienes **debe solicitar** el CFDI y el emisor debe expedirlo. Una vez timbrado, el emisor entrega el XML y, si se lo piden, la representación impresa (29 fr. V). Datos del receptor: RFC, nombre o razón social, **código postal del domicilio fiscal** y **clave de uso del CFDI** (29-A fr. IV). Sin RFC se usa la clave genérica de "público en general".
- UX: paso "¿Requieres factura?" en el checkout o después de la compra, y datos fiscales guardados en el perfil.
- Hallazgo típico: si el formulario de factura no pide CP fiscal ni régimen, el CFDI 4.0 sale con errores o es rechazado.
- Certeza: verificado en texto oficial.

**SAT (infografía del CFDI 4.0, datos del receptor)**
- Qué exige: el cliente proporciona RFC, nombre completo (tal como aparece en la Constancia de Situación Fiscal, en mayúsculas), CP fiscal, **régimen fiscal** y uso del CFDI, que debe ser compatible con el régimen. El correo es opcional.
- UX: formulario de facturación con validación contra la Constancia de Situación Fiscal y ayuda para elegir régimen y uso.
- Hallazgo típico: si se pide "Dirección completa" en lugar del CP fiscal y del régimen, el formulario no sirve para el CFDI 4.0.
- Fuente: https://www.sat.gob.mx/minisitio/Factura/documentos/Infografia_FacturaElectronica_Datos_Receptor.pdf · verificado en fuente oficial.
- Relacionados: el art. 12 de la LFPC obliga a entregar factura, recibo o comprobante de toda operación, y el art. 6 de su Reglamento permite que sea electrónico si el consumidor lo elige (verificado en texto oficial). NMX 5.2.1.12 y 7.4 e): indicar cómo obtener y corregir el CFDI. Hallazgo típico: si la orden no genera comprobante descargable ni enviado, se incumple el art. 12.

**Ley del IVA, art. 1o.-A Bis y art. 18-J fr. I: plataformas de intermediación**
- Qué exige: una plataforma residente en México que intermedia ventas de terceros debe cumplir el art. 18-J. Debe publicar el IVA **en forma expresa y por separado** del precio ofertado, o publicar el precio con IVA y la leyenda **"IVA incluido"**. El art. 18-J fr. II también regula la retención a vendedores personas físicas.
- UX: precio en tarjetas de listado y en la PDP de productos de vendedores terceros.
- Hallazgo típico: si los precios de terceros no muestran el IVA desglosado ni la leyenda "IVA incluido", hay riesgo fiscal para la plataforma.
- Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf (la Cámara marca su última reforma el 12-11-2021) · verificado en texto oficial. No verifiqué cambios posteriores.

## 7. Dark patterns
**Base mexicana.** Ni la LFPC ni PROFECO definen "patrones oscuros" en una norma. Hay notas de prensa sobre un video y una campaña de PROFECO de 2021 que mencionan escasez falsa, prueba social, urgencia, *confirmshaming* y registro forzado (fuente secundaria: https://www.xataka.com.mx/comercio-electronico/profeco-advierte-patrones-oscuros-que-confunden-a-mexicanos-para-comprar-tiempos-buen-fin-como-detectarlos). Cada patrón se encuadra en artículos vigentes:

| Patrón | Artículos que aplican (verificados) |
|---|---|
| Costos ocultos o *drip pricing* | LFPC 7 Bis, 76 Bis V; Reglamento LFPC 6; NMX 9.1 |
| Complementos preseleccionados o agregados al carrito sin pedirlos | LFPC 10 (2º párr.), 76 Bis VI, 86 Bis; Reglamento LFPC 53 |
| Urgencia o escasez falsa, contadores | LFPC 32, 43 (presunción de existencia), 48; NMX 5.3.4 |
| Precio tachado o descuento ficticio | LFPC 32, 46 (último párr.), 49 |
| Anuncio disfrazado o patrocinado sin etiqueta | LFPC 32; Código de Ética PROFECO art. 9 a) (voluntario) |
| Reseñas falsas o filtradas | LFPC 32; NMX 5.3.3 |
| Consentimiento de marketing preseleccionado o *confirmshaming* | LFPC 76 Bis VI, 17; LFPDPPP 2025 arts. 6, 7 y 11; NMX 5.4.1 b) y 8.1 b) |
| Cancelación difícil (*roach motel*) | LFPC 76 Bis VIII y IX; NMX 5.3.2.2 f) |
| Cobro anticipado o recurrente sin aviso | LFPC 15, 54, 76 Bis VIII |
| Registro forzado | Sin prohibición expresa: la NMX 7.2 a) pide ofrecer "alguna" opción. Riesgo reputacional, no legal claro |

Los **Lineamientos de PROFECO para el Análisis y Verificación de la Información y Publicidad** (DOF 24-07-2012) piden analizar el anuncio completo y que el precio publicitado sea el total final. Si una oferta no indica restricciones, no se puede negar al consumidor. Certeza: **fuente secundaria** (copia .doc en idconline: https://cms.idconline.mx/store/uploads/attachments/DOCUMENT_70980ce1dcbb37d8e26785c43d7891e8.doc), no cotejada con el DOF.

**Referencias internacionales (solo como apoyo; no son ley en México):**
- OCDE (2022), *Dark commercial patterns*, OECD Digital Economy Papers No. 336: https://www.oecd.org/digital/dark-commercial-patterns-44f5e846-en.htm · fuente secundaria (ficha de la OCDE y resúmenes).
- FTC (septiembre de 2022), *Bringing Dark Patterns to Light* (reporte del staff): https://www.ftc.gov/reports/bringing-dark-patterns-light · fuente secundaria (no abrí el reporte; confirmado por resúmenes).

## 8. Contratos y conservación
**LFPC arts. 85 a 90: T&C como contrato de adhesión**
- Qué exige: el contrato debe estar en español, ser legible y usar letra uniforme, sin prestaciones desproporcionadas (85). El registro ante PROFECO es obligatorio solo si una NOM lo exige (86 y 87); si no, es voluntario (88). Son nulas las cláusulas que permiten modificar el contrato unilateralmente, eximen o trasladan la responsabilidad del proveedor, fijan plazos de prescripción menores o someten al consumidor a tribunales extranjeros (90).
- UX: T&C, aviso de cambios a los T&C, letra chica.
- Hallazgo típico: si los T&C dicen "podemos cambiar estas condiciones en cualquier momento sin aviso" o "no respondemos por productos de vendedores", esas cláusulas se tienen por no puestas (art. 90).
- Fuente: LFPC · verificado en texto oficial. NOM-174-SCFI-2007 (información para la prestación de servicios en general) aparece vigente en la SE y podría tocar servicios como la instalación; **no la leí** (https://platiica.economia.gob.mx/normalizacion/wp-content/uploads/sites/2/PDF_Normas_Publicas/174scfi2007.pdf).

**Código de Comercio, arts. 80, 89 Bis, 93 y 49; NOM-151-SCFI-2016**
- Qué exige: el contrato electrónico se perfecciona al recibirse la aceptación (80). El mensaje de datos tiene validez y valor probatorio (89 Bis). Cumple la forma escrita y la firma si es íntegro, accesible y atribuible (93). Los comerciantes conservan contratos y mensajes **al menos 10 años**, íntegros y accesibles (49), según los requisitos de la NOM-151.
- UX: registro de la aceptación de T&C y de los consentimientos (versión, fecha y hora, usuario), firma del Préstamo, correo de confirmación.
- Hallazgo típico: si no se guarda qué versión de los T&C aceptó cada usuario, no hay prueba de la transacción (art. 49 y NMX 7.4).
- Fuente: https://www.diputados.gob.mx/LeyesBiblio/pdf/CCom.pdf (DOF 14-11-2025) · verificado en texto oficial. NOM-151 (DOF 30-03-2017): **no la leí**; fuente secundaria.

## 9. Resumen por pantalla

| Pantalla del funnel | Obligaciones que aplican |
|---|---|
| Home, búsqueda, listados, banners | LFPC 32, 34, 46 a 49, 7 Bis; LIVA 18-J I; Código de Ética 9 a) |
| Registro y login (teléfono + OTP) | LFPDPPP 7, 12, 15 y 16 II; Reglamento 2011 art. 14; NMX 5.2.1.9, 5.2.1.10, 5.2.2, 7.2 y 7.3 c); CCF 646; Reglamento LFPC 60 |
| PDP (incl. internacional, reacondicionado y digital) | LFPC 7, 7 Bis, 32 a 34, 38 a 40, 43, 77; NMX 5.3.2, 5.3.3, 9.2.4; LIVA 18-J I; LGS 220 y 282 Quáter; LGCT 16 IV |
| Carrito | LFPC 7 Bis, 10, 86 Bis; Reglamento LFPC 53; NMX 5.3.4, 6.1 y 6.2 |
| Checkout: envío (express o programado) | LFPC 7 Bis, 15, 42, 53 IV; Reglamento LFPC 6; NMX 9.1 c) y 9.2.1 |
| Checkout: pago con tarjeta | LFPC 76 Bis II y V; NMX 8.1 c) y d), 9.1.1, 9.1.2 y 9.1.5 |
| Checkout: Préstamo Totalplay | LFPC 66 y 7 Bis; Reglamento LFPC 6 (CAT); LFPDPPP 7 y 8; LRSIC 28; (LFPC 5 si es entidad financiera) |
| Confirmación y correo | LFPC 12 y 55; NMX 7.4; CCom 49 y 80 |
| Facturación | CFF 29 y 29-A; SAT CFDI 4.0; LFPC 12; NMX 5.2.1.12 |
| Mis pedidos y rastreo | LFPC 42; NMX 7.4 c) y 9.2.3 |
| Devoluciones, garantías y reembolsos | LFPC 53 II y III, 56, 77 a 79, 92 y 93; NMX 5.2.1.4, 5.2.1.6 y 11 |
| Suscripciones o membresías digitales | LFPC 76 Bis VIII y IX, 54; NMX 5.3.2.2 e) y f) |
| Aviso de privacidad, cookies y centro de privacidad | LFPDPPP 14 a 16 y 21 a 34; Reglamento 2011 art. 14; NMX 5.4.1 y 8.1 |
| Marketing (correo, SMS, WhatsApp, push) | LFPC 16 a 18 Bis y 76 Bis VI; Reglamento LFPC 60 y 61; LFPDPPP 7 y 11 |
| T&C, footer, contacto y ayuda | LFPC 76 Bis III, 85 y 90; NMX 4.4, 5.2.1 y 10; Código de Ética 6 y 7 |

## 10. Lo que NO pude verificar
1. Si el **Reglamento LFPDPPP de 2011** sigue aplicando bajo la ley de 2025. La Cámara lo lista como vigente y no encontré un reglamento nuevo ni un transitorio que lo resuelva.
2. Si los **datos biométricos** usados para autorizar el Préstamo son "sensibles" bajo la ley de 2025: no están en su lista, que es enunciativa. Tampoco revisé lineamientos nuevos sobre avisos de privacidad.
3. **Quién otorga el Préstamo Totalplay.** Si es una entidad financiera supervisada, aplica la exclusión del art. 5 de la LFPC y entran la LTOSF y CONDUSEF, que no investigué.
4. La base reglamentaria de las **excepciones a la revocación** de la NMX 5.2.1.4 (bienes no retornables o hechos a la medida, productos digitales): no la encontré en el Reglamento LFPC de 2019.
5. Los **Lineamientos de publicidad de PROFECO (2012):** solo los leí en una copia no oficial; no confirmé que sigan vigentes.
6. El estado legislativo de las **iniciativas** (art. 32 Bis sobre historial de precios; precio final o *drip pricing*): no son ley.
7. La aplicación del **capítulo de ventas a distancia** (arts. 51 a 56 LFPC) al e-commerce es interpretación, apoyada en la NMX.
8. Hasta dónde es **exigible la NMX-COE-001** (voluntaria según la LICal, pero "se guiará" según el art. 76 Bis 1 de la LFPC): requiere criterio jurídico.
9. **NOM-151-SCFI-2016** y **NOM-174-SCFI-2007:** no leí su texto completo.
10. **RMF 2026:** reglas del CFDI global y plazos para que el cliente pida factura después de la compra. Tampoco verifiqué quién factura cada parte en un marketplace (vendedor tercero o plataforma).
11. **LIVA:** si hubo reformas posteriores a 2021 que cambien el art. 18-J.
12. No investigué: accesibilidad digital, leyes estatales (horarios de venta de alcohol), la nueva Ley en Materia de Telecomunicaciones y Radiodifusión (DOF 16-07-2025) para servicios telco vendidos en el portal, ni el Distintivo Digital PROFECO.
13. Si existe un **criterio oficial de PROFECO** sobre patrones oscuros; solo encontré prensa. Tampoco abrí directamente el reporte de la FTC.
