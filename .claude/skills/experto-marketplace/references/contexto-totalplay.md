# Contexto Totalplay: el portal web de Marketplace

Lee este archivo antes de dar cualquier recomendación sobre el portal de Totalplay. Define qué pidió
dirección, qué está fuera de alcance y qué reglas de negocio no se pueden ignorar. Cada dato lleva su
fuente; lo que dice "transcripción" viene de una grabación automática con errores y con hablantes sin
identificar, así que trátalo como "lo que se dijo", no como decisión firmada.

**Actualizado:** 2026-10-14.

## Contenido

1. Qué es el portal
2. Qué pidió dirección (alcance)
3. Objetivos de negocio
4. Reglas de negocio que no se pueden romper
5. Gaps abiertos que tocan el portal
6. Personas y perfiles
7. Cómo se trabaja (cadencia, entrega, pruebas)
8. Quién es quién

---

## 1. Qué es el portal

Fuente: sesión "Avances y Prioridades Célula", 13 oct 2026 (`fuentes/transcripciones/`).

- Tienda web pública de Marketplace, **ya publicada y visible para clientes**, aunque todavía sin
  comunicación ni campañas ("nadie se entera que tenemos esto").
- La construyó el equipo de TI de Totalplay **con IA**. La instrucción original (de Eduardo) fue
  hacer "algo muy semejante a Amazon" y el resultado es casi un clon de Amazon: estructura de home,
  módulos, tipografía.
- **No se basa en la app actual ni en el rediseño de Hibrids.**
- TI tiene un Figma de base, desactualizado; los cambios los hace directamente en código con IA.
- **Catálogo:** todo el Marketplace salvo restaurantes. Incluye entrega express y programada,
  productos digitales, productos internacionales, servicios y on-demand. Hay tiendas oficiales.
- **Cuentas:**
  - Quien no es cliente Totalplay se registra con su teléfono y se crea un usuario **sin vínculos**:
    no existen familia, hogar ni invitados.
  - El cliente Totalplay inicia sesión "igualito que en la app": el sistema le muestra sus cuentas
    (contratos) activas y tiene que elegir una para entrar.
- **Analítica:** Google Tag Manager y GA4 todavía no están instalados en todas las páginas. Después
  vendrá Google Shopping (feed diario de precio e inventario).
- **Plan de tráfico:** accesos directos, banners y carruseles desde el sitio de Totalplay hacia la
  tienda, en cuanto "ya no se vea tan Amazon y funcione".

Problemas mencionados en la sesión (sin validar todavía):
- Login y registro "muy mejorables". En la selección de cuenta Telco casi no se ve qué cuenta quedó
  marcada; dirección sugirió que la cuenta viniera preseleccionada.
- A un usuario que no es cliente se le muestran datos de Telco vacíos, como si se hubiera mezclado
  algo de Mi Totalplay.
- Buscador con forma de Amazon pero "por dentro no tiene nada"; doble buscador en tiendas oficiales.
- Filtros del listado "un relajo"; atributos y facetas mal configurados.
- Botones y carrito que se mueven al hacer scroll.
- Página de direcciones difícil de leer; Mis pedidos y Mi cuenta por revisar.
- Modales con poco contraste, textos en verde fluorescente, tipografía pequeña, opciones repetidas.
- Footer con enlaces cuyo contenido no se ha revisado.
- URLs poco amigables (ejemplo citado: "SF Total Play Mall Hogar").

## 2. Qué pidió dirección (alcance)

Fuente: sesión del 13 oct.

**Sí:**
- Usabilidad que **impide o frena la compra**. La meta es que "cualquier persona que entre pueda
  navegar y comprar". Lo demás se prioriza después.
- **Propuestas concretas y "masticadas"** que TI pueda aplicar sin inventar. "No me sirve que me
  digan: no está claro."
- "Tropicalizar": que se sienta Totalplay y no Amazon (banners y contenido estático los hace el equipo
  creativo).
- Trabajar por partes, empezando por login.

**No (por ahora):**
- Alinear el portal al diseño de la app. Se mantiene la línea visual actual.
- Cambiar la estructura de módulos del home. Se decide después con datos de Analytics.
- Reportar fallas funcionales que ya conocen (carrito que no persiste, error al agregar al carrito).
  Las pruebas funcionales son de sistemas; lo que no funciona se levanta como incidencia aparte.
- Cambios por gusto.

**Riesgo señalado por el líder de diseño:** la copia de Amazon es tan evidente que hay riesgo
reputacional ("nos pueden funar"). Dirección lo dejó para después. Si una recomendación reduce ese
parecido sin tocar la estructura, menciónalo como beneficio adicional.

## 3. Objetivos de negocio

| Objetivo | Fuente |
|----------|--------|
| Que cualquier visitante pueda navegar y comprar (conversión y adopción rápida del sitio) | Sesión 13 oct |
| Llevar tráfico desde el sitio de Totalplay y, después, Google Shopping | Sesión 13 oct |
| Medir con GA4 qué módulos funcionan antes de cambiarlos | Sesión 13 oct |
| Captar personas que no son clientes con campañas como Buen Fin y Hot Sale | Sesión 8 oct (contexto app); `docs/perfilamiento-progresivo.md` |
| Colocar crédito: que Préstamo Totalplay se use como método de pago | `docs/business.md` (modelo de monetización) |
| Competir por el hábito de pago digital frente a OXXO, Banco Azteca y Mercado Pago (multihoming) | `docs/business.md` |

Datos de negocio disponibles (son del **research de la app**, no del portal web; úsalos como contexto
de marca y comportamiento, no como métricas del portal):
- Marketplace dentro de la app: 7.6% del uso; 65% de los participantes no le ve valor.
- La app tiene 48.24% de adopción mensual sobre ~5 millones de cuentas, pero uso esporádico.
- Más del 50% percibe la app como lenta.
- Ojo: `docs/business.md` dice que "92.6% de las interacciones" están en Pago (22.4%) y TV (20.9%),
  y esas dos cifras no suman 92.6%. No cites ese porcentaje sin verificarlo en la fuente.

## 4. Reglas de negocio que no se pueden romper

| Regla | Fuente | Qué significa para una recomendación |
|-------|--------|---------------------------------------|
| **No hay compra sin cuenta** | Sesión 8 oct | No recomiendes compra como invitado tal cual, aunque sea buena práctica. Propón la versión compatible (registro mínimo dentro del checkout, sin salir del flujo) y deja la decisión explícita a negocio. |
| Préstamo Totalplay solo se muestra a clientes identificados y elegibles | `docs/prd.md` M-06; `CLAUDE.md` | Nunca recomiendes mostrar el Préstamo a quien no es cliente o no es elegible, ni siquiera como "teaser" engañoso. |
| No depender solo de OTP para el acceso | `CLAUDE.md`; gap N-01 | Si propones simplificar el acceso, no lo reduzcas a solo código por SMS sin mencionar el riesgo de fraude (SIM swapping). |
| Regla de catálogo de la app: sin ubicación solo tiendas nacionales (Multistore); con ubicación, también express y delivery a 4 km | Sesión 8 oct (app) | Para el portal web **no está confirmado**; pregúntalo antes de usarlo. |
| El registro se pide al agregar al carrito (comportamiento actual del portal) | Sesión 13 oct ("habíamos dicho que le vamos a dejar") | La frase es ambigua: puede que ya se haya decidido mantenerlo. Si propones moverlo al checkout, márcalo como decisión de negocio pendiente (gap N-16). |

## 5. Gaps abiertos que tocan el portal

Detalle en `docs/gaps-rediseno.md`. Los relevantes para login, registro y compra:

- **T-09** Identificador del usuario: teléfono o correo.
- **T-10** En la beta web, un registro con correo vinculó el contrato de otra persona.
- **T-11** Usuario ya registrado: la beta dejó correr el registro en lugar de mandar a iniciar sesión.
- **T-12** Cliente que cambió de teléfono: cómo vincula su contrato.
- **N-01** Método de autenticación (OTP vs Passkeys). El más importante.
- **N-04 / N-24** Autorización de pago y reconocimiento facial en compras mayores a $2,500.
- **N-05** Cobro de un carrito con varios vendedores (multicaptura).
- **N-13** Nombre y narrativa de las cuentas: "cuenta Totalplay" (ligada al contrato, Mi Totalplay)
  vs "cuenta digital" (identidad de la persona). En el portal, el cliente elige "cuenta" y eso puede
  confundirse con su contrato. Revisa siempre cómo se nombra.
- **N-16** Momento del registro para comprar: al agregar al carrito o al pagar.
- **N-22** Orden de pasos del registro y del login.
- **N-27** Recuperación de acceso sin depender solo de OTP.

### Tensiones que encontró la investigación (para llevar a negocio, no resueltas)

- **Google Shopping contra "no hay compra sin cuenta":** las políticas de Google Merchant Center no
  permiten pedir cuenta para ver productos o precios y exigen poder comprar al precio del feed sin
  inscribirse en una membresía. Falta confirmar si la cuenta obligatoria al pagar, o un precio especial
  para clientes, choca con eso. Ver `estandares-ux-ecommerce.md`.
- **Acceso solo con código por SMS:** NIST SP 800-63B-4 (2025) clasifica el SMS como factor
  "restringido" y pide ofrecer una alternativa más fuerte. Refuerza el gap N-01.
- **Quién es el "proveedor" ante el consumidor** en el marketplace (Totalplay, el vendedor o ambos):
  define quién responde por información, garantías y devoluciones. Validar con jurídico. Ver
  `legal-mexico.md`.
- **Préstamo Totalplay:** el reglamento de la ley de protección al consumidor pide mostrar el CAT en
  operaciones a crédito. Falta saber qué entidad otorga el crédito, porque eso cambia qué reglas
  aplican. Ver `legal-mexico.md`.

## 6. Personas y perfiles

**Perfiles que importan en el portal** (para revisar la narrativa de identidad en cada paso):
- **Visitante sin sesión:** navega y agrega al carrito; se le pide cuenta para comprar.
- **Cliente nuevo:** no es cliente Totalplay; se registra con su teléfono; usuario sin vínculos.
- **Cliente Totalplay con una cuenta activa.**
- **Cliente Totalplay con varias cuentas activas** (hay usuarios con 3 a 5 contratos, sesión 9 oct).
- **Usuario ya registrado** que intenta registrarse otra vez.

**Personas de research** (`docs/business.md`): Luis Fernández, "Explorador Digital" (31 años, compara
antes de contratar, quiere claridad de precios y comprar online sin fricción) es la más cercana al
cliente nuevo del portal. Natalia, "Pagadora pragmática" (quiere resolver en 2 toques), representa al
cliente Totalplay que entra con prisa.

## 7. Cómo se trabaja

Fuente: sesión del 13 oct.

- **Revisión diaria de 5 a 6 pm** desde el 14 oct. Dirección prioriza cada hallazgo (1, 2, 3…) y lo
  reparte entre sistemas, configuración de catálogo, contenido y técnica. Sistemas implementa, prueba
  y avisa; diseño valida que quedó como se pidió.
- **Formato de entrega:** como TI construye con IA, cada cambio se entrega como **instrucción clara
  para su IA**, por pieza, con apoyo visual solo cuando haga falta. El líder de diseño acordará el
  formato final con la diseñadora de TI.
- **Registro de hallazgos:** Notion (base de datos). Mientras no esté conectado, `portal-web/hallazgos.csv`
  en este repo.
- **Pruebas:** con cuenta real (teléfono propio). Pedidos: con tarjeta propia y se cancelan, o en
  tiendas de prueba coordinadas con el equipo de pedidos para ver todos los estados. Al 13 oct se
  acordó llegar hasta el checkout sin pagar.

## 8. Quién es quién

Los hablantes de la sesión del 13 oct casi no están identificados; las atribuciones son aproximadas.

- **Dirección** (en la sala): fija prioridades y decide el orden de los hallazgos.
- **Producto / Marketplace:** Alejandro Serrano.
- **Técnica:** Rafa (URLs amigables, Analytics, Tag Manager).
- **Catálogo y contenidos:** Cristina; **configuración de catálogo y filtros:** Nayeli.
- **Pedidos y tiendas de prueba:** equipo de Jorge.
- **TI:** construye el portal; tiene una diseñadora que hace la base en Figma.
- **Equipo de diseño (Multiplica):** Iván López (líder), Beto Montoya (design system), Jessica Tavira
  (catálogo y navegación), Alan Jasso (login y registro). El equipo diseña; no programa.
