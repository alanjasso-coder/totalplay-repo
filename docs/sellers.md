# Alta de sellers (registro y onboarding)

<!-- Seguimiento del frente de sellers del portal Marketplace: lo decidido, lo rechazado y lo abierto.
     Una decisión nueva entra con fecha y con quién la tomó. Una propuesta rechazada no se borra:
     queda en "Rechazado o cambiado" con el motivo, para no volver a proponerla sin un hecho nuevo.
     Fuente de cada dato: las transcripciones de fuentes/transcripciones/ (ver "Fuentes"). -->

**Diseño del flujo de registro:** Alan. **Landing y correos:** Beto y Jessica.
**Deciden:** Cristina (negocio de sellers) y Odilia (operación de la afiliación) definen reglas y
datos. Alex (Alejandro Serrano, producto Totalplay) decide qué se le pide a TI. TI (César, líder,
con Sheila y Hugo) tiene la última palabra técnica. Anabel (dirección) valida lo visual.
**Creado:** 2026-11-11, con las sesiones del 26 oct al 6 nov y el trabajo hasta el 9 nov.
**Estado:**
- La landing está entregada a TI.
- Los correos se entregaron a TI hacia el 11 nov, que los está revisando (Jessica, sesión del
  11 nov en `Presentación líderes 2026/transcripciones/`).
- El registro sigue el portal que ya construyó TI, con mejoras puntuales.
- Desde el 9 nov, la parte de Alan es el inventario de componentes del portal de Dev para el UI
  kit de Beto.
- **Paso 3, Documentos, en alta fidelidad (23 y 24 nov).** Está en el Figma «Portal de sellers» de
  Jessica (`0shmpyzTaVEg0duAzKitIF`, página «↳ Happy Path», sección `210:500`), con el grid y los
  componentes de la librería de Beto. Ver los changelogs del 23 y el 24 nov.
- **Revisión de la fase 1 del portal con Mariana (TI).** Estaba prevista para el 1 dic. Su resultado
  no está documentado.

---

## En una frase

Que un comercio (tienda, restaurante o servicio) se afilie a Totalplay Shop por su cuenta, desde la
landing hasta entrar a su tienda en Mirakl, sabiendo en cada momento qué le falta.

## Alcance

**Entra** (confirmado a Cristina el 26 oct): la experiencia del seller, es decir, la landing, el
registro, los documentos, el seguimiento de la afiliación y los correos de los eventos clave.

**No entra:** el CRM de afiliaciones, las vistas de Mesa de Control y de los demás roles internos,
Mirakl, el portal administrativo y el dashboard financiero. Del inventario de componentes queda
fuera también la plataforma del seller posterior a la afiliación («Mis negocios» y su menú lateral)
(9 nov).

---

## Reglas de negocio ya decididas

- **Plataformas.** Mirakl gestiona tiendas, productos, precios y ofertas, y es el último hito del
  alta. Salesforce Commerce es el front del Shop, con pedidos y pagos. El portal de afiliación y el
  CRM de sellers los construye TI con IA. El CRM junta las afiliaciones de la web, de la APK de
  regiones y de la app. El autorregistro nativo de Mirakl no se usa: el seller pulsa «Entrar a
  Mirakl» al terminar la afiliación (27 oct).
- **Identidad.**
  - La llave es el correo (27 oct).
  - Un usuario puede afiliar varios negocios (marcas), con el mismo RFC o con otros.
  - Acreedor = RFC. El número de acreedor lo da Gobierno de proveedores.
  - En Mirakl, una tienda es una marca, no un RFC: varias tiendas pueden compartir RFC (demo de
    Endomex, 27 oct).
  - Un administrador de grupo ve todas sus marcas (caso Alsea, 26 y 27 oct).
- **Modalidades.** El término lo propuso Jessica el 29 oct. Cara al seller no se dice «categorías»
  ni «verticales». Son tres:
  - Productos, que incluye supermercados y farmacias.
  - Restaurantes y On Demand, con entrega en menos de unos 60 minutos desde sucursal.
  - Servicios y experiencias, con entrega digital por código.

  A cada modalidad le corresponde un contrato, y el seller firma uno solo (3 nov). Servicios y
  experiencias se conserva en el diseño como opción futura (4 nov): su contrato está en preparación
  y Dev solo ofrece «Seller» y «Restaurante». Al registrarse se elige la actividad preponderante;
  las demás se agregan después, dentro del portal (Cristina, 3 nov).
- **Comisiones.** Van del 15 % al 25 %: productos al 15 % y restaurantes al 25 %. Deben verse con
  claridad (Cristina, 29 oct). Dev muestra «Comisión del 15 % + IVA» al enviar la solicitud.
- **Columna fija del proceso** (29 oct): Mesa de Control valida → contrato y, en paralelo, alta de
  acreedor con Gobierno de proveedores → creación de la tienda en Mirakl → productos. Fuera de ese
  orden, cualquier dato se puede pedir en cualquier punto anterior a Mesa de Control.
- **Catálogo al final.** El catálogo se carga después del alta, no durante la afiliación (Cristina,
  27 y 28 oct).
  - Restaurantes sube el menú en Excel, imagen o PDF, y un desarrollo lo transcribe (3 y 4 nov).
  - Catálogo solo valida que el archivo sea el correcto; los productos se aprueban en Mirakl.
  - Dev mantiene por ahora el Excel de productos en el registro de Shop (ver "Abierto").
- **Revisiones.**
  - Mesa de Control revisa documento por documento, con un motivo de su catálogo y un comentario.
    Compara el RFC capturado con la Constancia de Situación Fiscal (3 nov).
  - Gobierno de proveedores hoy solo puede rechazar, y su rechazo es definitivo (6 nov).
- **Puntos de ruptura** (29 oct): la firma del contrato, porque los grandes objetan cláusulas, y la
  carga del catálogo, que puede tardar hasta un año.
- **Público del autorregistro:** sellers medianos. Las marcas grandes entran por Comercial, que
  llena el flujo por ellas (29 oct).
- **Tienda oficial:** pide un mínimo de 50 productos, salvo para marcas. No es requisito para vender
  (27 oct).

## Decisiones sobre el registro (3 a 6 nov)

- **El set de datos de Dev se toma como definitivo**, porque ya se revisó con el equipo de Cristina y
  con Comercial (Alex, 3 nov).
- **Se sigue el portal de Dev, no el Figma de TI**, porque ese Figma se generó después del producto
  (Alex, 4 nov). Las mejoras de diseño se marcan en otro color para que TI valore rápido el retrabajo.
- **Tipo de persona antes del RFC.** El tipo de persona define la longitud del RFC; no se deduce de
  él (3 nov).
- **Datos fiscales a mano.** Régimen fiscal y uso de CFDI se filtran por tipo de persona (3 nov).
- **Código de verificación de 4 dígitos** (3 nov). La captura de Dev muestra 6 posiciones: falta
  confirmarlo con TI.
- **Una sola contraseña para el portal y para Mirakl.** Es un solo usuario y se entra con correo y
  contraseña, no con celular (3 nov). Hoy Dev no pide contraseña en el registro: la manda generada,
  por correo, al enviar la solicitud.
- **Integrador tecnológico.** Se pregunta una sola vez, en «tu negocio», con el catálogo de
  integradores de TI y el nombre, teléfono y correo del contacto del integrador. Al seller integrado
  le llega un video para generar su API key y el contacto de su ejecutivo (3 nov).
- **Tipo de cocina:** selección múltiple (3 nov).
- **Capacitación:** una galería de videos por paso (usuarios de Mirakl, catálogo, API key). Los
  videos todavía no existen (3 nov).
- **El correo es el primer dato del registro.** Con el código de verificación se detecta una
  afiliación guardada y se recupera, para no volver a llenar el paso 1. Lo implementa César
  (TI, 6 nov).

## Rechazado o cambiado

No se vuelve a proponer sin un hecho nuevo.

| Propuesta | Qué pasó | Quién y cuándo |
|---|---|---|
| Crear la cuenta (usuario y contraseña) al inicio y terminar la afiliación dentro del portal | **Rechazada.** No se crea usuario hasta terminar la afiliación, para no llenar Mirakl de usuarios abandonados. Solo se aceptó pedir el correo primero para recuperar el avance | César (TI), 6 nov |
| Prellenar los datos fiscales leyendo la Constancia | **Rechazada por costo:** el servicio de lectura se cobra | TI, vía revisión del 3 nov |
| Deducir el tipo de persona del RFC | **Cambiada:** se elige antes del RFC | 3 nov |
| Preguntar en qué apps de delivery vende (Uber Eats, Rappi) | **Rechazada:** no se mencionan otras plataformas | Cristina, 3 nov |
| Que la modalidad elegida en la landing llegue preseleccionada al registro | **No viable hoy:** el backend no la conserva antes de que exista el usuario. Los botones solo inician el registro | 3 nov |
| Mostrar el avance firma por firma del contrato | **No viable:** doc2sign solo dice si la firma está completa | 3 nov |
| Revisar productos en el portal de afiliación | **Cambiada:** el portal solo valida el formato del archivo y la aprobación es en Mirakl | 3 nov |
| Landing oscura | **Cambiada** a fondo blanco con un elemento de acento | Cristina, 28 y 29 oct |

## Estado por entregable (al 9 nov)

- **Landing de sellers.**
  - **Aprobaciones y entrega:** Cristina y Odilia la aprobaron el 3 nov y Anabel la validó. Se
    presentó a TI el 6 nov, que la entrega estática primero y configurable después.
  - **Contenido:** fondo blanco, comisiones visibles, preguntas frecuentes y un CTA de cierre
    después de ellas.
  - **Ubicación:** «Vende con nosotros» en el footer del Shop es obligatorio. Sustituye a la
    landing «Totalplay Restaurantes»; dónde vive al final lo decide marketing.
  - **Pendiente:**
    - imágenes reales (Selma);
    - testimonios reales, que se ocultan si no llegan;
    - la página de términos y aviso de privacidad de sellers: la diseña el equipo y el contenido lo
      dan Odilia y Comercial (el actual solo cubre restaurantes);
    - la analítica (TI revisa GTM/GA).
- **Correos al seller (20).**
  - **Lista:** en Notion, «Correos al seller · Alta de sellers».
  - **Copy y diseño:** el copy está cerrado y el diseño visual, comprometido con TI para el martes
    10 nov, se entregó hacia el 11 nov. Jessica añadió en el mismo Figma, para cada correo, el asunto sugerido,
    los campos personalizables, la URL de destino y el detalle del trigger. TI los está revisando.
  - **Maquetado:** lo hace José Luis Vega, con quien hay que revisar los diseños nuevos.
  - **Para TI:** el correo de bienvenida de Dev usa la plantilla de Restaurantes también con
    sellers de Shop, pide documentos que ya se subieron y manda la contraseña en texto plano.
- **Registro (wireframes).**
  - **Prototipo:** navegable, en Figma «Alta de sellers · Wireframes», con 6 pasos en escritorio y
    móvil.
  - **Dos versiones desde el 3 nov:** una alineada al set de datos de Dev y la propuesta paso a paso.
  - **Lo rechazado:** el 6 nov se rechazó el núcleo de la propuesta paso a paso (cuenta primero).
  - **Flujo vigente:** FigJam, sección «v5» (5 nov).
- **Inventario de componentes de Dev (desde el 9 nov).**
  - **Para qué:** Alan inventaría los componentes del portal de Dev para que Beto comparta con
    desarrollo un UI kit coherente con la landing.
  - **Dónde vive:** el reparto es una matriz compartida, la base de Notion «Alta de Sellers ·
    Inventario de componentes de Dev (UI kit)».
  - **Reparto:**
    - Alan: componentes que faltan, diferencias con Dev y bloqueos funcionales.
    - Beto: cobertura en Shop — Components, masters y estados de cada componente.
  - **Evidencia:** [inventario-componentes-dev.md](../portal-web/60-sellers/inventario-componentes-dev.md).

## Abierto

| Tema | Quién lo cierra |
|---|---|
| Catálogo de motivos de rechazo de Mesa de Control y línea de tiempo del estatus. Dev muestra 4 etapas y negocio pidió 9 | CRM (Raúl) |
| Flujo de «aclaración» de Gobierno de proveedores, que hoy no existe. César lo revisará internamente | TI (César) |
| Vistas por rol y usuarios de prueba (Mesa, Catálogo, Comercial) para revisar el flujo completo. Diseño sigue sin acceso completo al portal | TI; César propone una sesión |
| Longitud del código de verificación: 4 dígitos (revisión del 3 nov, `otp-code` de Shop) o 6 (captura de Dev) | TI |
| El Excel de productos sigue obligatorio en el paso 1 de Dev, contra el acuerdo de negocio de cargar el catálogo al final | Cristina con TI |
| Catálogo de Shop: cargarlo en el portal o directamente en Mirakl. Odilia no se opone a quitar el paso | Negocio |
| Tres modalidades en el diseño frente a dos tipos en Dev | Cristina y Alex |
| Qué pasa con un integrador que no está en la lista, y límite de tipos de cocina | TI |
| Regímenes fiscales que faltan (5 por tipo de persona), porque Mirakl no los devuelve | TI, que dijo que los carga |
| Varias marcas y RFC con un solo correo, y administrador de grupo. No tienen pantalla hasta cerrar el modelo usuario → acreedor (RFC) → comercio → sucursal | Cristina y Odilia |
| Contenido legal de Shop: términos de sellers y contrato de Shop | Odilia, Cristina y Comercial |
| Afiliación desde la app de ventas (geografías) | Sin fecha |
| Gestor de contenidos para no depender de TI y dominio propio para el portal de afiliación (Alex, 3 nov) | Herramienta sin definir |

## Dónde vive el trabajo

- **Figma «Alta de sellers · Wireframes»** (`64kbQlQGIybxh82FEPTPFa`, en los borradores de
  Multiplica de Alan): el prototipo navegable.
- **Figma «Sellers»** de Beto y Jessica (`2NzMBuJHrpQgSGhs1hW6lb`): la landing.
- **FigJam «Scratchpad del sprint»** (`xdXZPedLkF2EelrSyUwPVK`):
  - flujos v2 (`505:20128`), v4 (`564:21979`) y v5 (`676:13929`), que es el vigente;
  - el inventario de datos a solicitar (`564:21755`);
  - la auditoría del portal de Dev, con 74 capturas (`655:13870`).
- **Notion:**
  - «Correos al seller · Alta de sellers», en el teamspace «Sede de Totalplay Go»;
  - «Alta de Sellers · Inventario de componentes de Dev (UI kit)».
- **Portal de Dev:** `portal-sellers-dev.totalplay.com.mx`.
- **Este repositorio:**
  - `portal-web/60-sellers/doc sellers/`: los flujos V1 y V2 de Marilú y los correos que mandó Odilia.
  - `portal-web/60-sellers/capturas pantalla de maillings/`: 19 correos del Figma Make del equipo.
  - [investigacion-mirakl-onboarding.md](../portal-web/60-sellers/investigacion-mirakl-onboarding.md): la
    investigación de Mirakl (27 oct).
  - [comparacion-dev-vs-v2.md](../portal-web/60-sellers/comparacion-dev-vs-v2.md): la comparación del 28 oct, en
    parte superada.
  - [inventario-componentes-dev.md](../portal-web/60-sellers/inventario-componentes-dev.md): el inventario de
    componentes (9 nov).

## Fuentes

Las transcripciones están en `fuentes/transcripciones/`. En ellas, Alan aparece como «Jeremy».

| Fecha | Sesión | Archivo |
|---|---|---|
| Lun 26 oct | Proceso de alta de sellers, con Odilia | `2026-10-26_proceso-de-alta-de-sellers.txt` |
| Lun 26 oct | Revisión del portal | `Revisión Avance Portal Web Público Transcript (1).txt` |
| Mar 27 oct | Daily de diseño y sellers | `Sistema de diseño y Sellers Transcript.txt` |
| Mar 27 oct | Revisión del portal | `Revisión Avance Portal Web Público Transcript 27:10:26.txt` |
| Mié 28 oct | Revisión del portal | `Revisión Avance Portal Web Público Transcript 28:10:26.txt` |
| Jue 29 oct | Daily | `2026-10-29_daily-tp-pd.txt` |
| Jue 29 oct | Revisión del portal | `Revisión Avance Portal Web Público Transcript 29:10:26.txt` |
| Mar 3 nov | Revisión del portal | `Revisión Avance Portal Web Público Transcript3:11:26.txt` |
| Mié 4 nov | Revisión del portal | `Revisión Avance Portal Web Público Transcript4:nov:26.txt` |
| Vie 6 nov | Revisión con TI del portal de afiliación y del CRM de sellers | `Revisión de avance y pendientes Portal _ Transcri6:11:26.txt` |
