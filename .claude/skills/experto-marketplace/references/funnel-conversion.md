# Funnel de conversión y métricas — marketplace en México

Archivo de referencia de la skill "experto en marketplace (e-commerce) en México".
Corte de la investigación: 14-oct-2026. Contexto de uso: portal web de Marketplace de Totalplay
(multi-vendedor, registro con teléfono + código, Préstamo Totalplay para clientes, T-Premia).

**Marcas de confianza:** `[V]` verificado en la fuente primaria · `[S]` fuente secundaria (nota de
prensa, resumen de terceros, dato de proveedor) · `[NV]` no verificado: no citar como cifra.

**Regla de uso:** toda recomendación debe decir qué etapa del funnel mueve, qué métrica, con qué
evento de GA4 se mide y en qué fuente se apoya. Si no hay fuente, se dice que es hipótesis.

## 1. Mapa rápido del funnel

| # | Etapa | Evento(s) GA4 | Métrica principal |
|---|-------|---------------|-------------------|
| 1 | Adquisición | `session_start` (automático), `view_promotion`, `select_promotion`, UTM | Sesiones por fuente/medio, CAC por canal |
| 2 | Búsqueda / navegación | `search`, `view_item_list`, `select_item` | Búsqueda → clic, CTR de listas |
| 3 | Ficha de producto | `view_item`, `add_to_wishlist` | Tasa vista → carrito |
| 4 | Carrito | `add_to_cart`, `remove_from_cart`, `view_cart` | Abandono de carrito |
| 5 | Registro / login | `sign_up`, `login` (parámetro `method`) | Completitud de registro |
| 6 | Checkout | `begin_checkout`, `add_shipping_info` (`shipping_tier`) | Abandono de checkout por paso |
| 7 | Pago | `add_payment_info` (`payment_type`) | Pago → compra; mezcla de métodos |
| 8 | Confirmación | `purchase` (`transaction_id`, `value`, `currency`, `items`) | Tasa de conversión, ticket promedio |
| 9 | Post-compra | `refund` + eventos propios (seguimiento, entrega) | Tasa de devolución, contactos "¿dónde está mi pedido?" |
| 10 | Recompra | `purchase` repetido, exploración de cohortes | Tasa de recompra, retención por cohorte, LTV |

Las definiciones de cada evento son las de Google `[V]` (G1, G2). Eventos marcados "propios" no
existen en la lista recomendada: hay que crearlos como eventos personalizados y documentarlos.

## 2. Etapas en detalle

### 2.1 Adquisición
- **Objetivo:** traer tráfico con intención a un costo que el margen soporte; en Hot Sale y Buen Fin,
  captar no clientes Totalplay.
- **Abandono típico:** landing que no corresponde al anuncio; carga lenta (Contentsquare: el contenido
  lento hizo que 53% saliera tras ver una sola página, datos 2024 `[V]`, C1); pedir registro antes
  de mostrar precio.
- **Palancas:** landing de campaña con precio final y envío visibles; navegación sin cuenta; promos
  instrumentadas con `view_promotion`/`select_promotion` para saber qué creatividad vende.
- **Métrica:** sesiones y conversión por fuente/medio; CAC **pagado** separado del mezclado (A1).
- **Dato México:** las redes sociales superan a los buscadores como fuente de información de compra
  (#1 redes, #2 sitios multicategoría, #4 buscadores); la publicidad dentro de la plataforma influye en
  64% de los compradores (T2B) — AMVO 2026 `[V]` (M1).

### 2.2 Búsqueda y navegación
- **Objetivo:** que el visitante encuentre lo que busca en pocos pasos.
- **Abandono típico:** "no encontré el producto" es la razón #3 para abandonar un sitio en México; el
  grupo "problemas con la página web y navegación" suma 57% (pesos netos) — AMVO 2026 `[V]` (M1).
- **Palancas:** buscador tolerante a errores y sinónimos; filtros por categoría, precio y vendedor;
  nunca una página de cero resultados sin alternativa; precio final en la lista.
- **Métrica:** % de sesiones con búsqueda; `search` → `select_item`; búsquedas sin resultados.
- **GA4:** `search` (`search_term`), `view_item_list` (`item_list_id`, `item_list_name`),
  `select_item`. "Búsqueda sin resultados" = evento propio.
- **Cuidado:** el `search_term` puede traer teléfonos o correos; Google prohíbe enviar PII a
  Analytics y pide limpiarla de búsquedas y formularios `[V]` (G6).

### 2.3 Ficha de producto
- **Objetivo:** resolver dudas y dar confianza en el producto **y en el vendedor**.
- **Abandono típico:** falta de información. En México, "falta de visibilidad de información y
  consulta" agrupa 75% de los abandonos (pesos netos). Los 5 atributos más valorados de una página:
  descripción del producto, reseñas de otros compradores, seguimiento del pedido, detalles de envío y
  ofertas del momento — AMVO 2026 `[V]` (M1).
- **Palancas:** descripción completa; reseñas reales; vendedor visible con su reputación; costo y
  fecha estimada de envío en la ficha; política de devolución a un clic.
- **Métrica:** tasa vista → carrito (usuarios con `add_to_cart` / usuarios con `view_item`).
- **GA4:** `view_item`, `add_to_wishlist`.

### 2.4 Carrito
- **Objetivo:** que el total no sorprenda.
- **Abandono típico:** costos extra (envío, impuestos, cargos) son la razón #1 tanto en EE.UU.
  (Baymard, 40% `[V]`, B1) como en México ("el costo del envío fue muy caro", AMVO 2026 `[V]`, M1).
  Ojo: 42% de los compradores de EE.UU. abandonó un carrito "solo mirando" (B1): no todo abandono es
  recuperable, y por eso Baymard calcula las demás razones excluyendo a ese grupo.
- **Palancas:** total con envío desde el carrito; en multi-vendedor, agrupar por vendedor y mostrar el
  envío de cada uno; guardar el carrito también para invitados.
- **Métrica:** abandono de carrito = 1 − (compras / carritos creados).
- **GA4:** `add_to_cart`, `remove_from_cart`, `view_cart`.

### 2.5 Registro y login (punto crítico en Totalplay)
- **Objetivo:** identificar al usuario sin perderlo.
- **Abandono típico:** 18% de los compradores de EE.UU. abandonó porque el sitio exigía crear cuenta
  (Baymard `[V]`, B1). Profeco incluyó "obligar a registrarse antes de comprar" entre las acciones
  forzadas de su alerta sobre patrones oscuros (nota de Xataka, nov-2023 `[S]`, P1).
- **Palancas:** no pedir teléfono + código para navegar ni para ver precios; pedir la identificación
  donde aporta valor (checkout, o para ver si el usuario puede pagar con Préstamo Totalplay); explicar
  para qué es el código; reenvío y error claros. Regla del proyecto: Préstamo Totalplay solo se muestra
  a cliente identificado y elegible.
- **Métrica:** completitud de registro (`sign_up` / inicios de registro); abandono en el paso del código.
- **GA4:** `sign_up` y `login` con `method` (p. ej. `telefono_otp`). "Inicio de registro", "código
  enviado" y "código validado" = eventos propios. El número de teléfono **nunca** va a GA4 (G6).

### 2.6 Checkout
- **Objetivo:** pocos pasos, sin errores, con la entrega que el usuario necesita.
- **Abandono típico (Baymard, EE.UU. `[V]`, B1):** entrega lenta 20%; checkout largo o complicado
  17%; errores del sitio 17%; no poder ver el total por adelantado 12%. En México: "los tiempos de
  entrega no se acomodaron a mis necesidades" es la razón #5 (AMVO 2026 `[V]`, M1).
- **Palancas:** un checkout puede tener 12–14 elementos de formulario (7–8 campos), contra 23.48 del
  promedio en EE.UU. (Baymard `[V]`, B1); autocompletar dirección; ofrecer lugares de entrega: 90%
  recibe en domicilio, 21% recoge en tienda, 20% en la oficina (AMVO 2026 `[V]`, M1).
- **Métrica:** abandono de checkout = 1 − (`purchase` / `begin_checkout`); abandono por paso.
- **GA4:** `begin_checkout`, `add_shipping_info` (`shipping_tier`); informe "Checkout journey".

### 2.7 Pago
- **Objetivo:** que el método que el usuario quiere esté y funcione.
- **Abandono típico:** desconfianza con los datos de tarjeta 19%, tarjeta declinada 10%, pocos métodos
  9% (Baymard `[V]`, B1). En México, "no me sentí seguro al comprar en la página" es la razón #2 y
  "no aceptaron el método de pago que quise usar" la #4 (AMVO 2026 `[V]`, M1).
- **Métodos que usan los mexicanos en línea (AMVO 2026, base 911 `[V]`, M1):** débito 69%, crédito
  54%, efectivo en cadenas (OXXO, Paynet) 23%, transferencia 20%, tarjeta departamental 16%, efectivo
  contra entrega 14%, monedero de regalo 11%, puntos/cashback 9%, compra a plazo sin tarjeta (Kueski,
  Mercado Crédito…) 9%, tarjeta contra entrega 7%, vales 5%. Promedio: 2.3 métodos por persona.
- **Palancas:** Préstamo Totalplay como método diferenciador para clientes elegibles (equivale a la
  categoría "compra a plazo sin tarjeta"); señales de seguridad cerca del botón de pago; si el pago se
  rechaza, ofrecer otro método sin perder el carrito.
- **Métrica:** `add_payment_info` → `purchase`; tasa de aprobación (dato de la pasarela, no de GA4);
  conversión por `payment_type`.

### 2.8 Confirmación · 2.9 Post-compra · 2.10 Recompra
- **Confirmación:** certeza inmediata de qué se compró y qué sigue; métrica: conversión, ticket
  promedio, un solo `purchase` por `transaction_id`.
- **Post-compra y recompra:** detalle, datos y métricas en `retencion.md` (seguimiento, devoluciones,
  carrito abandonado, T-Premia, cohortes).

## 3. Cómo armar el embudo en GA4 (aún no instalado)

1. **Implementar los eventos recomendados con sus parámetros.** En e-commerce, `value` necesita
   `currency` (MXN); `items` con `item_id` o `item_name`; `transaction_id` en `purchase` y `refund`
   `[V]` (G1). Marcar `purchase` como evento clave (key event).
2. **Informes predefinidos (Monetización):** "Purchase journey" = `session_start` → `view_item` →
   `add_to_cart` → `begin_checkout` → `purchase`; "Checkout journey" = `begin_checkout` →
   `add_shipping_info` → `add_payment_info` → `purchase`. Ambos son embudos cerrados y no editables;
   para variantes se usa una exploración `[V]` (G3, G4).
3. **Exploración de embudo:** hasta 10 pasos; abierto (se entra en cualquier paso) o cerrado (solo
   desde el primero); pasos definidos por eventos o dimensiones, no por métricas; desglose por una
   dimensión (p. ej. dispositivo); tiempo transcurrido entre pasos; "siguiente acción" para ver adónde
   se va la gente; vista de tendencia; hasta 4 segmentos para comparar `[V]` (G2).
4. **Segmentos útiles para Totalplay:** cliente Totalplay vs. no cliente (propiedad de usuario propia,
   sin PII); campaña (UTM de Hot Sale / Buen Fin); dispositivo; método de pago; vendedor. Medir una
   línea base antes de rediseñar (recomendación de método, no dato).

## 4. Definiciones operativas de métricas

| Métrica | Fórmula operativa | En GA4 | Fuente |
|---------|-------------------|--------|--------|
| Tasa de conversión (sesión) | Sesiones con compra / sesiones | "Session key event rate" | G5 `[V]` |
| Tasa de conversión (usuario) | Usuarios que compran / usuarios | "User key event rate" | G5 `[V]` |
| Abandono de carrito | 1 − compras / carritos creados | Derivar de `add_to_cart` y `purchase` (misma unidad) | B1 `[V]` |
| Abandono de checkout | 1 − `purchase` / `begin_checkout` | "Checkout journey" muestra abandono por paso | G4 `[V]` |
| Ticket promedio (AOV) | Ingreso por compras / número de compras | "Average purchase revenue" (descuenta reembolsos) | G5 `[V]` |
| ARPU / ARPPU | Ingreso / usuarios activos; ingreso / usuarios que compraron | "ARPU", "ARPPU" | G5 `[V]` |
| Compradores nuevos | Usuarios con su primera compra en el periodo | "First time purchasers" | G5 `[V]` |
| Tasa de recompra | Clientes con ≥ 2 compras / clientes con ≥ 1 compra (mismo periodo) | Cohortes con inclusión y retorno = "Any transaction" | G7 `[V]` (fórmula: convención, sin fuente oficial única) |
| Retención por cohorte | % de la cohorte que vuelve a cumplir el criterio en el periodo N | Exploración de cohortes: estándar, rodante o acumulada | G7 `[V]` |
| CAC | Costo total de adquisición (incl. descuentos, créditos, comisiones) / clientes nuevos | Fuera de GA4 (costo de medios) | A1 `[V]` |
| LTV | Valor presente de la **utilidad neta** futura por cliente; preferir LTV histórico a 12 y 24 meses | GA4 "LTV" = ingreso, no utilidad: no confundir | A1, G5 `[V]` |
| Tasa de devolución | Pedidos (o monto) reembolsados / pedidos (o monto) vendidos | "Refund amount" con `refund` | G5 `[V]` |

Notas: (1) el CAC "mezclado" incluye usuarios orgánicos y esconde si lo pagado es rentable: reportar
CAC pagado por canal (A1). (2) Un LTV calculado sobre ingreso o margen bruto justifica más gasto de
adquisición del que realmente aguanta el negocio (A1). (3) La relación LTV:CAC "3 a 1" que circula en
blogs es una regla empírica `[NV]`: no usarla como benchmark sin fuente.

## 5. Benchmarks públicos (internacionales; usar como orden de magnitud)

- **Abandono de carrito (Baymard, lista actualizada 22-sep-2025 `[V]`, B1):** promedio documentado
  70.22%, calculado sobre 50 estudios de 2006 a 2025. La página abierta no publica muestra ni fecha del
  sondeo de razones.
- **Razones de abandono en el checkout (Baymard, compradores de EE.UU., sin contar "solo mirando"):**
  costos extra 40% · entrega lenta 20% · desconfianza con la tarjeta 19% · cuenta obligatoria 18% ·
  checkout largo 17% · errores 17% · política de devolución 13% · total no visible 12% · tarjeta
  declinada 10% · pocos métodos de pago 9% `[V]` (B1). Las cifras cambian cada año: en 2024 notas de
  prensa reportaban 48% para costos extra con otra base `[S]`.
- **Potencial de mejora:** Baymard estima +35.26% de conversión para un sitio grande promedio con
  mejor diseño de checkout (estimación, no resultado medido) `[V]` (B1).
- **Tasa de conversión:** Dynamic Yield publica 2.68% como promedio global de los últimos 12 meses;
  por industria, retail multimarca 2.86%, bienes de consumo 2.32%, hogar y muebles 1.22% (consultado
  oct-2026; base de clientes del proveedor, sin tamaño de muestra) `[S]` (D1). Los blogs citan rangos de
  1.6% a 3.5% según la fuente: no usar un número único sin decir de dónde sale.
- **Tendencia:** Contentsquare (2025, datos 2024, 90 mil millones de sesiones en 6,000 sitios): la
  conversión cayó 6.1% interanual, el costo por visita subió 9% y 40% de las visitas tuvo frustración
  `[V]` (C1).
- **Advertencia:** la referencia que vale es la línea base propia en GA4. Los benchmarks sirven para
  dimensionar, no para fijar metas.

## 6. Datos del mercado mexicano

**AMVO, Estudio de Venta Online 2026 (datos 2025), versión pública `[V]` (M1).** Panel online
Netquest; 1,132 encuestas (1,048 compradores digitales); internautas de 18 años o más que compraron en
los últimos 12 meses; representatividad nacional, confianza 95%. El PDF dice "levantamiento: febrero
2025", probable errata, ya que describe compras de 2025.

| Indicador | Dato |
|-----------|------|
| Valor del e-commerce retail 2025 (GMV, incluye 1P y 3P) | $941 mil millones MXN, +19.2% anual (CAGR 2021–2025: +21.7%) |
| Peso en ventas minoristas | 17.7%; México en 8º lugar mundial |
| Compradores digitales | 77.2 millones (estimación AMVO con base en ENDUTIH) |
| Crecimiento por tipo de jugador | Pure players +23.7% · Brick & click +14.9% |
| Tipo de sitio donde compraron (12 meses) | Pure players y cross border 86% · Brick & click 59% · Last milers 29% · Redes sociales 21%; promedio 5 tipos de sitio |
| Omnicanalidad | 71% compró en internet y en tienda física |
| Seguridad percibida | 81% se siente algo o muy seguro comprando en línea |
| Satisfacción | 80% algo o muy satisfecho (T2B) |
| Abandono | En promedio 4 razones por compra interrumpida; top 5: envío caro, no se sintió seguro, no encontró el producto, no aceptaron su método de pago, tiempos de entrega |
| Comparación de precios (base compradores de productos, 836) | 79% usa comparadores; 54% detecta variaciones de precio antes de campañas; 48% usa alertas de precio |
| Incentivos para comprar en los próximos 12 meses | Promociones 84% · beneficios financieros (MSI, bonificaciones) 71% · exclusividad y recompensa (incluye programas de lealtad) 63% |

El peso de los marketplaces frente al sitio oficial ("atributos de elección marketplace vs. sitio
oficial") está solo en la versión para afiliados `[NV]`.

**INEGI, ENDUTIH 2025 (publicado 16-jun-2026) `[V]` (M2):** 104.9 millones de usuarios de internet,
86.1% de la población de 6 años o más; 97.3% se conecta con smartphone; 37.3% de los usuarios reportó
comprar por internet (uso e higiene personal, que incluye belleza, ropa y accesorios, 78.7%; hogar
50.6%; transporte por plataforma 38.2%).
Las cifras de AMVO e INEGI no se suman ni se comparan directamente: cambian la población (18+ vs. 6+),
la pregunta y el método.

**Temporadas:**
- **Hot Sale 2025 (AMVO):** $42,725 millones MXN, +23.5% a +23.7% según la nota; 19.2 millones de
  órdenes; ticket promedio $1,100; tarjetas ≈45% de las transacciones `[S]` (M3). Los resultados de
  Hot Sale 2026 (25-may a 2-jun-2026) no se encontraron publicados `[NV]`.
- **Buen Fin 2025 (13–17 nov):** ventas totales $219.2 mil millones (Secretaría de Economía); canal
  digital $45.9 mil millones, 21% del total, +31% anual (AMVO); ticket promedio $780 general y $1,063
  en línea (ABM) `[S]` (M4).

**Lectura para Totalplay:** el comprador mexicano abandona sobre todo por costo de envío, desconfianza
y falta de información; usa débito más que crédito; y valora la financiación (71%). Eso pone al
Préstamo Totalplay y a la transparencia del total como palancas de conversión con respaldo de datos.

## 7. Fuentes

- **G1** Google, GA4 Recommended events (referencia para desarrolladores), consultado oct-2026 — https://developers.google.com/analytics/devguides/collection/ga4/reference/events
- **G2** Google, [GA4] Funnel exploration — https://support.google.com/analytics/answer/9327974
- **G3** Google, [GA4] Purchase journey report — https://support.google.com/analytics/answer/13128171
- **G4** Google, [GA4] Checkout journey report — https://support.google.com/analytics/answer/14000977
- **G5** Google, [GA4] Dimensions and metrics — https://support.google.com/analytics/answer/9143382
- **G6** Google, Best practices to avoid sending PII — https://support.google.com/analytics/answer/6366371
- **G7** Google, [GA4] Cohort exploration — https://support.google.com/analytics/answer/9670133
- **A1** Jordan, Hariharan, Chen y Kasireddy, "16 Startup Metrics", a16z, 21-ago-2015 — https://a16z.com/16-startup-metrics/
- **B1** Baymard Institute, Cart Abandonment Rate Statistics, actualizado 22-sep-2025 — https://baymard.com/lists/cart-abandonment-rate
- **C1** Contentsquare, 2025 Digital Experience Benchmarks (nota de prensa, 28-ene-2025) — https://contentsquare.com/press/2025-digital-experience-benchmarks/
- **D1** Dynamic Yield, Conversion rate benchmarks (consultado oct-2026) — https://marketing.dynamicyield.com/benchmarks/conversion-rate/
- **M1** AMVO, Estudio de Venta Online 2026, versión pública (PDF, mar-2026; copia en images.produ.com) — https://images.produ.com/wp-content/uploads/2026/03/12132700/AMVO_Estudio-de-Venta-Online-2026-Prensa-1_compressed.pdf · nota complementaria: https://marketing4ecommerce.mx/estudio-de-venta-online-2026-amvo-mexico/
- **M2** INEGI, ENDUTIH 2025, Reporte de resultados, 16-jun-2026 — https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/endutih/ENDUTIH_25_RR.pdf
- **M3** DPL News, "Hot Sale 2025 creció a doble dígito…", 8-jul-2025 — https://dplnews.com/?p=280800
- **M4** El CEO, "El Buen Fin 2025 supera los 219,200 millones…", 14-dic-2025 — https://elceo.com/negocios/el-buen-fin-2025-supera-los-219200-millones-de-pesos-en-ventas-y-rebasa-su-meta-oficial/
- **P1** Xataka México, alerta de Profeco sobre patrones oscuros, 19-nov-2023 — https://www.xataka.com.mx/comercio-electronico/profeco-advierte-patrones-oscuros-que-confunden-a-mexicanos-para-comprar-tiempos-buen-fin-como-detectarlos
