# Mecanismos de retención — marketplace + telco + crédito + lealtad

Archivo de referencia de la skill "experto en marketplace (e-commerce) en México". Corte: 14-oct-2026.
Marcas: `[V]` verificado en fuente primaria · `[S]` secundaria, nota de prensa o dato de proveedor ·
`[NV]` no verificado: no citar como cifra.

**Ventaja de partida de Totalplay:** ~5 millones de cuentas con identidad, domicilio y relación de
cobro ya establecidos, un crédito propio (Préstamo Totalplay) y un programa de lealtad (T-Premia).
Retener en el marketplace es, sobre todo, no desperdiciar esa relación. El reto opuesto son los no
clientes captados en Hot Sale o Buen Fin: sin un segundo motivo para volver, se pierden.

**Sobre el dato más citado:** "subir la retención 5% aumenta la utilidad entre 25% y 95%" se atribuye
a Frederick Reichheld (Bain), pero no se encontró la fuente primaria en esta investigación `[NV]`.
No usarlo como argumento; argumentar con la línea base propia (cohortes en GA4).

---

## 0. Cómo se mide la retención

- **Tasa de recompra:** clientes con 2 o más compras / clientes con al menos 1, en el mismo periodo.
- **Retención por cohorte:** en GA4, exploración de cohortes con inclusión "Any transaction" y retorno
  "Any transaction"; granularidad semanal o mensual; cálculo estándar, rodante o acumulado `[V]` (G1).
- **Tiempo entre compras** y **LTV a 12 y 24 meses** sobre utilidad, no sobre ingreso `[V]` (A1).
- Separar siempre: clientes Totalplay vs. no clientes; adquiridos en campaña vs. orgánicos.

---

## 1. Confirmación de pedido

- **Qué es:** la pantalla y el correo/SMS que dicen qué se compró, a quién (qué vendedor), cuánto se
  pagó, cuándo llega y qué sigue.
- **Cuándo aplica a Totalplay:** siempre; en multi-vendedor, aclarar que un pedido puede llegar en
  varios envíos. Si se pagó con Préstamo Totalplay, mostrar el plan de pagos completo.
- **Métrica:** contactos de soporte en las primeras 24 h por pedido; `purchase` duplicados.
- **Fuente:** Baymard considera la confirmación una parte descuidada del checkout; hay usuarios que
  esperan en la página hasta recibir el correo `[S]` (B2).

## 2. Seguimiento del pedido y avisos de envío y entrega

- **Qué es:** estado del pedido con fecha estimada, paquetería, número de guía enlazado, historial de
  envío y contenido del paquete, y avisos proactivos en cada cambio.
- **Cuándo aplica a Totalplay:** crítico en multi-vendedor, donde cada vendedor envía distinto. El
  seguimiento debe vivir dentro de Totalplay y no mandar al usuario al sitio de la paquetería sin
  contexto.
- **Métrica:** % de pedidos entregados a tiempo; contactos "¿dónde está mi pedido?" por cada 100
  pedidos; visitas a la página de seguimiento (evento propio `view_order_tracking`).
- **Datos:**
  - El seguimiento del pedido es la función de autoservicio más importante para 50% de los
    usuarios; 67% de los sitios evaluados no da de forma consistente los seis datos clave (fecha
    estimada, barra de estado, paquetería, guía enlazada, historial, contenido) — Baymard `[V]` (B1).
  - En México el seguimiento del pedido es el 3er atributo más valorado de una tienda en línea. Lo
    que más molesta de la entrega: que llegue dañada (45%), que no se cumpla el tiempo prometido
    (38%) o que llegue incompleta (33%) — AMVO 2026 `[V]` (M1).

## 3. Devoluciones y cambios fáciles

- **Qué es:** política visible antes de comprar, inicio de la devolución en autoservicio, opción de
  devolución física o en punto de entrega, y reembolso rápido.
- **Cuándo aplica a Totalplay:** en marketplace la política la pone cada vendedor; la plataforma debe
  fijar un mínimo común y mostrarlo igual en todas las fichas. Es una palanca de **conversión** (antes
  de comprar) y de **recompra** (después).
- **Métrica:** tasa de devolución por categoría y por vendedor; tiempo hasta el reembolso; recompra a
  90 días de quienes devolvieron vs. quienes no.
- **Datos:**
  - 22% de los compradores digitales mexicanos ha devuelto algo y 14% ha hecho un cambio; motivos de
    devolución: problema del producto (daño, mala calidad, error en la orden) 71%, cambio de decisión
    55%; categorías más devueltas: moda 28%, refacciones 12%, juguetes 9% — AMVO 2026 `[V]` (M1).
  - AMVO identifica la posibilidad de devolver un producto físicamente como el principal puente de
    confianza para quienes aún no compran en línea `[V]` (M1).
  - 13% de los compradores de EE.UU. abandonó una compra por una política de devolución
    insatisfactoria — Baymard `[V]` (B3).
  - EE.UU. 2025: 71% dice que una mala experiencia de devolución lo hace menos propenso a volver
    (67% en 2024); 82% considera las devoluciones gratis un factor importante — NRF y Happy Returns,
    oct-2025 `[S]` (N1). El dato de Narvar (2018) de que 96% volvería a comprar tras una devolución
    fácil es antiguo y llega por fuentes secundarias `[S]`.
- **Obligación en México:** informar condiciones de cancelación, devolución, cambio y reembolso
  (NMX-COE-001-SCFI-2018, num. 11) `[V]` (L3).

## 4. Recuperación de carrito abandonado (con consentimiento)

- **Qué es:** recordatorio por correo, SMS o push a quien dejó productos en el carrito.
- **Cuándo aplica a Totalplay:** solo con un contacto conocido **y** consentimiento para mensajes
  comerciales. Un cliente Totalplay tiene teléfono registrado, pero eso no equivale a permiso para
  hacerle marketing: el consentimiento debe ser libre, específico e informado, y otra finalidad exige
  pedirlo de nuevo (LFPDPPP 2025 `[S]`, L2). No se envía publicidad a quien pidió no recibirla o está
  en el REPEP (LFPC art. 18 Bis `[V]`, L1).
- **Métrica:** tasa de recuperación (compras atribuidas / carritos con mensaje); ingreso por
  destinatario; bajas y quejas por cada mil envíos.
- **Datos (proveedor, mercado de EE.UU.):** Klaviyo 2026, más de 110 mil clientes: clic de 6.0% en
  correo y 10.3% en SMS; ingreso por destinatario de USD 6.77 (correo) y 4.48 (SMS). Sugiere una
  secuencia de 3 mensajes: correo a las 2–4 h, SMS a las 24 h y cierre a las 48 h `[S]` (K1).
- **Cuidado:** Klaviyo pone un descuento en el segundo mensaje; si se hace siempre, se enseña al
  comprador a abandonar para recibir descuento (inferencia, no dato). En México el motivo #1 de
  abandono es el costo de envío (M1): el recordatorio debe resolver eso, no solo insistir.

## 5. "Comprar de nuevo" y reposición

- **Qué es:** acceso a un clic desde el historial a lo ya comprado; recordatorio de reposición en
  consumibles (tinta, filtros, alimento de mascota, artículos de higiene).
- **Cuándo aplica a Totalplay:** en categorías de recompra natural. Según INEGI, "artículos de uso e
  higiene personal" es lo más comprado en línea en México (78.7% de quienes compran), aunque la
  categoría también incluye belleza, ropa y accesorios `[V]` (I1).
- **Métrica:** % de pedidos que vienen de "comprar de nuevo"; tiempo entre compras; recompra por
  categoría.
- **GA4:** `select_item` con `item_list_name = "comprar_de_nuevo"`; cohortes.

## 6. Lista de deseos y alertas de precio

- **Qué es:** guardar productos para después y recibir aviso si bajan de precio o vuelven a stock.
- **Cuándo aplica a Totalplay:** muy útil antes de Hot Sale y Buen Fin; es la "inversión" del modelo
  Hook (ver `diseno-comportamiento.md`).
- **Métrica:** % de usuarios con lista; conversión de artículos guardados; aperturas de alertas.
- **GA4:** `add_to_wishlist` `[V]` (G2).
- **Dato:** 48% de los compradores mexicanos usa alertas de precio y 54% detecta variaciones de precio
  antes de las campañas — AMVO 2026 `[V]` (M1). Si la tienda no ofrece la alerta, el comprador la busca
  en otro lado.

## 7. Programa de lealtad (T-Premia) integrado sin fricción

- **Qué es:** acumular y canjear puntos en el mismo flujo de compra, sin registros ni pasos aparte.
- **Cuándo aplica a Totalplay:** (a) mostrar en la ficha cuántos puntos da el producto; (b) aceptar
  puntos como medio de pago o descuento en el checkout; (c) mostrar el avance hacia la siguiente
  recompensa; (d) avisar con tiempo, y con verdad, cuando los puntos van a vencer.
- **Métrica:** % de compras con acumulación; % con canje; recompra de miembros activos vs. no miembros
  (comparar con cuidado: quien se afilia ya era más leal, y eso sesga la comparación).
- **Datos:**
  - 9% de los compradores mexicanos ha pagado en línea con puntos, recompensas o cashback; 63% dice
    que "exclusividad y recompensa" (incluye programas de lealtad) lo invitaría a comprar en los
    próximos 12 meses — AMVO 2026 `[V]` (M1).
  - AMVO: inventario unificado y "beneficios transferibles" entre canales ya son el estándar mínimo
    para el comprador omnicanal (71% lo es) `[V]` (M1). T-Premia debería valer igual en app, web y
    tienda.
  - Un avance inicial en la tarjeta de lealtad subió el canje de 19% a 34% (Nunes y Drèze, 2006); los
    clientes compran más seguido conforme se acercan a la recompensa (Kivetz, Urminsky y Zheng, 2006)
    `[S]` (ver fuentes en `diseno-comportamiento.md`).
  - Los miembros de programas pagados fueron 60% más propensos a gastar más en la marca, contra 30% en
    programas gratuitos — encuesta McKinsey 2020, correlación y no causalidad `[S]` (C1).

## 8. Préstamo Totalplay como palanca de recompra (con límites)

- **Qué es:** el crédito propio como método de pago para clientes elegibles, autorizado con biometría
  desde la app.
- **Cuándo aplica a Totalplay:** es un diferenciador real: 9% de los compradores en línea ya usa
  "compra a plazo sin tarjeta" y 71% dice que los beneficios financieros (MSI, bonificaciones) lo
  invitarían a comprar — AMVO 2026 `[V]` (M1). Solo para cliente identificado y elegible (regla del
  proyecto).
- **Métrica:** % de compras con Préstamo; recompra de usuarios de Préstamo; **mora y cancelaciones**
  (si la recompra sube pero la mora también, no es retención sana).
- **Límite:** mostrar siempre el costo total del crédito junto a la mensualidad (LFPC art. 76 Bis fr.
  V `[V]`, L1); nada de urgencia ni recompensas variables para empujar el crédito. Hay una iniciativa
  (mayo-2026) para prohibir diseños engañosos en servicios financieros `[S]` (L5).

## 9. Personalización y recomendaciones

- **Qué es:** recomendaciones basadas en lo que el usuario vio o compró, y en lo que compran otros
  parecidos.
- **Cuándo aplica a Totalplay:** en la home, la ficha ("también compraron") y el correo post-compra
  (accesorios del producto comprado). Explicar por qué se recomienda algo y no usar datos del servicio
  de telecomunicaciones sin consentimiento para esa finalidad (L2).
- **Métrica:** CTR de recomendaciones (`select_item` por `item_list_name`); % del ingreso que pasa por
  recomendaciones; recompra.
- **Datos:** 71% de los consumidores espera interacciones personalizadas y 76% se frustra si no las
  recibe; las empresas que crecen más rápido obtienen 40% más ingreso de la personalización — McKinsey
  2021 `[S]` (C2). El "10–15% de aumento de ingreso" que circula en blogs no se pudo confirmar `[NV]`.
  En México, 20% de quienes usan IA al comprar busca recomendaciones personalizadas (AMVO 2026, base
  341 `[V]`, M1).

## 10. Notificaciones push, correo y SMS: frecuencia y consentimiento

- **Qué es:** mensajes transaccionales (pedido, envío, entrega) y comerciales (ofertas, reposición).
- **Cuándo aplica a Totalplay:** separar los dos tipos. Los transaccionales no necesitan permiso de
  marketing y generan confianza; los comerciales necesitan consentimiento y una baja fácil. Pedir
  permiso de push en contexto, después de un momento de valor (por ejemplo, tras comprar: "¿te aviso
  cuando salga tu pedido?"), y no en la primera visita (lectura del modelo de Fogg; pedirlo en cada
  visita es "nagging", ver `diseno-comportamiento.md`).
- **Métrica:** tasa de aceptación del permiso; bajas y quejas por envío; conversión por mensaje;
  usuarios que vuelven sin mensaje (para no atribuir de más).
- **Marco:** LFPC art. 76 Bis fr. VI (respetar la decisión de no recibir avisos comerciales) y art.
  18 Bis (REPEP) `[V]` (L1); el Senado aprobó en oct-2026 una reforma contra comunicaciones comerciales
  insistentes, pendiente en Diputados `[S]` (L4).
- **Frecuencia:** no se encontró un benchmark público fiable de frecuencia óptima `[NV]`. Definirla con
  pruebas propias, midiendo bajas y quejas junto con ventas.

## 11. Reseñas post-compra

- **Qué es:** pedir la reseña cuando el producto ya llegó y se usó, y publicarla tal cual (incluidas
  las negativas).
- **Cuándo aplica a Totalplay:** alimenta la confianza en vendedores nuevos del marketplace.
- **Métrica:** % de pedidos con reseña; calificación promedio por vendedor; conversión de fichas con
  y sin reseñas.
- **Dato:** escribir reseñas es la acción post-compra más frecuente en México (31%), aunque va a la
  baja; las reseñas son el 2º atributo más valorado de una tienda — AMVO 2026 `[V]` (M1).

---

## 12. Resumen: mecanismo → métrica → evento

| Mecanismo | Métrica clave | Evento GA4 / dato |
|-----------|---------------|-------------------|
| Confirmación | Contactos de soporte en 24 h | `purchase` + soporte |
| Seguimiento | Contactos "¿dónde está mi pedido?" / 100 pedidos | Propio: `view_order_tracking` |
| Devoluciones | Tasa de devolución; recompra a 90 días | `refund` |
| Carrito abandonado | Tasa de recuperación; bajas | `add_to_cart` sin `purchase` + plataforma de mensajería |
| Comprar de nuevo | % de pedidos de recompra | `select_item` (`item_list_name`) |
| Lista de deseos | Conversión de guardados | `add_to_wishlist` |
| T-Premia | % de compras con canje | Propio: `points_earned`, `points_redeemed` |
| Préstamo Totalplay | Recompra y mora | `add_payment_info` (`payment_type`) + datos de crédito |
| Recomendaciones | CTR e ingreso por recomendación | `view_item_list` / `select_item` |
| Notificaciones | Aceptación del permiso; bajas | Propio: `notification_opt_in` |
| Reseñas | % de pedidos con reseña | Propio: `review_submitted` |

**Retención que no vale:** suscripciones difíciles de cancelar, puntos que vencen sin aviso, mensajes
a quien no dio permiso o agregar servicios Totalplay al carrito sin que el usuario los pida. Suben una
métrica de corto plazo y chocan con la LFPC (arts. 10, 18 Bis y 76 Bis) y con la prueba ética de
`diseno-comportamiento.md`.

---

## 13. Fuentes

- **G1** Google, [GA4] Cohort exploration — https://support.google.com/analytics/answer/9670133
- **G2** Google, GA4 Recommended events — https://developers.google.com/analytics/devguides/collection/ga4/reference/events
- **A1** a16z, "16 Startup Metrics", 2015 — https://a16z.com/16-startup-metrics/
- **B1** Baymard, "Integrate tracking info…", actualizado 5-may-2026 — https://baymard.com/research-articles/integrate-tracking-info
- **B2** Baymard, ejemplos de páginas de confirmación (resumen vía búsqueda) — https://baymard.com/ecommerce-design-examples/101-receipt
- **B3** Baymard, Cart Abandonment Rate Statistics, 22-sep-2025 — https://baymard.com/lists/cart-abandonment-rate
- **M1** AMVO, Estudio de Venta Online 2026, versión pública — https://images.produ.com/wp-content/uploads/2026/03/12132700/AMVO_Estudio-de-Venta-Online-2026-Prensa-1_compressed.pdf
- **I1** INEGI, ENDUTIH 2025, 16-jun-2026 — https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/endutih/ENDUTIH_25_RR.pdf
- **N1** NRF y Happy Returns, "Consumers expected to return nearly $850 billion in merchandise in 2025", 15-oct-2025 — https://nrf.com/media-center/press-releases/consumers-expected-to-return-nearly-850-billion-in-merchandise-in-2025
- **K1** Klaviyo, Abandoned cart benchmarks, 2-oct-2026 — https://www.klaviyo.com/marketing-resources/abandoned-cart-benchmarks
- **C1** McKinsey, "Coping with the big switch: How paid loyalty programs can help bring consumers back to your brand", 2020 — https://www.mckinsey.com/business-functions/marketing-and-sales/our-insights/coping-with-the-big-switch-how-paid-loyalty-programs-can-help-bring-consumers-back-to-your-brand
- **C2** McKinsey, "The value of getting personalization right—or wrong—is multiplying", nov-2021 — https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/the-value-of-getting-personalization-right-or-wrong-is-multiplying
- **L1** Ley Federal de Protección al Consumidor, texto vigente (últ. reforma DOF 12-12-2025) — https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPC.pdf
- **L2** Nueva LFPDPPP (DOF 20-mar-2025), resumen: https://www.garrigues.com/es_ES/noticia/mexico-nueva-ley-federal-proteccion-datos-personales-posesion-particulares-introduce
- **L3** NMX-COE-001-SCFI-2018, Comercio electrónico (Secretaría de Economía)
- **L4** Publimetro, reforma a los arts. 18 Bis y 127 LFPC aprobada en el Senado, 8-oct-2026 — https://www.publimetro.com.mx/nacional/2026/10/08/te-llaman-a-cada-rato-para-venderte-algo-senado-aprueba-multas/
- **L5** Crónica, iniciativa sobre diseños engañosos en servicios financieros, 6-may-2026 — https://www.cronica.com.mx/nacional/2026/05/06/monreal-victima-de-los-cobros-oscuros-o-dark-patterns-presenta-iniciativa/
