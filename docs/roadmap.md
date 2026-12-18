# Roadmap

<!-- Planificación de fases de desarrollo. No es un calendario con fechas exactas,
     sino una guía de prioridades.
     Actualizar cuando algo pase de una fase a otra, o cuando se redefinan las prioridades. -->

## Foco actual (desde 2026-10-13): portal web Marketplace

**El rediseño de la app pasó a pausa y el equipo trabaja al 100 % en el portal web Marketplace**
(Totalplay Shop, `totalplayshop.mx`), ya publicado y abierto al público. Lo construyó Sistemas (TI)
con IA tomando Amazon como modelo; no parte de la app actual ni del rediseño de Hibrids. Lo que pide
dirección es arreglar la usabilidad que bloquea la conversión, "que cualquiera pueda navegar y
comprar", conservando la línea visual del portal (no se alinea al diseño de la app) y adaptándola a
Totalplay. Los bugs funcionales los prueba Sistemas; lo que está roto se reporta como incidente.

**Cómo se trabaja:** el equipo (lo lidera Iván López, con Beto, Jessica y Alan) recorre el portal y
documenta cada mejora como una ficha en Notion (base "Recomendaciones Diseño"): qué pasa y dónde,
qué debe pasar, qué no debe cambiar y criterios de aceptación, con capturas y sin enlaces, porque el
texto se copia a Jira. La ficha avanza de *Para revisión UX* (Iván) a *Para priorización* y a *Lista
para desarrollo*, y de ahí sale el ticket de Jira. Dirección (Anabel) prioriza y asigna dueños en la
revisión diaria de las 5 pm. Lo que impide comprar es hipercrítico: va a Notion con prioridad máxima
y se avisa a Cristian en el momento. Así se trabajó hasta noviembre. En diciembre la entrega cambió:
ver «Cambios desde el 2026-11-24».

**Cambios desde el 2026-11-03:**

- **Quién dirige.** Iván López no participa en las revisiones desde el 3 nov, por una pausa por un
  tema administrativo. Alex (Alejandro Serrano, producto Totalplay) conduce las revisiones y decide
  qué se le pide a TI. El 4 nov dijo que está entrevistando product owners.
- **Cómo llegan las fichas a Jira.** Odilia pasa ella misma las fichas de Notion a Jira (28 oct).
- **Cómo se entrega a TI.** TI no tiene acceso a Notion, así que se le entrega por Figma o por Jira
  (6 nov).

**Cambios desde el 2026-11-24 (estado al 2026-12-09):**

- **Quién coordina.**
  - **Jorge Castillo (Jorge Hashley Castillo Pérez) es el product owner de la célula de diseño.**
    Aparece en el equipo desde el daily del 24 nov. Ese día Jessica lo planteó como «nuestro
    product owner de la célula» y primer punto de contacto, porque «nacimos sin un product owner»:
    las solicitudes de Rafa, Cris y Anabel llegan a él y no a Beto, Jessica o Alan, y él las
    aterriza y las canaliza antes de que lleguen al equipo. Él aceptó ese papel en la misma sesión.
    El 15 dic se presentó con ese rol ante Alex y Odilia (sesión «Flujo de trabajo | Brief PLP»), y
    en la transcripción nadie lo objeta.
  - **Qué le toca**, según el flujo de trabajo que propuso el 15 dic (propuesta en revisión, no
    proceso aprobado):
    - levantar el requerimiento cuando el negocio expresa una necesidad;
    - armar el backlog ya estructurado, la estrategia, el mapeo de actores y el cronograma;
    - hacer el brief del proyecto;
    - revisar y consolidar el prototipo;
    - dar seguimiento al desarrollo una vez que se suben los tickets a Jira.
    - Además organiza el plan semanal del equipo y las sesiones con Totalplay.
  - **Qué no le toca.**
    - Alex sigue decidiendo qué se le pide a TI.
    - La aprobación del diseño es de Anabel (Alex lo dijo el 15 dic).
    - Odilia, de producto Totalplay, hace las historias de usuario, las reglas de negocio, los casos
      de uso y el mapeo del impacto en sistemas, y sube los tickets a Jira. Jessica la describió el
      24 nov como Product Owner y a Adrián como su PMO («si no me equivoco»): no está confirmado.
    - Jorge y Odilia son dos roles distintos. Jorge es PO de la célula (el equipo de diseño) y
      Odilia es de producto del lado de Totalplay.
  - **Lo que no consta:** un nombramiento por escrito, su cargo formal y a quién reporta.
    Ver «Lo que NO se sabe».
  - En la revisión de páginas de categoría del 8 dic participó Adrián (Gerardo Adrián Pulgarín
    Cantú, de Totalplay). Pidió homologar la experiencia de la web y de la app.
- **Cómo se entrega.** Las fichas de Notion ya no son la vía principal:
  - El plan de pago de Notion terminó el 27 nov. La cuenta nueva está a nombre de Alex y pide
    verificación en dos pasos (7 dic).
  - Las páginas de categoría se entregan en Jira, como un ticket sintético dividido en 16
    componentes, con un Google Doc que enlaza a Figma. Lo sube Odilia, porque Jorge no tiene acceso
    a Jira (sesión con UX del 8 dic).
  - Una incidencia es un ticket con captura y la corrección esperada. UX prefiere enlaces a Figma.
  - Las historias de Jira son cortas: una por componente, con las reglas en Figma (7 dic).
  - No hay un proceso acordado de punta a punta entre producto, Odilia, QA y diseño (daily del
    9 dic).
- **UX de Totalplay.** Ana Ceci Meza es la gerente de la web de Marketplace. Su equipo hace el front,
  con desarrolladores propios. El 8 dic, con Daniela Fernández y Francisco Ruiz, se acordó:
  - su librería es el núcleo del design system, y «Shop — Components» de Beto es una extensión;
  - los componentes se nombran en inglés, en kebab-case;
  - Beto y Daniela tienen una sincronía semanal del design system.
- **Page Designer (Salesforce).** Lo explicaron Adair González y Adriana Sánchez, de TI de commerce,
  con Nallely, que lo opera (8 dic):
  - Solo publica la imagen tal como se sube, los textos, la URL de destino y el orden de los
    bloques. No limita medidas, no recorta y no tiene versiones para móvil y escritorio. Hay páginas
    de Home, Categoría y Tienda.
  - Todo lo demás (responsivo, header, filtros, botones, sidebar) es del front del equipo de Ana
    Ceci, no de TI de commerce.
  - La web usa los mismos servicios que la app. Por eso lo que ya existe en la app sale rápido, y
    lo nuevo tarda más.
  - **Flujo de desarrollo:** Jira → repositorio → preprod (espejo de producción, sin compra), que
    validan QA y negocio → despliegue nocturno.

**Prioridades (revisión del 2026-10-22, Anabel; sellers ampliado en la planning del 2026-10-26;
estado al 2026-11-09):**

1. **Sellers.** El detalle (decisiones, propuestas rechazadas, pendientes y fuentes) está en
   [sellers.md](./sellers.md).
   - **Landing.** Era la prioridad 0. Está cerrada: Cristina y Odilia la aprobaron el 3 nov y
     Anabel la validó. Se presentó a TI el 6 nov. Faltan imágenes, testimonios reales y la página
     legal.
   - **Registro y onboarding.** Es la prioridad 1, desde el 26 oct. Desde el 3 nov sigue el set de
     datos y la interfaz del portal que ya construyó TI, con mejoras marcadas aparte. El 6 nov TI
     rechazó crear la cuenta del seller antes de terminar la afiliación.
   - **Correos al seller (20).** Su diseño visual estaba comprometido con TI para el 10 nov.
2. **Navegación del marketplace y checkout:** categorías/PLP, PDP y tiendas oficiales, más el
   checkout, porque Anabel todavía no conseguía completar una compra. Acordado del 26 al 28 oct:
   - **Páginas de categoría** al modelo de Amazon: siempre son una PLP y pueden sumar módulos
     configurables. Se aprobaron el 27 oct, con carruseles personalizados de Einstein y un
     carrusel de marcas.
   - **Página de tienda:** sin variantes para tiendas con pocos productos, porque la tienda oficial
     pide 50 productos salvo las marcas. Lleva espacios patrocinados.
   - **Filtros:**
     - Los de búsqueda deben ser los mismos que los de categoría. Hoy la búsqueda ignora la
       configuración de Nayeli; Cristina lo calificó de incidencia.
     - Las especificaciones del seller no son filtros: se quedan en la PDP.
   - **PDP:** hay que homologar los atributos que muestra la PDP en web y en app.
   - **Páginas de categoría por nivel (24 nov, Jessica):**
     - **Nivel 1:** accesos a subcategorías con promo, módulos de productos, tiendas y marcas, y
       carruseles de Einstein. Sin filtros laterales.
     - **Nivel 2:** botones de la subcategoría siguiente y filtros generales (precio, entrega, marca).
     - **Nivel 3:** es casi una PLP («Resultados para…»), con filtros específicos.
     - **Más allá del nivel 3:** PLP o refinamiento. El nivel 4 es solo una excepción (autos, quizá
       tecnología).
     - **Alcance:** solo los niveles de la CLP, no la PLP ni la PDP.
     - **Reparto:** Moda (Jessica, ejemplo de referencia), Hogar y Outlet (Beto), Belleza (Alan).
     - **Archivo:** todo vive en el Figma «Navegabilidad» (`MWkhxOKC4UyTPqy5XH61sA`), una página por
       categoría.
     - **Orden:** primero escritorio y después móvil.
     - **Presentación:** el 25 nov a las 10 am.
     - **El árbol de categorías** está en `portal-web/10-catalogo-y-categorias/paginas-de-categoria/`.

   Jessica escribe los tickets de PLP, PDP y tienda con sus variantes responsivas. Según Cristina
   (daily del 29 oct), lo que más duele es el checkout (tarjetas guardadas) y el login. Por eso,
   al cerrar las páginas y la landing, el foco pasa a **checkout y login** (indicación de Anabel).

   El 4 nov se definieron las reglas de la etiqueta «promo exclusiva» en home, CLP, PLP, PDP y
   carrito. En checkout no lleva etiqueta, y en la app se pospone porque los espacios de
   desarrollo de Buen Fin ya están llenos.
3. **Después: Mi cuenta y login/registro.** Base acordada el 2026-10-21: el flujo de login del
   rediseño de la app, paso a paso, vestido como la web actual. Lo que salga en la web aplicará
   también a la super app, y se valida con Seguridad de la Información (DSI) y Sistemas. Las dudas
   abiertas están en [Dudas abiertas – Login y registro (web y app)](../portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md).
   Una excepción, acordada el 2026-10-26: el **paso de dirección del registro** se atiende ya,
   porque bloquea la compra, sin tocar el resto del flujo de login (ver "Frentes de Alan"). El
   5 nov Dirección General iba a enseñar el portal a Presidencia, lo que podía traer cambios en
   login y home. Su resultado no está documentado.

**En qué se trabaja en diciembre (al 2026-12-09):** no hay una priorización formal nueva. Según el
daily del 7 dic, Anabel puso como prioridad mejorar los componentes de crédito, y el foco de diseño
es la PLP.

- **Páginas de categoría (CLP).**
  - **Plantilla predeterminada** (27 nov): árbol, facetas, carruseles de Einstein y marcas
    destacadas.
  - **Hechas:** Moda (Jessica, la de referencia) y, de Alan, Belleza y Bebés en escritorio, tablet
    y móvil. También de Alan, Tecnología y TV y Video en escritorio, con dos juegos de medidas: las
    del manual de Page Designer (`portal-web/10-catalogo-y-categorias/manual-page-designer-clp.pdf`) y las nuestras. Hogar y Outlet eran de Beto;
    su estado no consta en este repositorio.
  - **Imágenes para producción:** el paquete de Tecnología, el banner genérico y las tiendas
    oficiales a 385×209, en `portal-web/10-catalogo-y-categorias/paginas-de-categoria/`.
  - **Revisión con Anabel (2 dic):** el correo semanal de Jorge la da por validada, pero no hay
    transcripción.
  - **Doc «Inconsistencias · CLP»** (3 dic): 11 decisiones pendientes y 8 correcciones. Falta decidir
    los 8 filtros de las secciones de referencia.
  - **Revisión del 8 dic** (sin grabar; fuente: notas de Alan en FigJam): Adrián pidió homologar la
    web y la app. Odilia confirmó por WhatsApp el cambio que pidió Anabel en las categorías hermanas
    del sidebar, y Jorge quiere documentarlo antes de tocar el diseño.
  - **Banners demasiado altos:** es una queja recurrente. Hay que acordar un rango de altura con el
    desarrollador del front de Ana Ceci; lo lleva Beto en la sincronía con UX.
  - **Preprod (27 nov):** la única diferencia visible con producción es la barra secundaria de
    categorías, que muestra las hermanas y no el nivel 2 del árbol. Es la incidencia 1 del doc
    «Incidencias preprod TotalplayShop». Detalle en
    `portal-web/10-catalogo-y-categorias/paginas-de-categoria/2026-11-27_revision-preprod-categorias-contra-lo-solicitado.md`.
- **PLP.** Es el siguiente foco.
  - Primero se homologa la nomenclatura: PLP, SLP (resultados de búsqueda) y página de tienda.
  - **Orden:** Jessica actualiza la matriz de componentes (home → CLP → PLP), Beto cura los
    componentes y después Alan actualiza los responsivos de la PLP.
  - Falta la capa de negocio. Jorge busca una sesión con Cristina y Nallely.
- **Login y registro.** Se retomó el 24 nov.
  - **Dos versiones**, para presentarlas a negocio el 25 nov. El resultado no está documentado.
    - A: mejora de UX, la recomendada. Es el primer paso hacia un solo acceso para Mi Totalplay,
      Shop y la app.
    - B: el flujo de producción vestido con «Shop — Components».
  - **Auditoría de Alan:** datos mínimos del registro y condiciones del registro progresivo.
  - **Medición (Diego Díaz, 7 dic):** la web no mide login ni registro. Google Analytics solo mide
    la conversión (producto, carrito y compra). Datadog, que puso Sistemas, podría tener datos.
    Diego puede armar una muestra de 3 meses del flujo que defina Alan.
  - **Cristina (7 dic):** teléfono y OTP, como se planteó al principio, y no pedir el registro al
    agregar al carrito. Sobre pedir también el correo: «ustedes propongan». Lo del OTP choca con el
    aviso de Seguridad de la Información de no depender solo del OTP. Detalle en
    [Dudas abiertas – Login y registro (web y app)](../portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md).
  - **Pruebas de cliente nuevo:** hace falta borrar los teléfonos de prueba (Sheila).
  - **Auditoría en producción (17 dic).** No llegó la telemetría y se volvió a recorrer el flujo en
    producción: login, compra con login, registro hasta el formulario y Mi cuenta, en escritorio y
    celular. 20 hallazgos, 1 🔴: el límite de 3 códigos al día deja sin salida. El login **ya no pide
    contraseña**: entra solo con el código por WhatsApp. Se sigue eligiendo cuenta aun con una sola.
    El registro no se completó por falta de un número de prueba. Detalle en
    [Auditoría experta · acceso y compra](../portal-web/30-acceso-y-cuenta/auditoria-experta-acceso-y-compra.md)
    y en el FigJam «Auditoría experta · acceso y compra en producción» (`eH03dJnjau0Jwc2WFo0AfA`); el tablero también está
    en el «Scratchpad del sprint», zona 30.
- **Préstamo Totalplay (discovery de crédito).** Es un encargo de Alan. Lo lleva toda un área de
  crédito de Totalplay. Roberto no es su dueño: ve los plazos fijos y la relación con los bancos
  (Alex, daily del 15 dic; el 7 dic se había dicho que sí era Roberto). Reglas que dio Cristina el 7 dic:
  - Es solo por invitación, para clientes Telco con al menos 6 meses. El monto preaprobado va de
    2,000 a 40,000 pesos, con excepciones.
  - Se activa en la app, con INE y reconocimiento facial.
  - Un pago con préstamo de más de 2,000 pesos se aprueba con la cara.
  - **Bug:** el 7 dic la web dejó a Cristina comprar con préstamo sin pedir biometría. Ella lo
    calificó de error. No consta que se haya reportado a TI.
  - **Cuentas de prueba:** Jorge pidió no buscarlas todavía con QA (9 dic).
  - **Sesión con Cris y Roberto (16 dic, «Financiamiento y experiencia de compra»).** Lo dicho,
    sin interpretar, está en
    [`fuentes/transcripciones/2026-12-16_financiamiento-y-experiencia-de-compra.txt`](../fuentes/transcripciones/2026-12-16_financiamiento-y-experiencia-de-compra.txt)
    (ya está en el repo desde el 17 dic). Lo que cambia para el diseño:
    - **Prioridad de los medios de pago:** al cliente con préstamo se le muestra primero el Préstamo
      Totalplay. El botón de Banco Azteca va en segunda posición y solo sale en el checkout, nunca
      en la PLP, la CLP ni la PDP (según la grabación, que confunde el nombre del banco). Los pagos
      fijos con tarjeta son para cualquiera. Al que no es cliente Telco solo se le ofrecen los pagos
      fijos: ofrecerle préstamo ni está planteado.
    - **Plazo por defecto:** el más alto al que tenga acceso el producto o el pedido. El préstamo solo
      tiene 3, 5 y 7 plazos.
    - **Onboarding:** el biométrico facial, la INE y el contrato no se pueden quitar (regulación). El
      orden y el cómo se pueden proponer, y el área de crédito los valida. En la app no se pide
      biométrico por debajo de 2,000 pesos; la web no tiene proveedor de biométrico y manda a la app.
    - **Lo que Cris espera la semana siguiente:** el journey completo de cómo se muestran pagos fijos
      y préstamo, del home al checkout, para Telco y no Telco, antes que mejorar la activación.
    - El resto (cifras que dio Cris de memoria, oferta que se retira, quién sabe qué, cuentas de
      prueba, y los plazos fijos con tarjeta) está en
      [`discovery-login-registro-y-credito.md`](../portal-web/30-acceso-y-cuenta/discovery-login-registro-y-credito.md).
- **Servicios y salud.**
  - **Servicios → Experiencias:** en el taller del 2 dic se presentó el benchmark en FigJam. Anabel lo
    puso como prioridad secundaria. La categoría pasará a llamarse «Experiencias», y el dueño de
    servicios pidió empezar por Sportium. El Excel del taller de septiembre está en `portal-web/70-experiencias-y-salud/`.
  - **Prototipo Experiencias › Deportes › Sportium (10 dic):**
    - Está en Navegabilidad (`MWkhxOKC4UyTPqy5XH61sA`), página «🖍️ UI caos de uso», frame
      «Sportium» (`1179:32799`), debajo del board de TV y Video (`679:27113`). Los niveles 1 y 2 son
      copias de los del board. La tienda es una copia de «Store page [look_and_feel] DESK», que Alan
      pegó en ese frame. Las versiones anteriores del archivo «Experiencias» ya no existen.
    - Respeta todos los componentes de la librería: solo cambia el contenido.
    - Tiene tres pantallas de escritorio: nivel 1, nivel 2 y tienda. Termina en la tienda porque no
      hay plantilla de ficha de producto.
    - Sportium solo se lee en su tienda, con una excepción que pidió Alan el 11 dic: la primera card
      de «Lo más vendido» del nivel 1 lleva el logo de Sportium y una foto navideña de artículos
      deportivos generada con IA. En el nivel 1 no aparece en los filtros, ni en los productos, ni en
      las marcas.
    - Los datos y las imágenes de los niveles 1 y 2 son reales del Shop salvo las generadas con IA.
      Las imágenes son las fotos de catálogo, los mosaicos y las tarjetas de tienda de la home. Los
      bloques sin datos se ocultan según las reglas de «Casos de uso de los componentes DESK».
    - El nivel 1 ya usa la estructura completa del board de Tecnología (11 dic):
      - Banner con mensaje: «Descubre / Experiencias / que debes vivir».
      - 6 tarjetas grandes y 4 chicas por subcategoría, con los recortes de la home sobre fondo
        violeta y promos reales.
      - Marcas destacadas.
      - Promo exclusiva en Consulta De Valoración.
      - Tarjeta «Top de ventas».
      - La foto del banner y la de «Top de ventas» están generadas con IA. No son del Shop.
    - El nivel 1 pasó a la línea navideña roja y dorada de «¡La magia de Shop!» (11 dic):
      - Banner rojo con resaltado y aro dorados.
      - Tarjetas grandes con foto a sangre. La promo y la categoría van en texto de Figma.
      - Mini cards de foto de 131 px, sin nombre.
      - Panel «Imperdibles en Experiencias» en tonos navideños de la librería: rojo profundo
        (`red/700` a `red/900`) y crema (`yellow/50`, `yellow/100`, `yellow/500`).
      - «Top de ventas» con texto en Figma. Mide lo mismo que las tarjetas de producto.
      - Promo exclusiva con un recorte limpio de la foto de la tienda de Dolorfin, sin texto.
      - 19 experiencias reales distintas en Productos destacados, con su foto del Shop.
      - Esas imágenes están generadas con IA. Imperdibles, Lo más vendido, tiendas oficiales y
        Productos destacados llevan las fotos del Shop.
      - Las versiones navideñas de los 19 productos se guardaron para otros niveles. Están en el
        frame «Banco de imágenes · Navidad (IA)» (`1251:2`), a la derecha de «Sportium», y en
        `portal-web/70-experiencias-y-salud/imagenes/navidad/`.
    - El nivel 2 sigue la estructura del CLP «Tecnología › Computadoras y tablets» (`1254:36911`, 11 dic):
      - Texto introductorio bajo el título. La descripción es propuesta: el Shop no trae una.
      - Chips Sportium y Gotchamania a la izquierda y con flechas, como el árbol. Antes iban
        centrados y sin flechas.
      - Los bloques que estaban ocultos por falta de datos ya se ven, con productos reales que no
        se repiten en Productos destacados: «Imperdibles en Deportes» (4), «Para empezar a moverte»
        (tarjeta de apoyo y 3) y Marcas destacadas con los logos de Sportium y Gotchamanía.
      - Sin etiqueta de descuento, precio anterior ni línea de Préstamo, porque ningún producto de
        Deportes los trae. «Últimas piezas a super precios» se renombró: no hay datos de existencias.
      - El CLP de Tecnología y la nota del nivel 2 se movieron más abajo en el frame para dar lugar.
    - El nivel 2 lleva 28 imágenes generadas con IA, una por tarjeta y ninguna repetida (Productos
      destacados, Imperdibles y carrusel). Cada una corresponde a lo que dice su tarjeta. Están en
      `portal-web/70-experiencias-y-salud/imagenes/deportes/`. El nivel 1 y la tienda ya no repetían imágenes.
    - La primera tarjeta de Productos destacados es «Superpromo»: franja con rayo, borde degradado y
      el precio real, sin descuento inventado.
    - La tarjeta de apoyo del carrusel «Para empezar a moverte» copia el estilo de «Más planes, más
      risas, más tú» del nivel 1 (bokeh rojo, destellos dorados, degradado rojo). Las dos tiendas
      oficiales usan la foto del banner real y solo el logo oficial de cada tienda, tomados de sus
      sitios (`portal-web/70-experiencias-y-salud/imagenes/deportes/tiendas-reales/`), sin precios ni textos y con la
      etiqueta del componente oculta.
    - Los bloques de carrusel, tiendas, marcas y productos del nivel 2 ya no recortan su contenido, y
      se ven las sombras de las tarjetas.
    - **La tienda se rediseñó el 11 dic** para explicar Sportium, sobre el layout de «Store page
      [look_and_feel] DESK» y con los componentes de la librería intactos:
      - Hero «Tu año en movimiento», barra con 5 pestañas (Clases, Inscripciones, Titulares, Paquetes
        y Clubes) y 4 tarjetas: Alberca, Gimnasio, Clases y Canchas, de 195 × 240 como las del nivel 1.
      - 12 mini cards de clases de 195 × 240, en una fila de carrusel como las del nivel 1, y un mosaico «Más que un gimnasio»
        con 7 actividades.
      - Banner «Inscríbete por $1,400» con los 3 pasos de la tienda real, para que quede claro que se
        paga inscripción + paquete.
      - «Más planes para elegir»: el bloque «tarjeta grande + cuadrícula» de la plantilla con 5
        productos reales (los 4 que no estaban en los carruseles y 1 movido desde Paquetes), con su
        imagen del nivel 2, con la etiqueta de promoción y sin precio anterior.
      - Etiqueta de promoción de la librería en cada producto («2 meses sin costo» o «3 meses sin
        costo», según «Paga N meses y recibe M sin costo» del Shop) y bloque «Promociones vigentes hasta
        el 31 de diciembre»: las 8 tarjetas de descuento de la plantilla, una por familia de plan. No
        hay porcentajes ni precio anterior porque el Shop no los trae; falta que Sportium los entregue
        si quiere comunicarlos.
      - Inscripciones, Titulares y Paquetes con los productos, precios y orden del Shop. Cada
        producto lleva la imagen que tiene en el nivel 2, así que ya no se repite la foto.
      - La fila de Inscripciones usa la media card de 206 px de la plantilla («Inscripción + paquete»,
        línea navideña). El panel «Cómo funciona el pago», con las condiciones de la ficha del Shop,
        queda oculto porque no existe en la plantilla. Bloque «Un Sportium cerca de ti» con los 10
        clubes donde el Shop vende. Condesa y Mundo E abren en 2027 y
        no se venden. Los chips no filtran.
      - Validado el 11 dic contra las páginas de los 10 clubes: «Más de 80 clases y talleres» es la
        suma de la red (87; cada club tiene entre 23 y 67), y Escalada y Parkour solo están en 7 y 3
        clubes. La tabla por club está en `portal-web/70-experiencias-y-salud/sportium_oferta-por-club.md`.
      - Sin respuesta de Sportium: qué incluye cada gama, si la inscripción sola da acceso y cuánto
        tarda en llamar.
      - 25 imágenes nuevas generadas con IA, ilustrativas, en `portal-web/70-experiencias-y-salud/imagenes/deportes/tienda/`.
      - Se guardó la versión anterior del archivo en Figma («Antes del rediseño de la store page de
        Sportium»).
    - Faltan las ligas del prototipo: Figma no las acepta mientras «Sportium» sea un frame y no una
      sección. También faltan un filtro de precio y «Ver todos los resultados». El detalle está en
      la nota debajo de cada pantalla.
  - **Salud:** taller de diseño de servicios del 8 dic, en el que Multiplica facilita y Totalplay
    propone. El objetivo real es el financiamiento. Alan armó un borrador del mapa de actores en el
    FigJam «Scratchpad del sprint» (`xdXZPedLkF2EelrSyUwPVK`, sección `1019:18509`).
- **Footer.** Desde el 27 nov lo llevan Beto y Cristina, según el correo de Jorge. Al 9 dic seguía
  sin la validación de Cristina. Las páginas de Alan (Métodos de pago, Preguntas frecuentes y
  Facturación) están en el Figma «Marketplace páginas del footer». Detalle en
  [portal-web/50-footer-y-ayuda/README.md](../portal-web/50-footer-y-ayuda/README.md).
- **Sellers.** El paso 3, Documentos, ya está en alta fidelidad en el Figma «Portal de sellers» de
  Jessica (23 y 24 nov). La revisión de la fase 1 del portal con Mariana (TI), prevista para el 1 dic,
  no está documentada.
- **Videos.** El video de la reunión de líderes se cerró en la v12 (16 nov). El video de logros para
  la fiesta de fin de año (láminas del 2 dic) quedó cancelado o en pausa (7 dic); se retomó el 11 dic y la
  versión vigente es la v8k (15 dic). Ver [`TRASPASO.md`](../TRASPASO.md).

**Reparto de la semana (planning del 2026-10-26, Iván):**

- **Beto** documenta la home en Notion por componente (una página con variantes y reglas para cada
  uno, no una página de la home entera) y cierra las reglas con Odilia. Además revisa el grid y en
  qué punto cambia el número de columnas en responsivo, y pide a Selva los tamaños publicitarios.
  Acordado: el "Ver todo" de tiendas oficiales destacadas es configurable como el resto del
  componente (sin URL configurada, no aparece) y, por ahora, lleva a un directorio manual de
  tiendas o marcas que creará el equipo, porque la búsqueda todavía no puede devolver solo tiendas.
  La URL la definen Leslie o Nayeli. Beto propone que el carrusel muestre de 2 a 8 tiendas y no se
  muestre con una sola.
- **Jessica** dio por cerrado el footer, incluida la versión tablet. Para la landing de sellers
  recordó a Cristina y a Leslie el contenido pendiente; mientras no respondan, se trabaja con el
  actual y se ajusta sobre la marcha. Normaliza con Beto los módulos de categorías y deja a Odilia
  su definición base.

**Fechas conocidas:**

- Las campañas de pago arrancan hacia el 2026-11-02, primero en Google y después en
  Instagram/Facebook. Anabel pide evaluar Meta desde el inicio. No hay reparto por canal aprobado.
- El 2026-11-05, revisión del portal con Presidencia.
- El 2026-11-10, entrega del diseño visual de los correos a sellers.

**Lo que NO se sabe (no inventar):**

- **Product owner y requerimientos.** Jorge Castillo actúa como product owner de la célula de
  diseño desde el 24 nov (ver «Quién coordina»), pero no consta un nombramiento por escrito, su
  cargo formal ni a quién reporta. Alex entrevistaba candidatos a PO desde el 4 nov; no consta que
  haya nombrado a Jorge de forma explícita. Tampoco está claro quién define los requerimientos de
  cada flujo del lado del negocio y de TI, ni el cargo de Adrián.
- **Resultados de dos presentaciones:** la de login y registro A/B a negocio (25 nov) y la de páginas
  de categoría a Anabel (2 dic).
- **El bug del préstamo sin biometría (7 dic):** si se reportó a TI y si ya se corrigió.
- **Fechas de cierre.** No hay ninguna: dirección habló de "el tiempo que tome".
- **Stack del portal.** El del portal publicado no está documentado en este repo:
  [architecture.md](./architecture.md) sigue escrito para el PRD de Web Commerce.
- **Seguimiento de lo entregado.** No consta qué se corrigió de los errores de compra que se
  subieron a Notion. Tampoco qué salió de la revisión con Presidencia.
- **Sellers:**
  - de quién es la app "Totalplay Shop Sellers" de Google Play (última actualización el
    2026-05-25);
  - qué papel tiene Multivende (parece gestión de pedidos y catálogo).
  - Ya resuelto: el onboarding vive en un portal y un CRM propios que construye TI, y se valida
    con César, Sheila y Hugo, de TI.

**Frentes de Alan (al 2026-12-09):**

1. **Responsivos de la PLP**, cuando Beto termine de curar los componentes.
2. **Login y registro:** la auditoría y los datos de Diego.
3. **Discovery de crédito:** preguntas específicas para Roberto. Su correo se le pide a Alex.
4. **Salud:** el mapa de actores, todavía en borrador.
5. **Páginas de categoría:**
   - decidir los 8 filtros de las secciones de referencia;
   - mandar a Nallely el Excel del árbol con el que se prototipó, para que diga qué sigue vigente,
     porque van a limpiar atributos.

**Frentes de Alan de octubre y noviembre (planning del 2026-10-26; estado al 2026-11-09, histórico):**

1. **Por la mañana, los errores de compra a Notion.** Sin diseño: qué falta y qué no carga, porque
   impiden comprar. *Estado:* el 28 oct había unas 10 fichas de checkout y login, ya revisadas por
   Iván, que no habían avanzado; Odilia quedó en pasarlas ella misma a Jira. Los vistos en la sesión:
   - En "Comprar ahora", "Agregar método de pago" abre un formulario de tarjeta sin ayudas visuales
     y no lista las tarjetas guardadas ni el Préstamo, ni a cliente Telco ni a cliente nuevo. Por el
     carrito ("Proceder a pago") sí aparecen.
   - La "dirección de facturación" de la tarjeta se autocompleta con la del contrato y está mal
     nombrada: es la dirección con la que se valida la tarjeta (falta confirmar el término
     correcto). Debería ofrecer reutilizar la del contrato o la de entrega, o capturar otra.
   - Al guardar la tarjeta sigue saliendo "No pudimos confirmar el registro con el servicio".
   - El carrito no se conservó tras el registro de cliente nuevo, y a Iván se le vació sin aviso
     durante la sesión.
   - El checkout del carrito vuelve a pedir los datos del titular de facturación.
   - Al cliente nuevo se le pide la dirección dos veces (registro y compra), con campos y lógica
     distintos, y la del registro no se guarda.
   - El panel "Dirección de instalación / número de cuenta" le aparece al cliente nuevo; Iván no lo
     tenía, hay que volver a subirlo.

   Ya autorizados antes: "Cambiar dirección predeterminada" no deja crear una dirección y "Mis
   direcciones" saca de la compra; alias y teléfono son obligatorios sin avisarlo. Iván pidió
   volver a levantar el requerimiento de direcciones completo, porque el proceso se va a
   simplificar. Detalle previo del checkout:
   [fichas-checkout-cliente-nuevo.md](../portal-web/40-checkout-y-pago/fichas-checkout-cliente-nuevo.md).
2. **El paso de dirección del registro, en wireframe.** No se cambia el flujo de login, solo lo que
   pide este paso: datos completos, validación con pin y geolocalización, y guardado correcto. Se
   entrega a Odilia a nivel wireframe sobre el diseño actual del login, con el flujo de direcciones
   de la super app como base, porque ya está validado (datos básicos, nombre de la dirección, pin
   con geolocalización). Si algo no encaja con el Shop, se decide con Iván.
   Entregado el 2026-10-27, pendiente de revisión de Iván: tres wireframes en
   `portal-web/30-acceso-y-cuenta/wireframes/` (`wireframe-registro-direccion-1-datos-de-la-direccion.png`,
   `-2-marca-la-entrada.png` y `-3-errores.png`) y la ficha de Notion «Registro · Pedir la dirección
   con ubicación en el mapa y los mismos datos que Mi cuenta» (Para revisión UX). El orden es
   **código postal → datos → pin**: el código postal completa alcaldía, ciudad y estado y deja solo
   sus colonias; «Usar mi ubicación» queda como atajo opcional arriba; el pin se marca al final, en
   una segunda pantalla, sobre el mapa ya centrado en la dirección capturada (si no se ubica el punto
   exacto, en la colonia). Es la captura manual de la super app sin su buscador inicial, porque es el
   orden que el registro ya usa, cuesta menos capturar y deja el pin como una confirmación. Mi cuenta
   › Agregar dirección, que hoy empieza por el mapa, pasa al mismo orden. Los archivos
   `-1-ubicacion` y `-2-datos-de-entrega` de la misma carpeta son la primera versión (buscador y mapa
   primero), descartada. *Estado:* Odilia lo aceptó el 28 oct. Falta el visto bueno de Iván, que
   no participa desde el 3 nov.
3. **Registro y onboarding de sellers (frente nuevo).** Hoy el alta es manual: un formulario largo
   que no se puede guardar ni retomar, validaciones a mano de hunters, mesa de control y gobierno
   de proveedor (por ejemplo, del acta constitutiva), y el login se da al final. El objetivo es un
   wizard web responsivo que dé el login desde el primer registro, deje guardar y retomar a medida
   que llegan los documentos y muestre el estado (qué falta, qué documento se rechazó y hay que
   volver a subir), más los correos al seller y al hunter: Odilia pidió rediseñar tres, pero antes
   hay que mapear cuáles se mandan, a quién y cuándo. El login del seller es otra identidad, la de
   Mirakl (la plataforma de marketplace detrás del Shop, conectada con Salesforce Commerce), y se
   piensa desde cero: no sigue las reglas del login de cliente Totalplay. Fuera de alcance:
   dashboard financiero, Mirakl, portal administrativo y CRM.
   *Estado:*
   - **Dar el login desde el primer registro no va.** TI lo rechazó el 6 nov: no se crea usuario
     hasta terminar la afiliación. Solo se aceptó pedir el correo primero para recuperar el avance,
     y eso lo implementa TI.
   - **Dev ya guarda el avance a partir del paso 2** y tiene un seguimiento de la afiliación. Si
     el seller abandona en el paso 1, lo pierde: de ahí lo de pedir el correo primero.
   - **Desde el 9 nov, la parte de Alan es el inventario de componentes** del portal de Dev, para
     que Beto comparta con desarrollo un UI kit coherente con la landing.
   - Las decisiones, lo rechazado y lo abierto están en [sellers.md](./sellers.md).

El análisis del espacio de cuenta (deck "Una cuenta, cuatro puertas", 22 oct) queda aparcado: en
la revisión del 22 oct Anabel pidió no invertirle tiempo.

---

# Rediseño de la app — EN PAUSA desde 2026-10-13 (contexto, no es el foco)

Fue el foco del 2026-10-05 al 2026-10-13, cuando dirección pasó al equipo al portal web. Las
historias de usuario de la app se rehacerán desde cero con el equipo de producto (Adrián), y Jovani
Ruiz ya no está en el proyecto. Lo que sigue se conserva tal cual estaba para poder retomarlo.

El equipo (solo diseño) preparaba el rediseño para que se implementara bien: detectando lagunas y
gaps de negocio y de viabilidad técnica (ver [gaps-rediseno.md](./gaps-rediseno.md)) y dejando el
design system usable por personas y por IA. El líder aceptó ese plan el 2026-10-05.

**Lo que NO se sabe (no inventar):** no hay fechas. Hibrids ya no participa, así que las fechas de
su plan (ver "Roadmap del ecosistema" abajo) probablemente ya no rigen. Desde el 2026-10-07 hay un
product owner (Jovani Ruiz), pero no hay roadmap formal ni devs asignados. Todo lo de aquí es
provisional. Desde el 2026-10-12, Iván y Jovani trabajan posibles MVP de toda la app (el primer alcance
que se entregaría a sistemas), cada uno con su ruta de roadmap, para presentarlos a Alejandro y Anabel.
Jovani prioriza los requerimientos y los negocia con las áreas.

**Fases del plan (borrador en FigJam `MuKqqDqaGZ2MtsIjwustzf`, sección "plan estratégico", no
aprobado en detalle):**

1. Decisiones y accesos — dónde vive el design system corregido, quién edita.
2. Auditoría del design system y de los flujos (gaps D-01, D-02).
3. Foundations (tokens).
4. Componentes.
5. Capa de IA — repositorio maestro (`archivo/repositorio-maestro-borrador/`) y reglas en Markdown.
6. Piloto de IA sobre un flujo, elegido después de la auditoría.

**Se considera "listo" cuando:** la auditoría sale limpia, el piloto con IA funciona y el líder
aprueba.

**Frentes en paralelo de Alan:** (1) perfilamiento progresivo: entender los perfiles de usuario y
cómo se pasa de uno a otro, hasta un prototipo navegable (seguimiento en
[perfilamiento-progresivo.md](./perfilamiento-progresivo.md)); (2) el repositorio maestro compartido, con un
"DS manager" que aprueba las actualizaciones. Desde el 9 oct el repositorio es secundario: avanza según
haya bloqueos en el frente 1, y deberían sumarse Jovani, Rafa y Diego. Y la sesión del backlog de workshops con Alejandro y
Rafa (24 items de Usuario, Invitar usuarios y Perfilamiento; ver `archivo/rediseno-app/sesion-workshop/`).

---

# Web Commerce — EN PAUSA (contexto, no es el foco)

**Web Commerce (Totalplay Shop) deja de ser la prioridad.** Lo que sigue se conserva tal cual
estaba definido para poder retomarlo; el objetivo de "finales de octubre" **ya no rige**. Varias de
sus decisiones bloqueantes son también gaps del rediseño y se siguen en
[gaps-rediseno.md](./gaps-rediseno.md).

**Ojo con el nombre:** esto es el MVP que planteaba nuestro PRD. El portal publicado se llama igual,
Totalplay Shop, pero Sistemas no siguió este PRD (por ejemplo, se entra con teléfono, código por
WhatsApp y contraseña, no con Passkeys). Las fases de abajo no describen ese portal.

## Fase 1 — MVP (objetivo original: finales de octubre, previo al Buen Fin — suspendido)

- [ ] [M-01] Navegación y descubrimiento de catálogo
- [ ] [M-02] Registro e inicio de sesión (Passkeys/FIDO2 + fallback QR)
- [ ] [M-03] Identificación de cliente Totalplay por teléfono
- [ ] [M-04] Carrito unificado multi-seller con multicaptura
- [ ] [M-05] Checkout con tarjeta
- [ ] [M-06] Checkout con Préstamo Totalplay (solo clientes elegibles)
- [ ] [M-07] Autorización biométrica cruzada web → app
- [ ] [M-08] Vinculación de usuario secundario a contrato existente
- [ ] [M-09] Instrumentación de analytics del embudo completo
- [ ] [M-10] Historial y estado de pedidos (añadido en revisión de PRD; sin reembolsos/devoluciones
  hasta que negocio confirme si entran al MVP — ver "Preguntas abiertas" en [prd.md](./prd.md))
- [ ] [S-01] Recomendaciones de producto (Einstein, si aplica al storefront elegido)
- [ ] [S-02] Smart URL / continuidad web-app
- [ ] [S-03] Recuperación de acceso sin depender exclusivamente de OTP

**Objetivo de validación:** confirmar que un visitante público y un cliente Totalplay pueden
completar una compra de principio a fin (con tarjeta, y con Préstamo Totalplay en el caso
elegible) sin cobros duplicados, con el embudo instrumentado y con la aprobación de Seguridad de
Información sobre los flujos de autenticación y pago.

**Decisiones bloqueantes antes de poder ejecutar esta fase con confianza** (ver "por definir" en
[architecture.md](./architecture.md) y "Preguntas abiertas" en [prd.md](./prd.md)):
- Stack del storefront (Storefront Next vs. stack propio sobre AWS).
- Pasarela de pagos con tarjeta.
- Mecanismo de respaldo cuando Passkeys no está disponible.
- Manejo de fallas parciales de pago/captura por seller.
- Reglas de elegibilidad y validación reforzada de Préstamo Totalplay para montos > $2,500,
  incluyendo si un adeudo Telco vencido afecta la elegibilidad (M-06).
- Si reembolsos/devoluciones entran al MVP de Buen Fin (M-10).
- Conflicto de fecha entre el lanzamiento de Web Commerce (finales de octubre) y la entrega del
  sistema de diseño de la app (30 de diciembre) — ver [prd.md](./prd.md#riesgos-y-dependencias-críticas-de-calendario).
- Si Web Commerce depende de CIAM/CDP del ecosistema (hoy inexistentes) para M-02/M-03.

---

## Fase 2 — Mejora sobre validación

<!-- No planificar en detalle hasta cerrar la Fase 1. Candidatas mencionadas por negocio: -->

- [ ] Promociones diferenciadas para clientes Totalplay frente a público general (MVP 2.0).
- [ ] Ratings y reviews de producto, si se priorizan.
- [ ] Ratings/reviews y campañas dinámicas y avanzadas.
- [ ] [C-02] Pago con gemas T-Premia — condicionado a que negocio confirme que "Marketplace" en
  las reglas de T-Premia incluye Web Commerce (ver "Preguntas abiertas" en [prd.md](./prd.md)).

---

## Fase 3 — Escalado

<!-- Vinculado a la visión de "Super App" del ecosistema completo (ver business.md), no exclusivo
     de Web Commerce: -->

- [ ] Mayor integración con wallet / servicios financieros del ecosistema Totalplay.
- [ ] Programa de beneficios y lealtad aplicado también al canal web.
- [ ] Personalización del catálogo y ofertas por perfil de usuario.

---

## Descartado (con motivo)

| Funcionalidad | Motivo del descarte |
|---------------|---------------------|
| Pago mediante QR como nuevo desarrollo | Decisión explícita de negocio de no implementarlo por el momento |
| Ratings y reviews en el MVP | Fuera de alcance salvo que se priorice explícitamente |
| Promociones diferenciadas por segmento en el MVP | Se consideran para una versión posterior (MVP 2.0), no bloquean el lanzamiento del Buen Fin |

---

## Roadmap del ecosistema — app Totalplay (plan original de Hibrids; probablemente no vigente)

Plan de la agencia, que ya no participa. Se conserva como referencia de qué estaba previsto y de
qué dependía (diseño, backend, identidad). **Las fechas del PDF fuente no traen año** (se lee
"Sprint 0: 18 sep – 15 oct", etc.) y no se ha confirmado a qué año corresponden; no usarlas como
compromiso. Ver detalle en [business.md](./business.md#visión-de-ecosistema-hacia-una-super-app).

**Sprints (documento maestro de estrategia, Hibrids):**
- Sprint 0 (sep-oct): Look & Feel + Home + 1 servicio — **15 octubre**.
- Sprint 1 (oct-nov): **MVP funcional de la app** — **3 noviembre**.
- Sprint 2: entrega **20 noviembre**.
- Sprint 3: entrega **19 diciembre**.
- **Sistema de diseño completo: 30 diciembre** — Web Commerce depende de esta entrega para tener
  tokens definitivos (ver [design-system.md](./design-system.md)).

**Bloqueos de MVP de la app señalados por el propio documento:** implementación de CIAM,
integración de CDP, integración de Parrilla de contenido en backend, categorización de productos
en Marketplace, vinculación de cuenta Telco, convenios con plataformas de streaming (Netflix,
Disney, etc.). Varios de estos son compartidos con Web Commerce si consume los mismos servicios
de identidad/contratos (ver [architecture.md](./architecture.md)).

**Roadmap de personalización (ecosistema):** One-to-Many (actual) → One-to-Some (MVP, segmentos)
→ One-to-One (evolución, IA).
