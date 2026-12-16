# Registro diferido, acceso invitado/explorador y fricción del registro forzado (e-commerce y apps)

Fecha de las notas: 2026-10-07. Clasificación de evidencia usada: [PR] peer-reviewed; [EXP] experimento controlado/A-B publicado por la propia empresa; [PRAC] investigación de practicantes (Baymard, NN/g: observación en pruebas de usabilidad o encuestas, metodología parcial); [GUÍA] guía oficial de plataforma/regulador; [MKT] caso de proveedor o marketing (peso bajo). Las fuentes anteriores a 2015 van marcadas como [FUNDACIONAL].

Nota de método: varias páginas de Baymard son parcialmente de pago (Premium) y solo pude leer los resúmenes públicos. Las cifras de Baymard cambian entre páginas y años; abajo se listan todas con su fecha en vez de elegir una en silencio. Las páginas HIG de Apple (developer.apple.com) no devolvieron cuerpo de texto en mi fetch; lo que cito de HIG viene de fragmentos de búsqueda sobre espejos del sitio de Apple y debe verificarse en el sitio vivo. La cita de las App Store Review Guidelines sí se leyó directamente.

---

## 1. ¿Qué dicen Baymard y NN/g sobre el registro forzado y cuáles son sus números más defendibles?

### Takeaway
Baymard es la fuente cuantitativa más citable: entre el 18% y el 26% de compradores en línea de EE. UU. dice haber abandonado un carrito por tener que crear una cuenta (la cifra varía según la ola de encuesta; la más defendible con base declarada es 24% sobre 4,384 adultos en 2022, y la más reciente pública en su lista es 18%). NN/g aporta el respaldo cualitativo (no cuantitativo): desde 1999 desaconseja los "login walls" antes del contenido y recomienda invitado + crear cuenta después de la compra. Ninguna de las dos fuentes mide causalmente el efecto de un muro de registro; son encuestas declarativas y observación de usabilidad.

### Cited Findings
**Baymard: encuesta de razones de abandono (autodeclarado, EE. UU.)**
- Lista pública de Baymard (actualizada 22-sep-2025): "The site wanted me to create an account" = 18%. Extra costs 40%; delivery slow 20%; no confié en la tarjeta 19%; checkout largo/complicado 17%; errores 17%; tasa media de abandono de carrito 70.22% calculada sobre 50 estudios. La página no declara tamaño de muestra ni fecha de la encuesta de razones (remite al estudio Premium GC050). Separadamente, 42% abandonó "solo navegando / no listo para comprar" (estudio GC050, periodo marzo 2026), y esas cifras excluyen ese segmento — [Baymard: tasa de abandono de carrito](https://baymard.com/lists/cart-abandonment-rate)
- 24% de compradores adultos de EE. UU. abandonó uno o más carritos en el último trimestre únicamente por creación forzada de cuenta; n = 4,384 adultos de EE. UU., encuesta 2022 — [Baymard: make guest checkout prominent](https://baymard.com/research-articles/make-guest-checkout-prominent)
- Una versión del artículo de Baymard sobre abandono cita 19% (n = 1,026 adultos de EE. UU. que compraron en línea en los últimos 3 meses); una copia espejo del mismo artículo da 18%, lo que sugiere una revisión posterior — [Baymard: reducir abandono de carrito](https://baymard.com/blog/reduce-cart-abandonment) (el artículo, fechado 19-may-2026, da 19% sin declarar muestra); resumen de búsqueda con n = 1,026 y la discrepancia 19/18%: [Baymard, estado actual del checkout UX](https://baymard.com/blog/current-state-of-checkout-ux)
- Cifras secundarias que NO conviene citar como Baymard sin verificar: 26% (Statista/RetailBoss atribuyen a Baymard 2024; LaunchMyStore lo atribuye a "encuesta 2025 de 4,560 compradores"); no pude confirmarlo en una página primaria de Baymard — [RetailBoss](https://retailboss.co/10-reasons-for-abandonment-during-checkout-in-the-u-s), [LaunchMyStore](https://launchmystore.io/blog/checkout-optimization-frictionless-ecommerce)
- El informe 2017 de Baymard (encargado por Amazon Pay) se cita como "37% de clientes expresó disgusto por verse forzado a crear cuenta"; es una cita de segunda mano en un blog de un socio comercial, peso bajo — [Amazon Pay blog](https://pay.amazon.com/us/blog/the-baymard-report-series-how-forcing-sign-ups-drives-down-sales)

**Baymard: tamaño del estudio de checkout (base de las recomendaciones cualitativas)**
- Estudio de usabilidad de checkout: 272 sesiones sujeto/sitio (1:1 moderado, think-aloud), más de 2,700 instancias de problemas de usabilidad; benchmarking sobre más de 850 pasos de checkout; nueve estudios cuantitativos con 11,777 participantes en total; benchmark de 50 a 60 sitios líderes; más de 6,000 elementos de checkout revisados — [Baymard: informe y benchmark de usabilidad del checkout](https://baymard.com/blog/ecommerce-checkout-usability-report-and-benchmark)
- Benchmark 2025: más de 41,000 puntuaciones de desempeño de checkout y más de 33,000 ejemplos de buenas y malas prácticas de sitios de EE. UU. y Europa — [Baymard, resultados de búsqueda sobre benchmark 2025](https://baymard.com/blog/current-state-of-checkout-ux)

**Baymard: prominencia del invitado y registro diferido**
- 47% de los sitios del benchmark que ofrecen checkout invitado no lo hacen la opción más prominente (artículo "make guest checkout prominent"); otra publicación posterior dice 62% — las cifras difieren por muestra/fecha — [Baymard: guest prominent](https://baymard.com/research-articles/make-guest-checkout-prominent), [Baymard: reducir abandono](https://baymard.com/blog/reduce-cart-abandonment); el 44% de sitios con un diseño de selección de cuenta que dificulta localizar invitado aparece en el resumen de [Baymard: benchmark de cuentas](https://baymard.com/checkout-usability/benchmark/step-type/account)
- Cuatro errores que ocultan el invitado: etiquetas poco claras ("Continue"), enlace de texto en lugar de botón, ubicación debajo de las opciones de login (en móvil queda fuera del primer viewport), y ofrecerlo solo tras escribir el correo. Un invitado que el usuario no ve equivale a no ofrecerlo. Recomienda botón "Checkout as Guest" arriba, y que si el correo coincide con una cuenta existente se permita seguir como invitado (el reset forzado de contraseña provoca abandono). Recomienda que el paso de cuenta se limite a invitado e inicio de sesión y que la creación de cuenta se ofrezca después de la compra — [Baymard: guest prominent](https://baymard.com/research-articles/make-guest-checkout-prominent)
- Baymard "Delayed account creation": 42% de los sitios del benchmark interrumpen antes o durante el checkout para sugerir crear cuenta. En sus pruebas, dejar la invitación para la página de confirmación funcionó mejor que al inicio o a la mitad: el usuario no asume que debe registrarse, ya dio sus datos y solo falta una contraseña, y hay espacio para persuadir con 3 a 5 beneficios concretos (checkout más rápido, historial/seguimiento de pedidos, recompensas). El artículo no declara el número de participantes ("pruebas a gran escala"). Efecto negativo de invitar antes: algunos invitados tuvieron que "decirle al sitio dos veces" que querían continuar como invitados; invitaciones repetidas parecen insistentes o engañosas — [Baymard: delayed account creation](https://baymard.com/research-articles/delayed-account-creation)

**NN/g**
- "Login Walls Stop Users in Their Tracks" (Raluca Budiu, 2-mar-2014; [FUNDACIONAL] pero vigente en doctrina): sin tamaño de muestra, basado en "muchas pruebas de usabilidad". Hallazgos: los usuarios no pueden juzgar el valor antes de entrar y tienden a subestimarlo; los tours/previews suelen ser demasiado vagos; esconder la opción "explorar sin cuenta" (caso Yelp tablet) hace creer que se exige cuenta; en checkout el muro falla a quienes no volverán y a quienes olvidaron contraseña. Recomienda no poner login walls antes del contenido inicial (NN/g lo aconseja desde 1999), exigir login solo cuando el usuario se compromete (ejemplo oDesk al contratar/publicar), ofrecer invitado y crear cuenta después de la compra, ofrecer PayPal como opción adicional. Excepciones justificadas: apps muy personales (correo, banca) donde el login protege contra intrusos, usuarios muy motivados por una marca, sitios de compradores frecuentes tipo Amazon (aunque aun así critica la falta de invitado en Amazon) — [NN/g: Login Walls](https://www.nngroup.com/articles/login-walls/)
- "Don't Force Users to Register Before They Can Buy" (Amy Schade, 5-jul-2015): observación cualitativa de e-commerce sin cifras ni tamaño de muestra. Razones del rechazo: compras únicas o de regalo, fatiga de contraseñas, desconfianza en el almacenamiento de datos, newsletters no deseados. Los usuarios que se quejaban del registro forzado aceptaban registrarse si se reducía a una contraseña opcional dentro del checkout. Dice que los sitios que agregan invitado "perciben de inmediato más ventas" pero sin medirlo. Recomienda avisar antes del checkout que el registro es opcional, y beneficios centrados en el cliente (seguimiento de pedido, checkout rápido) y no de la empresa (newsletter) — [NN/g: optional registration](https://www.nngroup.com/articles/optional-registration/)
- NN/g (resumen de búsqueda de sus artículos de checkout móvil y EAS): en móvil recuperar una contraseña olvidada puede ser más difícil que pagar como invitado, por lo que recomienda hacer el invitado la opción más prominente; el marco EAS recomienda mover el paso de contraseña a la página de confirmación — [NN/g: mobile checkout](https://www.nngroup.com/articles/mobile-checkout-ux/), [NN/g: EAS](https://www.nngroup.com/articles/eas-framework-simplify-forms/), [NN/g: checklist de registro y login móvil](https://www.nngroup.com/articles/checklist-registration-login/) (solo vistos en extractos de búsqueda; no abrí cada artículo completo)
- NN/g, video "Login Walls": forzar crear cuenta antes de acceder a un sitio o app está justificado solo en casos raros; la mayoría de los visitantes se va en lugar de superar la barrera — [NN/g video](https://www.nngroup.com/videos/login-walls/)

### Inferences
- Las cifras más defendibles para un documento de decisión: "entre ~18% y ~24% de compradores de EE. UU. encuestados declara haber abandonado alguna compra por creación forzada de cuenta (Baymard, encuestas 2022 y 2025)". Es un dato declarado y estadounidense; no es una tasa de abandono observada ni transferible 1:1 a México/Totalplay. Y es "al menos un abandono en el trimestre", no "% de carritos".
- Baymard y NN/g convergen en el patrón (invitado visible + invitar a crear cuenta tras comprar), pero ambos son evidencia de practicantes, no experimentos controlados con grupo de control. Para el argumento, la combinación encuesta + observación consistente durante 10+ años es sólida; la cuantificación del lift real no existe en fuentes públicas.
- Las cifras "42% de sitios interrumpen para sugerir cuenta" y "47%/62%/44% ocultan el invitado" describen prácticas de la industria, no el efecto de esas prácticas.

### Gaps
- No pude abrir los estudios Premium de Baymard (GC050 y benchmark de cuentas); no hay tamaño de muestra ni fecha de la encuesta de razones de abandono en la lista pública.
- No encontré fuente primaria para el 26% (2024/2025) atribuido a Baymard por terceros.
- No hay en fuentes públicas un lift medido (% de ventas) por añadir checkout invitado en NN/g o Baymard.

---

## 2. Patrones: invitado, crear cuenta tras la compra, registro diferido / "lazy registration", just-in-time auth, modo explorador con cuenta progresiva, login social/one-tap

### Takeaway
Los patrones son una escala de "cuándo pedir la identidad": (1) invitado en checkout, (2) cuenta tras la compra con datos ya capturados, (3) lazy registration (credenciales acumulativas), (4) modo explorador con elevación progresiva al registro cuando se activa una función que lo necesita, y (5) acelerar el alta con login social/One Tap/passkeys. Hay un experimento revisado por pares que contradice la creencia general: pedir el registro al inicio (no forzado) aumentó el registro y las compras a largo plazo sin dañar ventas a corto plazo.

### Cited Findings
**Terminología y origen**
- "Lazy Registration" aparece en el patrón de diseño Ajax: en vez de la visión binaria registrado/no registrado, propone una acumulación gradual de datos de usuario y credenciales — [O'Reilly, Ajax Design Patterns, cap. 17](https://oreilly.com/library/view/ajax-design-patterns/0596101805/ch17.html) [FUNDACIONAL, c. 2006; no pude confirmar el autor del patrón en el extracto]
- Luke Wroblewski, "Sign Up Forms Must Die" (A List Apart, 2008, extracto de Web Form Design): defiende atraer a las personas mostrándoles cómo funciona el servicio antes del formulario; ejemplo Geni (crear el árbol familiar antes del registro). No encontré fuente que le atribuya la acuñación de "lazy registration" — [A List Apart](https://alistapart.com/article/signupforms) [FUNDACIONAL]
- Auth0 describe lazy registration como dar acceso antes de registrarse, y advierte que puede implicar atender a muchos usuarios que nunca generan ingresos — [Auth0 blog](https://auth0.com/blog/should-you-give-users-access-before-they-register/) [PRAC/MKT de proveedor de identidad]

**Guías oficiales de plataforma [GUÍA]**
- Apple App Store Review Guidelines 5.1.1(v): "If your app doesn't include significant account-based features, let people use it without a login"; las apps no pueden exigir datos personales para funcionar salvo cuando son directamente relevantes a la funcionalidad principal o los exige la ley; si hay creación de cuenta, debe ofrecerse eliminación de cuenta dentro de la app — [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) (leído directamente; es una regla de aprobación en App Store, no solo recomendación)
- Apple HIG "Managing accounts": pedir crear cuenta solo si la funcionalidad principal lo requiere; "retrasar el inicio de sesión tanto como sea posible"; ejemplo de app de compras que deja navegar libremente y exige sign-in cuando la persona está lista para comprar. HIG "Sign in with Apple": pedir inicio de sesión solo a cambio de valor (personalizar, desbloquear funciones, sincronizar), explicar los beneficios brevemente, y en una app de comercio esperar a después de una compra para pedir crear cuenta; preferir passkeys — [Apple HIG: Managing accounts](https://developer-mdn.apple.com/design/human-interface-guidelines/patterns/managing-accounts), [Apple HIG: Sign in with Apple](https://developer-mdn.apple.com/design/human-interface-guidelines/technologies/sign-in-with-apple/introduction) (extractos de búsqueda de espejos; mi fetch del sitio oficial no devolvió el cuerpo; verificar redacción literal en developer.apple.com)
- Apple (tech talk de privacidad): no incluir login si no hay necesidad de cuenta o retrasarlo hasta que entren en juego funciones basadas en cuenta — [Apple Developer Tech Talk 110352](https://developer-rno.apple.com/videos/play/tech-talks/110352) (extracto de búsqueda)

**Evidencia empírica sobre el momento del registro**
- [PR] Huang, Mojumder, Sun, Lv y Golden (2021), "Not Registered? Please Sign Up First: A Randomized Field Experiment on the Ex Ante Registration Request", Information Systems Research 32(3):914-931, DOI 10.1287/isre.2021.0999. Experimento de campo aleatorizado con un minorista en línea de EE. UU.: los visitantes nuevos fueron asignados a (a) una solicitud de registro al inicio del recorrido además de la solicitud tardía habitual, o (b) solo la solicitud tardía. Resultados reportados: el grupo con solicitud temprana tuvo 58.08% de mayor probabilidad relativa de registrarse; sin cambio significativo en ventas a corto plazo; aumento significativo de compras a largo plazo (más compras, órdenes e ingresos de los registrados). Mecanismos propuestos: campañas de correo iniciadas por la empresa y filtrado de usuarios de bajo interés — [DOI ISR 2021 (metadatos vía Crossref)](https://doi.org/10.1287/isre.2021.0999); versión de trabajo SSRN 2019: [SSRN 3465315](https://doi.org/10.2139/ssrn.3465315); autores/volumen/páginas: [dblp](https://dblp.org/pid/220/4499). No pude abrir el texto completo (403), por lo que no verifico tamaño de muestra ni si el registro era opcional (el diseño sugiere una solicitud descartable, no un muro).
- [EXP, entrevista] Duolingo: moverse la pantalla de registro "unos pasos atrás" (dejar hacer una lección antes de registrarse) produjo "~20% de aumento en DAUs"; refinamientos posteriores de "soft walls/hard walls" ~3 años después dieron +8.2% de DAUs; sin cifra concreta de registros ("significativamente"). Fuente: entrevista a Gina Gotthilf (VP Growth) en First Round Review, 17-jul-2017 (actualizada nov-2024). Sin línea base ni método declarados; las demás referencias (Taplytics, Substack) repiten la misma entrevista — [First Round Review](https://review.firstround.com/the-tenets-of-a-b-testing-from-duolingos-master-growth-hacker). Una cita relevante: sin "soft walls" que preparen el registro, los "hard walls" rinden "significativamente peor"
- Duolingo hoy: la primera lección se juega antes de pedir cuenta, según teardowns de onboarding de terceros 2025–2026 (observación, no dato oficial) — [925studios](https://www.925studios.co/blog/duolingo-design-breakdown)

**Login social / One Tap / passkeys** [MKT con sesgo de selección]
- Google publica casos de éxito: Reddit (botón + One Tap) ≈ +185% de conversión combinada (otra versión de Google dice "casi 2X"); The News Minute: 8X nuevos registros en 90 días y ~15% de incremento de ingresos de suscripción, eliminó necesidad de OTP; TV9: 200K registros en 60 días sin línea base — [Google: caso Reddit](https://developers.google.com/identity/sign-in/case-studies/reddit), [Google: The News Minute](https://developers.google.com/identity/sign-in/case-studies/the-news-minute), [Google: TV9](https://newsinitiative.withgoogle.com/resources/stories/tv9s-google-one-tap-success-story/). Son casos seleccionados por el proveedor, sin diseño de experimento descrito.
- Privacidad del login social [PR]: Karegar et al. (KIT, 2018) señalan que las interfaces de registro social existentes a menudo no cumplen requisitos legales de consentimiento informado ni privacidad por defecto; en un estudio de laboratorio con 80 participantes, rediseños con tutorial aumentaron el grado en que los usuarios estaban informados al consentir — [KIT, Karegar et al.](https://publikationen.bibliothek.kit.edu/1000083574)
- Encuesta de 2013 (Gigya, n = 2,600, citada por Dark Reading): quienes no usaban login social citaban transferencia de datos, publicación social e incertidumbre de uso de datos — [Dark Reading](https://darkreading.com/cyber-risk/google-social-sign-in-has-pros-cons) [FUNDACIONAL, de proveedor, solo contexto]

### Inferences
- Para una super-app, "explorar sin cuenta" y "registro al inicio" no son los únicos extremos. El estudio ISR sugiere que una invitación temprana descartable (no un muro) puede aumentar registros sin dañar conversión a corto plazo; esto matiza la regla "nunca pedir registro pronto". La distinción clave es muro obligatorio vs invitación opcional, no el momento en sí. Esto es inferencia mía; el paper no testea un muro obligatorio.
- El patrón de la tienda web de Totalplay (explorar, carrito, registro en el checkout) coincide con Apple HIG y NN/g ("cuando el usuario se compromete"). Lo que ambas fuentes añaden es que el registro en el checkout no debe sustituir al invitado cuando el producto no exige identidad (ver sección 3 para cuando sí).
- Los casos de Google, Duolingo y Pinterest no son comparables en riesgo regulatorio con una super-app que da acceso a crédito.

### Gaps
- No pude leer el texto completo del paper ISR (403): faltan n, definición exacta del tratamiento, y si el registro temprano era obligatorio. Debe verificarse antes de usarlo como cita central.
- No encontré papers peer-reviewed específicos sobre "registration walls" de contenido (la evidencia de muros de registro de publishers es de consultoras/vendors; ver sección 5).
- Sin datos oficiales de Google sobre Smart Lock/Credential Manager en este tema.

---

## 3. Mercados con acceso a crédito/KYC: patrón recomendado y cuándo la cuenta es obligatoria

### Takeaway
No encontré investigación rigurosa que aísle "explorar antes de registrarse" en fintech; lo disponible es de vendors. La regla de diseño defendible es separar identidad liviana (correo/teléfono) de identidad verificada (KYC): explorar y armar carrito sin cuenta, y exigir cuenta verificada solo en el momento en que se activa una operación financiera, crédito o pago autorizado por biometría. En México los niveles de cuenta bancaria (Banxico/CNBV) ya modelan esa gradualidad por montos.

### Cited Findings
- Apple reconoce la excepción: se puede exigir datos personales cuando "es directamente relevante a la funcionalidad principal o lo requiere la ley" — [Apple App Review Guidelines 5.1.1](https://developer.apple.com/app-store/review/guidelines/)
- NN/g admite login obligatorio en apps muy personales (correo, banca) — [NN/g: Login Walls](https://www.nngroup.com/articles/login-walls/)
- Recomendaciones de vendors para fintech (sin metodología): mostrar valor (tours, dashboards de muestra) antes de registro/KYC; progressive profiling (primero teléfono/correo, luego más datos); KYC ligero para acceso limitado y KYC completo antes de la primera transacción o al cruzar un umbral — [CleverTap](https://clevertap.com/blog/onboarding-fintech-app-users), [Netcore](https://netcorecloud.com/?p=103823). Cifras de abandono de esos mismos posts (35% entre instalación y registro; 40-50% en KYC; 27% más abandono con más de 5 campos) no tienen fuente primaria; no usarlas.
- Flatstudio (agencia de onboarding regulado): el mayor abandono ocurre en el registro y en el traspaso a verificación de terceros, no en la captura de documentos; un rediseño del paso de verificación bajó el abandono de 48% a 30% (caso único de la agencia) — [Flatstudio](https://www.flatstudio.co/blog/fintech-onboarding-ux-kyc-drop-off). Reporta además que Signicat estima 68% de abandono de solicitudes financieras (cifra citada de segunda mano)
- México, niveles de cuenta (Banxico, base normativa): N1 abonos mensuales ≤ 750 UDIs y saldo ≤ 1,000 UDIs; N2 ≤ 3,000 UDIs mensuales; N3 ≤ 10,000 UDIs; N4 sin límite salvo pacto; N1 y N2 solo personas físicas. Los requisitos de identificación varían por nivel (N3 con expediente reforzado). Estos montos se expresan en UDIs y deben recalcularse con el valor vigente — [Expansión: límites por nivel (2024)](https://expansion.mx/finanzas-personales/2024/06/11/limite-de-depositos-de-dinero-segun-nivel-cuenta-bancaria), [Circular Banxico 3/2012](https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-3-2012/%7B411F3A34-81D1-F17A-68DC-0B6121B53480%7D.pdf)
- CNBV, 1-jul-2026: reforma que reconoce la biometría facial (además de huella) para verificación en operaciones de mayor riesgo (pasivas de nivel 4; activas, de servicios o medios de pago de niveles 3 y 4); el umbral de coincidencia de 90% contra bases oficiales aparece en comentario de proveedor y no está verificado en el DOF — [IDC Online (jul-2026)](https://idconline.mx/corporativo/2026/07/07/cnbv-los-bancos-almacenaran-tu-rostro-y-huellas), [FacePhi](https://facephi.com/observatory/resolucion-cnbv-biometria-facial/) (ambos de proveedor/medio; verificar en DOF/cnbv.gob.mx)
- CGAP, esquema mexicano de KYC simplificado (análisis antiguo): cuentas de bajo riesgo abiertas a distancia; el esquema descrito ya no es el vigente — [CGAP](https://cgap.org/node/1721) [FUNDACIONAL, no usar como referencia vigente]
- Mercado Pago (documentación oficial para desarrolladores): por defecto, el pago con Cuenta de Mercado Pago se muestra junto con pagos de invitado (sin login) en todos los Checkouts de Mercado Pago; el vendedor puede limitarlo solo a cuenta; en Checkout Pro el comprador no necesita cuenta — [Mercado Pago MX developers](https://www.mercadopago.com.mx/developers/es/docs/checkout-api-payments/integration-configuration/integrate-mp-wallet?scope=prod). Mercado Crédito exige usuario registrado con historial (fuente de terceros) — [Tecnobits](https://tecnobits.com/como-comprar-en-mercado-libre-a-credito/)

### Inferences
- Cuándo la cuenta es obligatoria independientemente de la fricción (inferencia a partir de lo citado, no regla de Baymard/NN/g): (1) cualquier producto de crédito o Préstamo (requiere identidad verificada y consentimiento de buró), (2) transferencias, retiros o saldo/monedero, (3) operaciones sobre un contrato/servicio existente (pagar factura, ver consumo, cambiar plan), (4) datos personales sensibles o autorización biométrica, (5) cuando una norma lo exige (AML/KYC). Para explorar catálogo, ver planes, simular precios, armar carrito o ver ofertas genéricas, la evidencia no justifica exigir cuenta.
- Mecánica sugerida: tres estados de identidad (anónimo, identificado liviano por correo/teléfono/OTP o passkey, verificado/KYC) y exigir el estado mínimo suficiente en cada acción (just-in-time authentication); el KYC se pide en el momento del primer producto regulado, no al abrir la app.
- En un cliente existente de Totalplay, la identidad ya está en el contrato; el registro puede ser "vincular tu servicio" (value moment) y no "crear una cuenta" desde cero; no encontré fuente que lo documente como patrón, es una hipótesis de diseño.

### Gaps
- No hay estudios rigurosos (peer-reviewed o controlados) sobre timing de registro/KYC en fintech; solo vendors.
- No verifiqué los textos oficiales de Banxico/CNBV/DOF para requisitos de identificación por nivel ni las normas específicas para telecom que ofrecen crédito (Ley Fintech/IFPE, SOFOM, buró de crédito); requiere revisión legal.
- No encontré fuente oficial de Mercado Libre sobre comprar sin cuenta; solo documentación de Mercado Pago (checkout de comercios).

---

## 4. Estado "explorador" (anónimo): tratamiento, momento de conversión, disparadores y "value moments"

### Takeaway
Las guías convergen: el explorador debe poder ver valor real (contenido, precios, catálogo, una prueba) antes de cualquier muro; la conversión se pide cuando la acción requiere persistencia o identidad (guardar, comprar, sincronizar, contratar), explicando el beneficio concreto. Hay evidencia de que los "soft walls" (invitaciones descartables) preparan los "hard walls".

### Cited Findings
- Mostrar el contenido primero y exigir login "cuando el usuario se compromete" (contratar, publicar, comprar); que la ruta sin login sea claramente visible; si el beneficio percibido no es claro, quitar el muro o retrasarlo hasta que entiendan qué ganan — [NN/g: Login Walls](https://www.nngroup.com/articles/login-walls/)
- Pedir sign-in solo a cambio de valor (personalización, desbloquear funciones, sincronizar datos) y explicar los beneficios en la pantalla de login — [Apple HIG: Sign in with Apple](https://developer-mdn.apple.com/design/human-interface-guidelines/technologies/sign-in-with-apple/introduction) (extracto de búsqueda)
- Duolingo: lección antes del registro, luego iteraron el momento exacto (a mitad o al final de la lección); soft walls antes del hard wall — [First Round Review](https://review.firstround.com/the-tenets-of-a-b-testing-from-duolingos-master-growth-hacker)
- Baymard (para e-commerce): ofrecer cuenta en la página de confirmación con 3–5 beneficios específicos, y en ese momento hay más espacio para persuadir — [Baymard: delayed account creation](https://baymard.com/research-articles/delayed-account-creation)
- Registro de publishers (muros de registro, evidencia de consultoras): Mather Economics reporta que un muro de registro duro en un pequeño publisher aumentó 5.8X los usuarios conocidos y 60% las suscripciones tras un año (con rezago de 3 meses); en un grupo de revistas, el impacto en valor de vida fue de -1.7% a +59% según la marca (y el costo es la publicidad perdida de usuarios anónimos). Project Syndicate acumuló más de 200,000 cuentas pero con engagement bajo tras registrarse y rediseñó con tests (1 vs 2 lecturas antes del registro) — [Mather Economics: hard registration wall](https://www.mathereconomics.com/measuring-the-impact-of-a-hard-registration-wall/), [Mather Economics: subscriber growth](https://www.mathereconomics.com/casestudy/how-registration-walls-impact-subscriber-growth/), [The Audiencers: Project Syndicate](https://theaudiencers.com/project-syndicates-registration-strategy-refreshing-the-value-proposition-to-engage-and-convert/) [PRAC/consultoría; modelo de negocio de publicidad/suscripción, poco transferible a e-commerce]
- Una nota de caso de un solo fundador (DocPilot, 3% vs 30% de conversión al quitar el muro de registro) es anécdota sin control — [DEV Community](https://dev.to/clarrydaro/how-i-increased-docpilots-conversion-rate-by-removing-the-signup-wall-34l1) [MKT/anécdota, no usar como evidencia]
- Pinterest: se circula que dejar explorar antes de registrarse subió 20% los registros; el autor de un newsletter de A/B tests dice que quien lideró ese trabajo le dijo que los resultados reales fueron lo contrario — la cifra no está verificada — [Growth Designers](https://growth-designers.beehiiv.com/p/newsletter-a-b-test-examples). Opinión de 2012 de Fred Wilson/Continuations sobre logged-out pages como parte superior del embudo — [Continuations](https://continuations.com/feature-friday-the-logged-out-experience.md) [FUNDACIONAL, opinión]
- Airbnb: no encontré dato oficial sobre navegación sin cuenta. Un post personal en LinkedIn de un integrante del equipo dice que un rediseño minimalista de signup/login redujo engagement al ser fácil de descartar, midiendo registros, duplicados de cuenta y reservas — [LinkedIn (post personal)](https://hk.linkedin.com/in/joyce-l-600619118) [anecdótico]. Uber: no encontré casos publicados.

### Inferences
- Value moments candidatos (mi síntesis, no cita única): guardar un plan o carrito para después; comparar/simular contratación; recibir una oferta personalizada o precio por cobertura; agendar instalación; pagar; ver recibo/seguimiento; activar notificaciones; pedir crédito; ver consumo del servicio. Cada uno justifica una cuenta con un beneficio dicho en la pantalla. Disparadores a evitar: pedir cuenta al abrir, a la primera pantalla de catálogo, o para ver precios.
- Si se mantiene "Omitir, solo quiero explorar" en la app, la evidencia sugiere que (a) debe ser igual de visible que el registro (NN/g: esconder la ruta sin cuenta hace creer que es obligatorio; Baymard: invitado poco prominente = inexistente), (b) el modo explorador debe mostrar valor real y no un tour vago, y (c) cada elevación a cuenta debe nombrar el beneficio y volver al punto donde el usuario estaba.
- La "cuenta" que se pide puede ser de varios grados; conviene diseñar la elevación en pasos pequeños (identidad liviana primero) antes del KYC.

### Gaps
- No hay estudios públicos que midan qué value moment convierte mejor en super-apps.
- Pinterest y Airbnb: sin datos verificables; no usar cifras.

---

## 5. Trade-offs: pérdida de identidad/datos, fraude y seguridad, consentimiento de marketing, fusión de carrito/sesión anónima, legal

### Takeaway
Diferir el registro cuesta identidad, canal de remarketing y a veces cuenta con más fraude por invitado; se mitiga con controles de pago (CVV/AVS, velocidad, bot management), persistencia de carrito vinculada a un identificador anónimo y fusión definida al iniciar sesión, y avisos de privacidad que separen finalidades necesarias de las de mercadotecnia. No es una razón para volver al registro forzado, pero sí para diseñar la elevación de la cuenta con cuidado.

### Cited Findings
**Fraude y seguridad**
- OWASP cataloga carding (OAT-001: múltiples intentos de autorización para validar tarjetas robadas) y card cracking (OAT-010); lo asocia con control inadecuado de la frecuencia de interacción (CWE-799) — [OWASP OAT-001](https://owasp.org/www-project-automated-threats-to-web-applications/assets/oats/EN/OAT-001_Carding), [OWASP OAT-010](https://owasp.org/www-project-automated-threats-to-web-applications/assets/oats/EN/OAT-010_Card_Cracking)
- Stripe: en el pico de una ola de ataques de card testing en 2022 bloqueó más de 20 millones de intentos diarios; enviar IP, correo, nombre y dirección de facturación mejora los modelos; recomienda restringir los endpoints atacados; los filtros de una sola heurística (bloquear una IP) suelen no bastar — [Stripe: card testing surge](https://stripe.com/ie/newsroom/news/card-testing-surge), [Stripe docs: card testing](https://docs.stripe.com/card-testing)
- Buenas prácticas de adquirentes/marcas (vía Payrix): CVV y AVS en capas, huella de dispositivo y detección de botnets, CAPTCHA/autenticación para scripts, velocidad también en transacciones pequeñas y autorización-solo — [Payrix](https://resource.payrix.com/docs/mitigate-card-testing-attacks-best-practices)
- El invitado no tiene historial ni línea base de comportamiento (afirmación de guía de proveedor de antifraude, no de estudio) y una sugerencia común es fomentar sin exigir la cuenta; durante una ola de ataque se puede deshabilitar temporalmente el checkout invitado o las wallets exprés — [Chargebacks911](https://chargebacks911.com/how-to-prevent-card-testing/), [Redo](https://redo.com/resources/articles/chargebacks/card-testing-fraud) [MKT de proveedores antifraude]
- NN/g: la cuenta también protege en apps muy personales (correo, banca) contra intrusos — [NN/g: Login Walls](https://www.nngroup.com/articles/login-walls/)
- Seguridad de la cuenta: Apple recomienda passkeys como método de autenticación preferido — [Apple HIG: Managing accounts](https://developer-mdn.apple.com/design/human-interface-guidelines/patterns/managing-accounts) (extracto de búsqueda). El proyecto ya decidió Passkeys como principal (CLAUDE.md).

**Fusión de carrito/sesión anónima**
- commercetools (documentación): un carrito de invitado se vincula a un identificador anónimo (UUID guardado en el navegador); al iniciar sesión o registrarse debe asociarse al cliente para no quedar huérfano y eliminarse; con carrito previo en la cuenta hay tres estrategias: mover los ítems al carrito existente, quedarse con el carrito con el ítem más reciente, o dejar que el cliente revise ambos; las promociones deben revalidarse tras la fusión; la regla debe definirse antes del checkout — [commercetools: cart sessions and merges](https://docs.commercetools.com/learning-implement-carts-and-shopping-lists/implement-carts/manage-cart-sessions-and-merges), [commercetools: best practices](https://docs.commercetools.com/learning-implement-checkout/custom-checkout/best-practices)
- WooCommerce/Magento: el comportamiento de fusión al login varía por plataforma y genera debate — [Magento community (solicitud de función)](https://community.magento.com/t5/Magento-2-x-Feature-Requests-and/Please-add-option-to-avoid-merging-of-cart-on-login-of-customer/m-p/46610), [Business Bloomer](https://www.businessbloomer.com/woocommerce-cart-merge-sessions-changes/?mtke=488)
- Baymard: si el correo del invitado coincide con una cuenta existente, permitir seguir como invitado y no forzar reset de contraseña — [Baymard: guest prominent](https://baymard.com/research-articles/make-guest-checkout-prominent)
- Airbnb (post personal): al rediseñar signup/login midieron cuentas duplicadas entre otras métricas — [LinkedIn post](https://hk.linkedin.com/in/joyce-l-600619118) [anecdótico]

**Pérdida de datos y consentimiento**
- Compensación: Auth0 advierte que dar acceso antes de registrar implica usuarios que nunca generan ingresos — [Auth0](https://auth0.com/blog/should-you-give-users-access-before-they-register/). En muros de publishers, el costo es publicidad no monetizada del anónimo — [Mather Economics](https://www.mathereconomics.com/measuring-the-impact-of-a-hard-registration-wall/)
- NN/g: pedir registro por beneficios de la empresa (newsletter) es mal percibido; los beneficios deben ser del cliente — [NN/g: optional registration](https://www.nngroup.com/articles/optional-registration/)
- México: la nueva LFPDPPP se publicó en el DOF el 20-mar-2025 y entró en vigor al día siguiente; abroga la ley de 2010; el consentimiento debe ser libre, específico e informado; el aviso de privacidad debe distinguir finalidades que requieren consentimiento; existen avisos integral, simplificado y corto; las funciones del INAI pasaron a la Secretaría Anticorrupción y Buen Gobierno — [Garrigues](https://www.garrigues.com/es_ES/noticia/mexico-nueva-ley-federal-proteccion-datos-personales-posesion-particulares-introduce), [EY law flash](https://www.ey.com/content/dam/ey-unified-site/ey-com/es-mx/technical/tax/documents/ey-law-flash-nueva-lfpdppp.pdf), [IDC Online](https://idconline.mx/corporativo/2025/03/28/lfpdppp-5-cambios-clave-en-el-manejo-de-datos-personales)
- Apple: la app que permite crear cuenta debe permitir eliminarla dentro de la app (5.1.1(v)) — [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

### Inferences
- Lo que se pierde con el explorador anónimo es el canal de contacto; la mitigación del diseño es capturar identidad liviana en el value moment (no en la puerta) y registrar consentimiento de marketing como finalidad separada y no preseleccionada (hipótesis consistente con la distinción de finalidades de la LFPDPPP; requiere validación legal).
- Para el web store, el patrón "invitado con correo + crear cuenta tras la compra" requiere que el pedido quede ligado al correo/teléfono para poder adjuntarlo después a la cuenta; el invitado de Préstamo Totalplay no es posible porque requiere identidad (regla de negocio del proyecto, ver CLAUDE.md).
- Riesgo de ATO y de duplicados: cada vía de acceso adicional (OTP, social, invitado) aumenta casos de cuentas duplicadas o de vinculación incorrecta; definir una clave de identidad (correo verificado/teléfono/contrato) y reglas de vinculación explícitas.

### Gaps
- No encontré datos cuantificados de cuánto más fraude tiene el checkout invitado frente al autenticado; solo guías de proveedores.
- No hay fuente académica sobre la pérdida de remarketing por no capturar identidad.
- No pude verificar la LFPDPPP/reglamento vigente en el DOF ni reglas específicas para mercadotecnia; los resúmenes de despachos no las detallan.
- No encontré mitigación de card testing publicada por Adyen.

---

## 6. Antipatrones documentados

### Takeaway
Los antipatrones mejor documentados: muro de login antes de cualquier valor; esconder la ruta sin cuenta; invitar a crear cuenta antes o durante el checkout; exigir datos o beneficios irrelevantes para la tarea; no recordar el estado anónimo.

### Cited Findings
- Muro de login antes del contenido inicial (NN/g lo desaconseja desde 1999); las personas estiman a la baja el valor que no pueden ver; tours/vistas previas vagos — [NN/g: Login Walls](https://www.nngroup.com/articles/login-walls/)
- Ocultar o subestimar la ruta "explorar/invitado" (Yelp tablet según NN/g; 44% a 62% de los sitios de Baymard hacen difícil encontrar el invitado) — [NN/g: Login Walls](https://www.nngroup.com/articles/login-walls/), [Baymard: guest prominent](https://baymard.com/research-articles/make-guest-checkout-prominent)
- Invitar a crear cuenta antes o durante el checkout (42% de sitios): hace creer que es obligatorio; obliga a "decirlo dos veces"; invitaciones repetidas parecen engañosas — [Baymard: delayed account creation](https://baymard.com/research-articles/delayed-account-creation)
- Pedir datos no relacionados con la tarea: Apple prohíbe exigir datos personales para funcionar salvo que sean directamente relevantes o legalmente requeridos — [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/); NN/g: los beneficios de registro orientados a la empresa (newsletter) alejan al cliente — [NN/g: optional registration](https://www.nngroup.com/articles/optional-registration/)
- Contraseñas en móvil como barrera: recuperar contraseña olvidada puede ser peor que pagar como invitado en móvil; NN/g recomienda un invitado prominente — [NN/g: mobile checkout](https://www.nngroup.com/articles/mobile-checkout-ux/)
- Muro sin proposición de valor clara: en muros de publishers, sin intercambio de valor claro provocan irritación y baja actividad posterior (Project Syndicate: 200,000 cuentas con poco engagement) — [The Audiencers: Project Syndicate](https://theaudiencers.com/project-syndicates-registration-strategy-refreshing-the-value-proposition-to-engage-and-convert/), [Pelcro](https://www.marketing-stg.pelcro.com/blog/how-publishers-use-registration-walls-to-grow-subscribers) [PRAC/MKT]
- Mucho nivel de prompts descartables mal diseñados: un rediseño minimalista de signup/login que era fácil de descartar redujo engagement (post personal de Airbnb) — [LinkedIn](https://hk.linkedin.com/in/joyce-l-600619118) [anecdótico]

### Inferences
- Para la app de Totalplay, "Omitir, solo quiero explorar" puede ser el patrón correcto, pero se vuelve antipatrón si: (a) el botón es tan pequeño como un enlace de texto (Baymard), (b) lo que sigue es una experiencia vacía o con muros constantes (NN/g: el usuario no ve valor), (c) el registro posterior no recuerda lo que el explorador hizo.
- Una métrica de éxito no debe ser solo "% de registros en el primer uso": el caso Project Syndicate y el ISR sugieren medir registro + engagement/compra posterior.

### Gaps
- No encontré documentación de antipatrones de peer-reviewed para registros prematuros, solo guías y observación de practicantes.

---

## 7. ¿Existen papers académicos sobre registro forzado vs opcional, muros de registro o efecto de prompts de login?

### Takeaway
Encontré un paper claramente relevante: Huang et al. (2021, ISR) sobre el timing de la solicitud de registro. Los demás resultados fueron estudios de consultoras o proveedores, no peer-reviewed. Una búsqueda más exhaustiva en ACM DL, CHI/CSCW e INFORMS queda pendiente.

### Cited Findings
- Huang, N., Mojumder, P., Sun, T., Lv, J., Golden, J. M. (2021). "Not Registered? Please Sign Up First: A Randomized Field Experiment on the Ex Ante Registration Request." Information Systems Research 32(3), 914-931. DOI 10.1287/isre.2021.0999 — [DOI](https://doi.org/10.1287/isre.2021.0999). Ver sección 2 para hallazgos (+58.08% relativo en registro; sin efecto significativo en ventas a corto plazo; más compras a largo plazo).
- Karegar et al. (2018, KIT): estudio de laboratorio con 80 participantes sobre consentimiento informado en interfaces de registro social — [KIT](https://publikationen.bibliothek.kit.edu/1000083574)
- Muros de registro de publishers: estudios de caso de consultoras (Mather Economics) y de vendors (Leaky Paywall: un publisher local, 16x más registros que formularios de newsletter y 20% de los registrados pasaron a pago, autorreportado), sin revisión por pares — [Mather Economics](https://www.mathereconomics.com/measuring-the-impact-of-a-hard-registration-wall/), [Leaky Paywall](https://leakypaywall.com/registration-wall-vs-newsletter-signup/)
- Revista Rest of World publicó una reflexión de sus primeros 3 meses con un muro de registro (medio de comunicación, no académico) — [Rest of World](https://restofworld.org/inside/learned-in-first-months-registration-wall/) (solo vi el título en resultados; no la leí)

### Inferences
- El ISR es la mejor pieza revisada por pares para argumentar que el momento y la forma de pedir el registro afectan registro y compra, y es un contrapeso útil a la narrativa "cuanto más tarde, mejor". Hay que citarlo con cautela hasta leer el texto completo.

### Gaps
- No busqué de forma sistemática en ACM DL/CHI/CSCW/UIST, ni en Journal of Interactive Marketing; "no encontré" no equivale a "no existe".
- No pude acceder al texto completo del ISR (403 en INFORMS y SSRN).

---

## Resumen de confianza de las cifras clave (para el redactor)

| Cifra | Fuente | Confianza |
|---|---|---|
| 24% abandonó ≥1 carrito en el trimestre por cuenta forzada; n = 4,384; EE. UU., 2022 | Baymard (artículo sobre invitado) | Alta (primaria, muestra declarada), declarativa |
| 18% (lista actualizada sep-2025) / 19% (n = 1,026) | Baymard | Media-alta; discrepancia de ola/fecha |
| 26% (2024/2025) | Statista, RetailBoss, LaunchMyStore | Baja: no confirmada en primaria |
| 42% de sitios interrumpen para sugerir cuenta; 47%/62%/44% invitado poco visible | Baymard benchmark | Media: cifras cambian por página; muestra no declarada |
| Estudio de checkout: 272 sesiones, 2,700+ problemas, 11,777 participantes en 9 estudios cuantitativos | Baymard | Alta como descripción de método |
| +58.08% registro relativo con solicitud temprana; sin efecto de ventas a corto plazo; más compras a largo plazo | Huang et al. 2021, ISR | Alta (peer-reviewed); detalles por verificar en el texto |
| ~20% DAU por mover el registro (Duolingo, 2017) y +8.2% de soft/hard walls | Entrevista First Round | Media-baja: sin método, sin línea base |
| Google One Tap/Reddit +185%, News Minute 8X | Google | Baja-media: casos seleccionados del proveedor |
| Pinterest +20% registros | Newsletter | Muy baja: disputada |
