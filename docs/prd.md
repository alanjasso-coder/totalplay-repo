# Product Requirements Document (PRD)

<!-- Fuente de verdad sobre qué construimos y por qué.
     Actualizar este archivo cuando cambie el alcance, las funcionalidades o el usuario objetivo.
     Si algo se mueve a "fuera de alcance", no borrar: mover a la sección correspondiente. -->

---

> **EN PAUSA (2026-10-05).** Este PRD es de **Web Commerce**, que dejó de ser la prioridad: el foco
> es implementar el rediseño de la app (ver [roadmap.md](./roadmap.md) y
> [gaps-rediseno.md](./gaps-rediseno.md)). Se conserva sin cambios de alcance. La fecha de "finales
> de octubre" que aparece abajo **ya no rige**. Sus preguntas abiertas (M-06, M-07, M-10, C-02,
> catálogo) siguen vigentes como gaps del rediseño.

## Resumen ejecutivo

Totalplay Shop es la tienda web (web commerce) de Totalplay, abierta tanto a clientes Totalplay
como a público general, construida como parte del ecosistema digital omnicanal de la compañía
(app + web) descrito en [business.md](./business.md). El objetivo del MVP es lanzar antes de
finales de octubre una experiencia funcional y segura para el Buen Fin que cubra: descubrimiento
de productos, autenticación segura (Passkeys/FIDO2), carrito unificado multi-seller y checkout con
tarjeta; para clientes Totalplay elegibles, también debe habilitar el pago con **Préstamo
Totalplay** mediante autorización biométrica en la app.

Este documento cubre el producto **Web Commerce (Totalplay Shop)**. El rediseño de la app móvil
de Totalplay es un proyecto paralelo que comparte sistema de diseño, marca y objetivos de negocio
(ver [business.md](./business.md)); la web se integra con la app únicamente en los puntos de
autenticación cruzada y autorización biométrica de Préstamo Totalplay descritos aquí.

---

## Problema que resuelve

Totalplay concentra hoy sus canales digitales en una app móvil de uso exclusivo para clientes
registrados. El Marketplace dentro de la app existe pero tiene adopción moderada, y no hay ningún
canal digital abierto a público no cliente. Esto deja fuera a un segmento grande de usuarios
potenciales (no clientes, o clientes que no tienen la app instalada) que no pueden comprar en el
ecosistema Totalplay, y limita el Marketplace a un canal secundario dentro de una experiencia
pensada para gestión de servicios, no para compra.

Web Commerce resuelve esto abriendo un canal de venta público, indexable y optimizado para
adquisición, que además permite a los clientes Totalplay aprovechar un medio de pago exclusivo
(Préstamo Totalplay) que hoy no está disponible fuera de la app.

El research del rediseño de app (ver [business.md](./business.md#diagnóstico-de-negocio-research-ago-oct-2025))
confirma la oportunidad: la app tiene 48.24% de adopción mensual pero solo 7.6% de uso va a
Marketplace, y su interfaz está "pensada solo para clientes actuales" — la persona de research
más asociada a Web Commerce (Luis Fernández, "Explorador Digital", ver
[business.md](./business.md#perfiles-de-usuario-del-ecosistema)) tiene como necesidad explícita
comparar costos/beneficios y contratar online sin fricción, sin registro obligatorio previo — algo
que hoy no existe fuera de la app.

---

## Usuario objetivo

Se identifican cuatro segmentos:

- **Visitante no autenticado** — Navega, busca y consulta productos libremente. Debe registrarse
  o iniciar sesión para completar la compra.
- **Cliente nuevo / no Totalplay** — Se registra con teléfono o correo (mecanismo exacto por
  definir). Compra con los métodos generales habilitados, principalmente tarjeta.
- **Cliente Totalplay titular** — Se identifica por su número telefónico y los contratos
  asociados a él. Si cumple las reglas de elegibilidad, puede pagar con Préstamo Totalplay.
- **Usuario secundario del hogar** — Puede solicitar vincularse a un contrato existente. Requiere
  autorización del titular mediante el flujo ya diseñado para la app (ver
  [FLOW-04] en [user-flows.md](./user-flows.md)).

**Persona de research más representativa del visitante/cliente nuevo:** Luis Fernández,
"Explorador Digital" (31a, consultor de marketing digital, Guadalajara; usa fintechs, super apps
de delivery, comparadores). Frustraciones citadas en research: falta de claridad en
precios/condiciones, interfaz pensada solo para clientes actuales, sin testimonios/diferenciadores
visibles — directamente accionables como criterios de diseño para M-01 y M-02. Detalle completo de
personas en [business.md](./business.md#perfiles-de-usuario-del-ecosistema).

---

## Funcionalidades core (MoSCoW)

<!-- IDs asignados a partir del alcance funcional definido en el documento de contexto de negocio.
     Los criterios de aceptación de alto nivel del documento fuente se han desglosado por
     funcionalidad; varios puntos siguen "Por definir" en origen y se han marcado como tal en
     lugar de inventar el detalle. -->

### MUST

- **[M-01] Navegación y descubrimiento de catálogo** — Dado un visitante en la tienda, cuando
  navega el árbol de categorías (2-3 niveles) o usa el buscador, entonces ve resultados filtrados
  por categoría y accede a páginas de categoría, producto y tienda/seller.
  *Negativo:* dado un término de búsqueda sin resultados, cuando busca, entonces ve un estado
  vacío explicativo, no un error.
  *Confirmado por la matriz de accesos de la app* (`fuentes/documentacion-contextual/.../Matriz acceso TP
  APP - Tipología usuarios.xlsx`): el "Explorador" (visitante sin cuenta) ve catálogo, categorías,
  buscador, página de producto y puede **agregar al carrito** sin registrarse — el registro se
  exige solo al intentar comprar, no antes. Esto valida el orden de pasos de [FLOW-01] en
  [user-flows.md](./user-flows.md): explorar y agregar al carrito primero, autenticarse después.
  *Validación adicional de la matriz:* en la sección Compras/Tienda, los tipos "Usuario TP 2P" y
  "Usuario TP 3P" tienen exactamente los mismos accesos (a diferencia de otras secciones de la
  app, como Control TV, donde sí difieren). Esto confirma que simplificar ambos a un solo
  segmento **"Cliente Totalplay titular"** en este PRD (ver "Usuario objetivo") es correcto para
  Web Commerce específicamente — no es una simplificación arbitraria.

- **[M-02] Registro e inicio de sesión** — Dado un visitante sin cuenta, cuando se registra o
  inicia sesión con Passkeys/FIDO2 (o el mecanismo de respaldo que se defina), entonces queda
  autenticado y puede continuar al checkout.
  *Negativo:* dado un dispositivo sin biometría disponible, cuando intenta autenticarse, entonces
  se le ofrece autenticación cruzada por QR hacia el celular.

- **[M-03] Identificación de cliente Totalplay** — Dado un usuario que se identifica con su
  número telefónico de 10 dígitos, cuando el sistema lo reconoce como cliente Totalplay, entonces
  recupera y muestra los contratos/cuentas asociados a ese teléfono para que seleccione cuál usar.

- **[M-04] Carrito unificado multi-seller** — Dado un carrito con productos de más de un seller,
  cuando el usuario agrega productos, entonces el carrito calcula y muestra totales, promociones,
  envío e impuestos por seller sin cobros duplicados.
  *Negativo:* dado un fallo parcial de captura en un seller, cuando ocurre, entonces el usuario ve
  qué parte del pedido falló sin perder el resto del carrito (comportamiento exacto ante fallas
  parciales: **por definir**).

- **[M-05] Checkout con tarjeta** — Dado un usuario autenticado con productos en el carrito,
  cuando selecciona o agrega una dirección, elige tarjeta como método de pago y confirma, entonces
  ve una confirmación de compra con el detalle del pedido.
  *Negativo:* dado un pago rechazado por la pasarela, cuando ocurre, entonces el usuario ve el
  motivo y puede reintentar sin que se duplique el cargo (manejo exacto de rechazos/reintentos:
  **por definir**).

- **[M-06] Checkout con Préstamo Totalplay** — Dado un cliente Totalplay identificado y elegible,
  cuando llega al checkout, entonces ve Préstamo Totalplay como método de pago disponible; los
  clientes no elegibles o no identificados no lo ven en ningún caso.
  *Negativo:* dado un cliente elegible cuya autorización biométrica en la app vence sin respuesta,
  cuando expira el timeout, entonces el checkout muestra el estado "autorización vencida" y permite
  reintentar (duración exacta del timeout: **por definir**).
  **Alcance explícito:** M-06 asume una línea de Préstamo Totalplay **ya aprobada**. La
  solicitud/aprobación de crédito nuevo (carga de identidad, geolocalización, proceso de
  "Beneficiario Controlador" por cumplimiento AML — ver workshop de Finanzas del rediseño de app)
  **no es parte de Web Commerce**; ocurre en la app. Ver también "Fuera de alcance".
  **Definición de "elegible" — pendiente de confirmar con negocio:** el workshop de Finanzas fija
  la regla *"siempre se prioriza pagar el estado de cuenta Telco vencido antes que cualquier otro
  pago"*. No está definido si un cliente con adeudo Telco vencido pierde elegibilidad para pagar
  en Shop con Préstamo Totalplay, o si su crédito disponible se reduce. **Esta decisión puede
  cambiar el criterio de aceptación de M-06 y debe confirmarse antes de construir la validación de
  elegibilidad.**

- **[M-07] Autorización biométrica web→app** — Dado un usuario que selecciona Préstamo Totalplay
  en el checkout web, cuando el sistema envía la notificación push a la app, entonces el usuario
  autoriza con biometría (local para montos bajos, validación reforzada para montos mayores a
  $2,500 — mecanismo exacto **por confirmar**) y el resultado vuelve inequívocamente al checkout
  web para continuar o rechazar la compra.
  **Pregunta abierta:** la solicitud de crédito nuevo en la app requiere geolocalización
  obligatoria (workshop de Finanzas). No está confirmado si **usar** una línea ya aprobada desde el
  checkout de Web Commerce también la requiere, o si es exclusiva del flujo de solicitud.

- **[M-08] Vinculación de usuario secundario** — Dado un usuario que solicita asociarse a un
  contrato existente, cuando el titular recibe y aprueba la solicitud vía OTP al teléfono
  registrado (u otro mecanismo aprobado), entonces la cuenta secundaria queda vinculada y ambos
  usuarios ven la confirmación.

- **[M-09] Instrumentación de analytics** — Dado cualquier paso del embudo (adquisición,
  navegación, búsqueda, producto, carrito, login, checkout, autorización, compra), cuando el
  usuario lo completa, entonces se registra un evento correspondiente en Google Analytics
  (taxonomía exacta de eventos: **por definir**).
  **Prioridad dentro del embudo:** el research del ecosistema muestra que el 92.6% de las
  interacciones actuales en la app se concentran en Pago y TV — si el checkout de Web Commerce
  repite ese patrón de concentración, la instrumentación de **login → checkout → confirmación de
  pago** debe quedar lista primero, no tratarse como un tramo más del embudo entre otros.

- **[M-10] Historial y estado de pedidos** — Dado un usuario autenticado con compras previas,
  cuando accede a "Mis pedidos", entonces ve el listado de sus pedidos con estado y detalle de
  cada uno.
  *Negativo:* dado un pedido con productos de varios sellers, cuando el usuario lo consulta,
  entonces ve el estado de cada parte del pedido por separado, no un estado único agregado.
  **Añadido en esta revisión — no viene de un requisito de negocio explícito para Web Commerce,
  sino de un vacío detectado:** el PRD original terminaba en la confirmación de compra (M-05) sin
  ningún seguimiento posterior. La matriz de accesos de la app confirma "Mis pedidos" como sección
  estándar de "Mi Shop", y el workshop de Finanzas menciona explícitamente que los reembolsos de
  Marketplace deben ser visibles en el historial de cobros — lo que implica que debe existir
  **algún mecanismo de reembolso/devolución**, hoy completamente indefinido en este documento.
  **Pendiente de confirmar con negocio:** si reembolsos/devoluciones entran en el MVP de Buen Fin
  (alto volumen esperado) o se maneja fuera de la app en esta primera versión — mientras no se
  defina, tratarlo como riesgo abierto, no como ausencia deliberada.

### SHOULD

- **[S-01] Recomendaciones de producto** — Dado un usuario navegando catálogo o producto, cuando
  Einstein (Salesforce) esté disponible, entonces ve recomendaciones relevantes en la página.

- **[S-02] Smart URL / continuidad web-app** — Dado un enlace de campaña, cuando el usuario lo
  abre, entonces el sistema detecta si la app está instalada: si sí, abre el destino dentro de
  ella; si no, abre la página equivalente en web, conservando parámetros de atribución (tecnología
  de deep linking y fallback exactos: **por definir**).

- **[S-03] Recuperación de acceso** — Dado un usuario que no puede autenticarse con su mecanismo
  habitual, cuando solicita recuperación, entonces puede recuperar acceso sin depender
  exclusivamente de OTP (riesgo de fraude señalado por Seguridad de Información).

### COULD

- **[C-01] Ratings y reviews de producto** — Fuera del MVP salvo priorización explícita.
- **[C-02] Pago con gemas T-Premia** — El workshop de T-Premia habilita explícitamente pago con
  gemas (total o parcial) "en Marketplace y Entretenimiento" para Fase 2, pero no aclara si
  "Marketplace" incluye Web Commerce o solo el Marketplace dentro de la app. Candidato a Fase 2 si
  negocio confirma que aplica también aquí — ver "Preguntas abiertas".

### WON'T (esta versión)

- Promociones diferenciadas para clientes Totalplay frente a público general (candidata a MVP 2.0).
- Promociones dinámicas y de campaña avanzadas.
- Pago mediante QR como nuevo desarrollo — decisión explícita de no implementarlo por ahora.
- Cualquier funcionalidad no necesaria para login, carrito, multicaptura y checkout del Buen Fin.
- Solicitud/aprobación de una línea nueva de Préstamo Totalplay (carga de identidad,
  geolocalización, proceso de Beneficiario Controlador) — ver alcance explícito en M-06.

---

## Preguntas abiertas / decisiones pendientes con negocio

<!-- Estas son lecturas de esta revisión a partir de research y workshops del rediseño de app,
     no decisiones de Web Commerce ya tomadas. Pueden cambiar cuando negocio las confirme —
     actualizar este documento (y los IDs afectados) en cuanto se resuelvan, no solo borrar la
     pregunta. -->

- **[M-06] ¿Un adeudo Telco vencido afecta la elegibilidad o el monto disponible de Préstamo
  Totalplay en el checkout de Shop?** El workshop de Finanzas fija que el pago del estado de
  cuenta Telco vencido siempre se prioriza sobre cualquier otro pago; no está claro cómo esto se
  traduce a la elegibilidad mostrada en M-06.
- **[M-07] ¿La autorización de montos > $2,500 requiere geolocalización**, igual que la solicitud
  de crédito nuevo en la app, o es exclusiva de ese flujo de onboarding?
- **[M-10] ¿Reembolsos/devoluciones entran en el MVP de Buen Fin?** Hoy no hay ningún flujo
  definido y el volumen esperado de una campaña de Buen Fin lo hace un riesgo real de soporte si
  se decide dejarlo fuera sin un plan alterno (ej. manejo manual vía Atención a Clientes).
- **[C-02] ¿"Marketplace" en las reglas de T-Premia (pago con gemas, Fase 2) incluye Web Commerce?**
- **¿El catálogo de Web Commerce incluye productos propios de Totalplay** (ej. paquetes WiFi
  Pass, mencionados en el workshop de Club WiFi como vendibles) **o solo productos de terceros
  (sellers) del Marketplace?** Cambia el alcance de M-01 y M-04.

---

## Flujos de usuario principales

Ver el detalle completo, con diagramas y casos de error, en [user-flows.md](./user-flows.md):

- **Flujo A** — Compra de usuario no Totalplay (descubrimiento → registro → checkout con tarjeta).
- **Flujo B** — Compra de cliente Totalplay con tarjeta (identificación por teléfono → Passkey →
  checkout).
- **Flujo C** — Compra con Préstamo Totalplay (checkout web → autorización biométrica en app →
  confirmación).
- **Flujo D** — Vinculación de usuario secundario a un contrato existente.
- **Flujo E** — Smart URL (continuidad campaña → app/web). *No aplica al prototipo actual.*
- **Flujo F** — Historial y estado de pedidos (M-10, añadido en esta revisión).

---

## Requisitos no funcionales

- **Seguridad:** cumplimiento FIDO2/WebAuthn para Passkeys, cifrado en tránsito, controles contra
  apropiación de cuenta / fraude / SIM swapping, registro auditable de autenticaciones y
  autorizaciones de pago. Revisión y aprobación de Seguridad de Información antes del lanzamiento
  (obligatoria antes de merge a producción — ver también `/security-review` en `CLAUDE.md`).
- **Rendimiento:** objetivos de carga para páginas clave y Core Web Vitals — **por definir**.
  Las integraciones externas (contratos, crédito, pagos, app) no deben bloquear navegación ni
  checkout; requieren timeouts y degradación controlada.
- **Disponibilidad:** SLA/SLO de storefront, login y checkout — **por definir**. Observabilidad,
  alertas y trazabilidad de transacciones. Idempotencia para prevenir compras o cobros duplicados.
- **Accesibilidad:** objetivo sugerido WCAG 2.1 AA (por validar). Navegación por teclado,
  contraste, etiquetas accesibles, mensajes de error comprensibles.
- **Compatibilidad:** versiones vigentes de Chrome, Safari, Edge y navegadores móviles
  principales. Matriz exacta de dispositivos/versiones — **por definir**.
- **SEO e indexación:** metadatos, URLs canónicas, sitemap, robots y datos estructurados;
  estrategia de indexación de producto/categoría/seller sin afectar al sitio principal de
  Totalplay. Dominio propuesto: `shop.totalplay.com.mx` (evaluar frente a alternativas).
- **Responsive:** cobertura mínima móvil, tablet y escritorio reutilizando el sistema de diseño de
  la nueva app (ver [design-system.md](./design-system.md)). Breakpoints exactos — **por
  definir**. Incluir estados vacíos, de carga, error y éxito en todos los flujos.

---

## Riesgos y dependencias críticas de calendario

<!-- Elevado desde business.md porque afecta directamente la viabilidad de la fecha de lanzamiento
     de este PRD, no solo el contexto de negocio general. -->

- **Conflicto de fechas con el sistema de diseño de la app.** Web Commerce debe lanzar el MVP
  "finales de octubre", pero está obligado a reutilizar el sistema de diseño de la nueva app (ver
  [design-system.md](./design-system.md)), cuya entrega completa está prevista para el **30 de
  diciembre** — dos meses después del lanzamiento de Web Commerce. Sin resolver esto, Web Commerce
  tendrá que construir con tokens de diseño provisionales/incompletos, o su fecha de lanzamiento
  entra en conflicto directo con esta restricción.
- **Backend de identidad compartido incompleto.** El assessment técnico del ecosistema confirma
  que Totalplay no tiene hoy CIAM ni CDP (ver [architecture.md](./architecture.md)). M-02
  (login) y M-03 (identificación de cliente Totalplay) probablemente dependen de estos servicios
  si Web Commerce reutiliza la misma infraestructura de identidad que la app. Confirmar con el
  equipo técnico antes de comprometer fecha en estos dos requisitos.

---

## Fuera de alcance (explícito)

- Pago mediante QR como nuevo desarrollo (decisión explícita: no se implementará por el momento).
- Ratings y reviews, salvo que se prioricen explícitamente más adelante.
- Promociones diferenciadas por segmento de cliente — candidatas para una versión posterior
  (MVP 2.0).
- Construcción de código o integración técnica del rediseño de la app móvil — ese proyecto es
  paralelo y su diseño/UX lo lidera la misma célula, pero no forma parte de este repositorio de
  producto (ver [business.md](./business.md) para el contexto completo de la "Super App").
