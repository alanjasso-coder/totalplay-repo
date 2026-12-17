# Auditoría experta · acceso y compra en producción (17 dic 2026)

Recorrido real de totalplayshop.mx para que un product designer parta de aquí para rediseñar el
login, el registro y la compra que depende de ellos. Sustituye a las auditorías anteriores donde el
sitio cambió (ver «Qué cambió desde noviembre»).

- **Qué se recorrió:** login desde el header, compra con login (invitado → producto → carrito →
  checkout hasta la pantalla de pago), registro hasta el formulario, Mi cuenta.
- **Dónde:** escritorio (1440 × 900) y celular (390 × 844, agente de iPhone), en un Chrome limpio sin
  sesión previa.
- **Perfil:** cliente Totalplay con **una** cuenta, 9 tarjetas guardadas. Alan escribió su celular y
  los códigos de WhatsApp; nada más se escribió con sus datos.
- **Qué NO se hizo:** pagar, guardar tarjetas, capturar RFC, cambiar direcciones ni crear cuentas.
  Los carritos quedaron vacíos y la sesión cerrada.
- **Capturas:** 42, con nombre, dirección, cuenta, teléfono y tarjetas difuminados, en
  [`capturas-auditoria-2026-12-17/`](./capturas-auditoria-2026-12-17/) y en el FigJam
  [«Auditoría experta · acceso y compra en producción · 17 dic 2026»](https://www.figma.com/board/eH03dJnjau0Jwc2WFo0AfA),
  con cada pantalla en orden y sus notas encima. El nombre de cada captura empieza por su flujo: F1 login, F2 compra,
  F3 registro, F4 celular. El tablero también está en el FigJam «Scratchpad del sprint», zona 30
  ([«30 · Auditoria Login/registro/checkout Dic 26»](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint?node-id=1058-16957)).
- **Formato:** fichas de la skill `experto-marketplace`. Se omite «Instrucción para la IA de TI»
  porque esto es insumo de rediseño, no entrega a TI: se escribe cuando se apruebe el rediseño.

## Rutas reales

**Login desde el header:** Home → «Ingresa» → `/auth/phone?next=/` (celular) → `/auth/verify`
(código de 4 dígitos por WhatsApp) → `/auth/accounts` («¡Hola de nuevo!», elegir cuenta) → home con
sesión. **Ya no pide contraseña.**

**Compra con login:** ficha de producto como invitado → «Agregar al carrito» → `/auth/phone?next=<ficha>`
→ código → cuenta → regresa a la ficha **y agrega el producto solo** → «Ver mis carritos»
(`/carritos`, un carrito por vendedor) → «Ir a carrito» (`/carrito?vendedor=…`) → «Proceder al pago»
→ `/checkout/directo` (una sola página: envío, aduana si es internacional, método de pago, cupón y
resumen).

**Registro:** «Crea una cuenta» → `/auth/register` → un solo formulario (celular, correo, nombre,
apellido paterno, apellido materno) → no se envió (no hay número nuevo).

## Qué cambió desde noviembre

| Antes (auditorías de oct–nov) | Hoy (17 dic) |
|---|---|
| Login: celular → código → cuenta → **contraseña** | Celular → código → cuenta. **Sin contraseña**; «Inicio de sesión y seguridad» ya no tiene nada que configurar. |
| Registro en escritorio: celular primero, luego datos | **Un solo formulario** de 5 campos en escritorio y celular, sin contraseña. |
| Tras registrarse se perdía el producto | Tras el login **regresa a la ficha y agrega el producto**. (El registro no se pudo probar.) |
| La dirección se capturaba 3 veces | El checkout ya trae la dirección del contrato, pero **la tarjeta vuelve a pedir la dirección del banco** (sigue siendo la 2.ª o 3.ª vez). |
| Se pedía elegir cuenta en cada inicio | **Sigue igual**, aun con una sola cuenta. Dirección pidió preselección en octubre. |
| Préstamo Totalplay como método | En el checkout aparece **«Préstamo Banco Azteca»**; Préstamo Totalplay no aparece. |

## Hallazgos (ordenados por cercanía a la compra)

### 🔴 Impide comprar

**LOGIN-ALL-01 · El límite de códigos se alcanza con uso normal**
- **Flujo y paso:** login · código. **Perfil:** cualquiera. **Tipo:** Problema del flujo.
- **Qué pasa:** en el tercer acceso del día (2 en escritorio y 1 en celular, en ~1 h) la pantalla del
  código abrió con «Alcanzaste el límite de 3 envíos. Puedes usar el último código recibido si aún
  está vigente o intentar más tarde.» No dice si se envió un código nuevo, cuánto dura el último ni
  cuánto esperar. No hay otro canal.
- **Certeza:** Visto el mensaje (F4-06). Inferido el bloqueo: si el último código ya caducó, la
  persona no puede entrar ni comprar hasta «más tarde».
- **Fundamento:** mostrar a qué número se envió, reenviar y ofrecer otro canal (NN/g «Passwordless
  Accounts», 2023). Heurística 9: el error debe decir cómo salir.
- **Impacto en negocio:** acceso → checkout. Login completado / login iniciado. Sin dato propio.
- **Propuesta:** límite por ventana de tiempo visible («Podrás pedir otro código a las 14:35»),
  vigencia del código visible, canal alternativo (SMS o correo) y no contar como envío lo que no se
  envió.
- **Criterio de aceptación:** dado quien llegó al límite, cuando abre la pantalla del código,
  entonces ve si se envió un código, cuánto le queda de vigencia y a qué hora puede pedir otro. Nunca
  queda sin ninguna salida.
- **Cómo medirlo:** evento propio de «límite de envíos alcanzado» y login completado tras él.
- **Riesgo o conflicto:** el límite protege de abuso (costo de WhatsApp, fraude): la cifra la decide
  TI/DSI.
- **Evidencia:** F4-06.

### 🟡 Genera fricción (prioridad alta)

**COMPRA-INV-02 · Los toques de invitado se acumulan: entra con el doble de unidades**
- **Flujo y paso:** compra · agregar al carrito sin sesión. **Perfil:** visitante. **Tipo:** Problema
  del flujo.
- **Qué pasa:** «Agregar al carrito» como invitado manda al login. Se tocó dos veces (una antes de
  abandonar el login, otra después). Al entrar: «Se agregaron 2 unidades al carrito» con el selector
  en 1, y el carrito quedó en $18,691.24 en lugar de $9,345.62.
- **Certeza:** Visto (F2-05, F2-07). Una sola vez en celular agregó 1 unidad, correcto.
- **Fundamento:** prevención de errores (heurística 5). El carrito debe reflejar la intención, no la
  suma de intentos (Baymard, persistencia y fusión del carrito, 2026).
- **Impacto en negocio:** carrito → checkout. Riesgo de compra doble, devoluciones y quejas.
- **Propuesta:** guardar una sola intención pendiente por producto (la última), con su cantidad.
- **Criterio de aceptación:** dado un invitado que toca «Agregar» N veces antes de entrar, cuando
  entra, entonces el carrito tiene la cantidad del selector, no N veces.
- **Riesgo o conflicto:** es falla funcional, no de diseño: va a TI.
- **Evidencia:** F2-05, F2-07.

**CHK-TP-03 · Las tarjetas guardadas no sirven sin volver a llenar 15 campos**
- **Flujo y paso:** checkout · método de pago. **Perfil:** cliente con tarjetas guardadas. **Tipo:**
  Fricción.
- **Qué pasa:** las 9 tarjetas guardadas dicen «Actualiza tus datos», 4 están vencidas y ninguna viene
  preseleccionada. Elegir una abre «Actualizar datos de la tarjeta»: vencimiento, CVV, nombre,
  apellidos, teléfono, correo y «Dirección registrada en tu banco» (calle, número, CP, colonia,
  municipio, ciudad, estado y país). El texto «Consultando datos de la tarjeta…» queda visible.
- **Certeza:** Visto (F2-08, F2-10).
- **Fundamento:** WCAG 2.2 3.3.7 Entrada redundante (A): no volver a pedir lo ya dado en el proceso.
  Baymard Accounts 2026: el 81 % guarda su tarjeta donde compra seguido. La desconfianza con la
  tarjeta es la causa 3 de abandono en EE. UU. (19 %, Baymard 2025) y «no me sentí seguro», la 2 en
  México (AMVO 2026).
- **Impacto en negocio:** pago. Conversión del checkout y recompra.
- **Propuesta:** tarjeta predeterminada preseleccionada; pedir solo el CVV; dirección de facturación
  igual a la de envío por defecto; vencidas aparte con «Actualizar vencimiento».
- **Criterio de aceptación:** dado un cliente con una tarjeta vigente guardada, cuando llega al
  checkout, entonces ya está elegida y solo escribe el CVV. Nunca se le pide de nuevo una dirección
  que ya está en el pedido.
- **Cómo medirlo:** `add_payment_info` con tarjeta guardada vs nueva; tiempo en el paso.
- **Riesgo o conflicto:** puede que la pasarela exija datos del titular (antifraude): validar con TI
  qué es obligatorio y cuándo.
- **Evidencia:** F2-08, F2-10, F4-12.

**LOGIN-TP-04 · Elegir cuenta: obligatorio aun con una sola, y no parece seleccionable** (Alan: «poco
intuitivo»)
- **Flujo y paso:** login · selección de cuenta. **Perfil:** cliente Totalplay (1 cuenta).
  **Tipo:** Narrativa.
- **Qué pasa:** con una sola cuenta igual hay que tocarla. La tarjeta no tiene círculo, palomita ni
  señal de que se toca; «Continuar» está deshabilitado y casi no cambia al habilitarse (contraste 1.5
  vs 1.93). Seleccionada solo gana un borde azul. El texto dice «Cuentas asociadas» en plural, el
  botón de carga dice «Cambiando cuenta…» (no está cambiando, está entrando) y ofrece «Cerrar sesión»
  antes de haber entrado. Muestra «Paquete» con el nombre interno del plan.
- **Certeza:** Visto (F1-09, F1-10, F1-11, F4-07).
- **Fundamento:** no exigir elegir contrato si la compra no depende de él; datos reconocibles;
  selector como grupo de opciones accesible (WCAG 4.1.2, A). Dirección sugirió en octubre que la
  cuenta viniera preseleccionada.
- **Impacto en negocio:** acceso. Login completado / iniciado.
- **Propuesta:** una cuenta → entrar directo y confirmar «Entraste como cliente Totalplay · [alias]».
  Varias → tarjetas tipo radio con estado evidente, la última usada preseleccionada (decisión de
  negocio) y «Entrar».
- **Criterio de aceptación:** dado un cliente con una cuenta, cuando confirma el código, entonces
  entra sin esta pantalla. Dado uno con varias, la seleccionada se distingue sin depender solo del
  color.
- **Riesgo o conflicto:** con varias cuentas, preseleccionar mal manda el pedido al contrato
  equivocado.
- **Evidencia:** F1-09 a F1-11, F4-07.

**LOGIN-ALL-05 · El acceso queda solo con un código por WhatsApp**
- **Flujo y paso:** login. **Perfil:** cualquiera. **Tipo:** Problema del flujo (seguridad).
- **Qué pasa:** se entra con celular + código de 4 dígitos. Ya no hay contraseña y «Inicio de sesión y
  seguridad» solo muestra nombre, correo y celular enmascarados, sin nada que activar.
- **Certeza:** Visto (F1-06 a F1-12, F1-14).
- **Fundamento:** NIST SP 800-63B-4 (2025) clasifica la autenticación por red telefónica como
  «restricted» y pide una alternativa. Regla del proyecto: no depender solo de OTP (riesgo de fraude
  señalado por Seguridad de la Información, gap N-01). La cuenta tiene tarjetas y crédito asociados.
- **Impacto en negocio:** riesgo de robo de cuenta (SIM swapping) con métodos de pago y préstamo.
- **Propuesta:** mantener el código como entrada rápida y sumar passkey opcional y avisos de nuevo
  acceso; segundo factor antes de acciones de dinero (Préstamo, tarjeta nueva).
- **Riesgo o conflicto:** decisión de DSI y negocio; TI construye un flujo nuevo con Auth0 para web y
  super app.
- **Evidencia:** F1-14.

**COMPRA-INV-06 · Como invitado, «Agregar al carrito» manda al login sin decir por qué**
- **Flujo y paso:** ficha de producto · agregar sin sesión; ícono del carrito. **Perfil:** visitante.
  **Tipo:** Narrativa.
- **Qué pasa:** el botón y el carrito llevan a la misma pantalla genérica «Inicia sesión», sin
  producto ni motivo. El header del invitado no tiene ícono de carrito (escritorio y celular).
- **Certeza:** Visto (F2-01 a F2-03, F4-04, F4-05).
- **Fundamento:** la cuenta obligatoria es causa medida de abandono: 18 % (Baymard 2025, EE. UU.).
  NN/g «Login Walls», 2014.
- **Impacto en negocio:** ficha → carrito (`add_to_cart`).
- **Propuesta:** acceso en contexto (modal en escritorio, hoja inferior en celular) sobre la ficha:
  «Para agregar [producto] a tu carrito, entra con tu celular», con la miniatura del producto.
- **Riesgo o conflicto:** «No hay compra sin cuenta» es regla de negocio. Un carrito de invitado que
  pida la cuenta al pagar sería lo recomendable: decisión de negocio.
- **Evidencia:** F2-02, F2-03, F4-05.

### 🟡 Genera fricción

**LOGIN-ALL-07 · Un número incompleto recarga la página y borra lo escrito**
- **Qué pasa:** con el campo vacío aparece el globo nativo del navegador («Completa este campo»). Con
  un número incompleto la página se recarga (`?error=telefono`), borra lo escrito y muestra «Escribe
  un número de 10 dígitos válido, con lada.»
- **Certeza:** Visto (F1-03, F1-04, F4-03).
- **Fundamento:** nunca borrar lo que el usuario escribió; validar en línea con el error junto al
  campo (Baymard 2026; NN/g 2019; WCAG 3.3.1 y 3.3.3).
- **Propuesta:** validar al salir del campo, conservar lo escrito, formato automático «55 1234 5678».
- **Evidencia:** F1-03, F1-04, F4-03.

**LOGIN-ALL-08 · El texto de «Inicia sesión» habla solo a clientes Totalplay**
- **Qué pasa:** «Ingresa el número de celular asociado a tu cuenta de Totalplay. Si no eres cliente
  aún, crea una cuenta.» Quien ya se registró en el Shop sin ser cliente Telco no se ve reflejado.
  El campo no tiene etiqueta visible (solo el ejemplo «55 1234 5678») y la pantalla no dice que el
  código llegará por WhatsApp.
- **Certeza:** Visto (F1-02). **Tipo:** Narrativa.
- **Fundamento:** heurística 2 (lenguaje del usuario). Narrativa: ¿sabe la persona si el sistema la
  reconoce?
- **Propuesta:** «Entra con tu celular. Si ya compraste aquí o eres cliente Totalplay, te
  reconocemos.» Un solo campo y el sistema decide si es login o registro.
- **Evidencia:** F1-02, F4-02.

**LOGIN-ALL-09 · Pantalla del código: sin corregir número ni saber cuántos intentos quedan**
- **Qué pasa:** solo «Regresar» (no «Cambiar número»); muestra 2 dígitos del celular; un error borra
  las 4 casillas; no dice cuántos intentos quedan. El diseño cambia de tarjeta centrada a dos columnas
  respecto a la pantalla anterior. **Bien:** se envía solo al 4.º dígito y la 1.ª casilla tiene
  `autocomplete="one-time-code"`.
- **Certeza:** Visto (F1-06 a F1-08). Pegar el código no se probó.
- **Fundamento:** NN/g 2023 (corregir el número, reenviar, canal); WCAG 3.3.8 Autenticación accesible
  (AA): pegar debe llenar todas las casillas.
- **Propuesta:** «Enviamos el código al 55 •••• ••78 · Cambiar»; conservar el diseño de la pantalla
  anterior; error que no borre y diga intentos restantes.
- **Evidencia:** F1-06 a F1-08, F4-06.

**ACC-ALL-10 · El botón principal parece deshabilitado siempre**
- **Qué pasa:** «Continuar», «Agregar al carrito» y «Proceder al pago» usan texto blanco sobre azul
  claro (#78C5E1): contraste **1.93:1**. Deshabilitado mide 1.5:1. A simple vista no se distingue
  activo de inactivo.
- **Certeza:** Visto y medido en la captura (F1-02, F1-09, F1-10).
- **Fundamento:** WCAG 1.4.3 Contraste mínimo (AA): 4.5:1 para texto.
- **Propuesta:** primario con contraste ≥ 4.5:1 y estado deshabilitado claramente distinto. Es de
  la librería (Shop — Components): coordinar con Beto y la UX de Totalplay.
- **Evidencia:** F1-02, F1-09, F2-01.

**COMPRA-TP-11 · Confirmación de «agregado» débil, sobre todo en celular**
- **Qué pasa:** tras el login regresa a la ficha y agrega el producto (bien). La confirmación es un
  texto pequeño en la caja de compra; en celular la ficha regresa arriba y el aviso queda fuera de
  la vista. El número del carrito cuenta carritos, no unidades (decía 1 con 2 unidades).
- **Certeza:** Visto (F2-05, F4-08, F4-09).
- **Fundamento:** WCAG 4.1.3 Mensajes de estado (AA); heurística 1.
- **Propuesta:** aviso visible («Agregaste [producto] · Ver carrito») al volver del login y contador
  de unidades.
- **Evidencia:** F2-04, F2-05, F4-08.

**COMPRA-TP-12 · Tres clics de la ficha al checkout por la página «Mis carritos»**
- **Qué pasa:** «Ver mis carritos» → tarjeta por vendedor → «Ir a carrito» → «Proceder al pago». Cada
  vendedor es un carrito y un checkout aparte.
- **Certeza:** Visto (F2-06, F2-07, F4-10, F4-11).
- **Fundamento:** carrito multivendedor agrupado por vendedor en una sola vista (estándares, §7).
- **Propuesta:** un carrito con grupos por vendedor; con un solo vendedor, saltar «Mis carritos».
- **Riesgo o conflicto:** si el pago tiene que ser por vendedor, decirlo; decisión de TI/negocio.
- **Evidencia:** F2-06, F4-10.

**CHK-TP-13 · Cambiar la dirección en el checkout cambia la predeterminada sin preguntar**
- **Qué pasa:** «Cambiar» abre un selector con «Se guardará como dirección predeterminada de tu
  cuenta». Hay dos fuentes de dirección con formatos distintos (contrato en la pantalla de cuenta,
  Shop en el checkout) y enlaces técnicos visibles: «Volver a cargar direcciones», «Volver a cargar
  métodos».
- **Certeza:** Visto (F1-09, F2-08, F2-09).
- **Fundamento:** heurística 3 (control y libertad) y 5 (prevención de errores); 3.3.7.
- **Propuesta:** cambiar solo para este pedido, con casilla opcional «Usar como predeterminada»; una
  sola fuente de dirección; reintento automático en lugar de enlaces.
- **Evidencia:** F2-08, F2-09.

**CHK-ALL-14 · Préstamo Banco Azteca aparece para cualquiera**
- **Qué pasa:** «Préstamo Banco Azteca · Sólo clientes BAZ con préstamo activo» se puede elegir sin
  serlo; al elegirlo: «El pago se confirmará con Banco Azteca antes de completar tu pedido». No
  aparece Préstamo Totalplay, aunque Mi cuenta sí ofrece «Mi Préstamo Totalplay» (F4-13).
- **Certeza:** Visto (F2-11).
- **Fundamento:** regla del proyecto para Préstamo Totalplay (M-06: solo a clientes identificados y
  elegibles); el mismo riesgo aplica: el rechazo llega al final.
- **Propuesta:** mostrarlo solo a elegibles o validar la elegibilidad al elegirlo, antes de seguir.
- **Riesgo o conflicto:** ¿quién decidió BAZ y qué pasó con Préstamo Totalplay? Cruza con el
  discovery de crédito.
- **Evidencia:** F2-11.

**CHK-ALL-15 · Checkout en celular: el total y «Continuar» al final de 2,475 px**
- **Qué pasa:** en celular el resumen y el botón quedan después de 9 tarjetas. No hay resumen ni botón
  fijo.
- **Certeza:** Visto (F4-12).
- **Fundamento:** no ver el total es causa medida de abandono: 12 % (Baymard 2025).
- **Propuesta:** total y botón fijos abajo, tarjetas colapsadas («Otra tarjeta»).
- **Evidencia:** F4-12.

**REG-NUEVO-16 · Registro: apellido materno obligatorio y celular sin etiqueta**
- **Qué pasa:** 5 campos obligatorios en una pantalla. El apellido materno es obligatorio (deja fuera
  a quien tiene uno). El celular no tiene etiqueta visible (solo el ejemplo). La validación es el
  globo nativo del navegador. No explica para qué se pide el celular ni el correo.
- **Certeza:** Visto (F3-01 a F3-03). Lo que sigue tras «Continuar» no se probó.
- **Fundamento:** WCAG 3.3.2 (A); Baymard 2025: más del 70 % no quiere dar su teléfono y el 49 % de
  los sitios no explica por qué lo pide.
- **Propuesta:** apellido materno opcional; etiquetas visibles; «Te enviaremos el código y los avisos
  de tu pedido»; pedir solo celular y nombre al principio y el resto cuando haga falta.
- **Evidencia:** F3-01 a F3-03.

**CUENTA-TP-17 · La misma tarjeta de cuenta se ve distinta en el login y en Mi cuenta**
- **Qué pasa:** en el login: Dirección / Paquete / Cuenta, sin preselección. En Mi cuenta › «Cambiar
  cuenta» (modal): No. de cuenta + «Actual» / Dirección / **Mi plan**, preseleccionada. El nombre se
  enmascara en el header y en Mi cuenta, pero el número de cuenta y la dirección se ven completos, y
  el checkout muestra el nombre completo.
- **Certeza:** Visto (F1-09, F1-13, F1-15, F2-08). **Tipo:** Inconsistencia.
- **Fundamento:** heurística 4; confidencialidad de datos personales (LFPC art. 76 Bis fr. I, validar
  con el área jurídica).
- **Propuesta:** un solo componente de cuenta con alias, calle parcial y últimos 4 dígitos; regla de
  enmascarado única.
- **Evidencia:** F1-09, F1-13, F1-15.

### 🟢 Cosmético

- **LOGIN-ALL-18:** dos logos en el acceso (Totalplay Shop en la barra y Totalplay al centro) y una
  barra sin búsqueda ni carrito: la persona «sale» del Shop. (F1-02)
- **CHK-INT-19:** el producto internacional pide RFC o CURP en «Despacho de aduana» con su propio
  botón «Guardar documento». El resumen «Para continuar, completa:» con enlaces a lo pendiente es un
  buen patrón y vale la pena conservarlo. (F2-08)
- **ACC-ALL-20:** el checkout no tiene región `<main>` (lectores de pantalla). (código del checkout)

## Áreas de oportunidad para el rediseño

1. **Acceso en contexto:** pedir la sesión sobre la ficha o el carrito, con el producto a la vista y
   el motivo dicho; volver al mismo punto con un aviso claro.
2. **Un campo, el sistema decide:** celular → código → «te reconocimos como…». Una cuenta: entrar
   directo. Varias: radio con la última usada.
3. **Código robusto:** cambiar número, pegar, intentos y límites claros, otro canal.
4. **Seguridad sin fricción:** passkey opcional y segundo factor solo antes de dinero (DSI).
5. **Una sola dirección:** fuente única, CP primero, facturación = envío por defecto.
6. **Pago guardado que funcione:** predeterminada preseleccionada, solo CVV, vencidas aparte.
7. **Checkout móvil:** resumen y botón fijos, lo pendiente como checklist (ya existe en el lateral).
8. **Sistema visual:** primario con contraste, estados claros, errores en línea.
9. **Narrativa de identidad:** «Entraste como…» y un enmascarado consistente.

## Lo que no es de diseño (para TI)

- COMPRA-INV-02: intentos de invitado que se suman al carrito.
- LOGIN-ALL-01: límite de 3 envíos alcanzado con uso normal; mensaje sin salida.
- «Consultando datos de la tarjeta…» que se queda visible; enlaces «Volver a cargar…».
- Analítica: no hay eventos de login ni registro para medir esto (ver `dudas-abiertas-login-registro.md`).

## Qué falta validar

- **Registro completo:** no hay número nuevo. Hace falta un número de prueba de TI (pedirlo a Jorge).
  Mientras, las capturas de registro de noviembre están en el FigJam «Scratchpad del sprint»
  (`xdXZPedLkF2EelrSyUwPVK`, registro móvil 232:10072, desktop 246:10244), con su fecha.
- **Cliente con varias cuentas** y **persona registrada sin contrato** (no Telco).
- **Restablecer acceso:** ya no hay contraseña; falta saber qué pasa si se pierde el celular.
- Pegar el código, lector de pantalla y teclado.
- El acceso dice «Al continuar, aceptas las Condiciones de uso y el aviso de privacidad». Validar con
  el área jurídica si basta como consentimiento cuando ese mismo paso crea la cuenta.
