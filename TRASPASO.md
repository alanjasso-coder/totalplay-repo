# Traspaso · trabajo de Jeremy Jasso en Totalplay

**Corte:** 17 de diciembre de 2026. El 18 dic es el último día de Jeremy en el equipo.
**Para quién:** Jorge Castillo, product owner de la célula de diseño, y el equipo que continúa.
**Cuánto toma leerlo:** unos 10 minutos. Para el detalle de cada frente, sigue las ligas.

## Cómo leer este documento

- Todo lo que dice aquí consta en el repo o en una transcripción. Cada dato lleva la ruta de donde sale.
- **«No consta»** significa que el repo no lo registra. No se completó con suposiciones.
- **«Por asignar»** significa que nadie lo lleva todavía. No hay un reparto escrito: los dueños que aparecen son
  los que las sesiones nombran, y el resto es para que Jorge lo defina.
- El estado de cada frente se resume también en la tabla de [`README.md`](./README.md). Aquí se añade qué sigue,
  quién lo lleva y qué lo frena.

---

## 1. Lo más cercano

| Cuándo | Qué | Dónde |
|---|---|---|
| Semana del 21 dic | **Journey completo de pagos fijos y préstamo**, de la home al checkout, para clientes Telco y no Telco. Lo pidió Cris el 16 dic, antes de mejorar la activación del préstamo. Nadie lo tiene asignado. | [Sesión del 16 dic](./fuentes/transcripciones/2026-12-16_financiamiento-y-experiencia-de-compra.txt) · [discovery de crédito](./portal-web/30-acceso-y-cuenta/discovery-login-registro-y-credito.md) |
| Sin fecha | **Infografía del flujo de trabajo final.** Jorge se la pidió a Jeremy el 14 dic y espera su versión simplificada; después, un tablero en Trello con los pasos. | [Daily del 14 dic](./fuentes/transcripciones/2026-12-14_daily-temporary.txt) · [Brief PLP](./fuentes/transcripciones/2026-12-15_flujo-de-trabajo-brief-plp.txt) |
| Del 18 dic al 4 ene | **Yuvia Figueroa**, dueña de la vertical Servicios / Experiencias, está de vacaciones. Sus comentarios sobre el CLP de Experiencias llegan hasta que vuelva. | [Sesión del 11 dic](./fuentes/transcripciones/2026-12-11_clp-aplicado-a-servicios.txt) |
| 17 dic | **Weekly Alignment de los jueves:** se iba a mostrar la PLP aplicada a Experiencias. No hay transcripción de esa sesión: el resultado no consta. | [Sesión del 11 dic](./fuentes/transcripciones/2026-12-11_clp-aplicado-a-servicios.txt) |
| Sin fecha | **Responsivos de la PLP**, cuando Beto termine de curar los componentes. Antes, el brief de Odilia. | [Roadmap](./docs/roadmap.md) → «PLP» |
| Sin fecha | **Auditar el registro completo.** Falta un número de prueba que dé TI, y que Sheila borre los teléfonos de prueba. (La cuenta con préstamo activo que pide QA es del frente de financiamiento, no de esta auditoría.) | [Auditoría del 17 dic](./portal-web/30-acceso-y-cuenta/auditoria-experta-acceso-y-compra.md) |

---

## 2. Quién es quién

| Persona | Qué hace en este trabajo |
|---|---|
| **Jorge Castillo** | Product owner de la célula de diseño desde el 24 nov. Recibe lo que pide el negocio, lo aterriza y organiza el plan semanal. No tiene acceso a Jira. |
| **Alex** (Alejandro Serrano) | Producto Totalplay. Conduce las revisiones y decide qué se le pide a TI. |
| **Anabel** | Dirección. Aprueba el diseño y fija prioridades. |
| **Odilia («Odi»)** | Producto Totalplay. Historias de usuario, reglas de negocio y casos de uso. Sube los tickets a Jira. |
| **Cristina («Cris»)** | Negocio Totalplay. Valida el footer y la landing de sellers, y pidió el journey de financiamiento. |
| **Roberto** | Plazos fijos y relación con los bancos. No es el dueño del Préstamo Totalplay: lo lleva un área de crédito. |
| **Beto** | Diseño, Multiplica. Cura los componentes, mantiene la fuente de verdad en Navegabilidad y lleva el footer con Cristina. |
| **Jessica («Jess»)** | Diseño, Multiplica. Matriz de componentes, CLP, PLP, ajustes del CLP de Experiencias y el MVP de salud. |
| **Ana Ceci Meza** | Gerente de la web de Marketplace. Su equipo de UX hace el front y su librería es el núcleo del design system. |
| **Nallely** | Opera Page Designer (Salesforce). |
| **Diego Díaz** | Analítica. Puede armar una muestra de 3 meses del flujo de login que se defina. |
| **TI de sellers** | César, Sheila, Hugo y Mariana. |

El detalle y las fuentes de cada rol están en [`docs/roadmap.md`](./docs/roadmap.md) → «Quién coordina».

---

## 3. Por frente

### Login y registro (web)

- **Estado:** en curso.
- **Qué sigue:** llevar los 20 hallazgos de la auditoría del 17 dic a fichas o tickets (no consta que ya lo estén); completar la auditoría del registro; pedirle a Diego la muestra de 3 meses.
- **Dueño:** por asignar. Lo llevaba Jeremy.
- **Frena:** falta un número de prueba de TI para el registro, y hay que borrar los teléfonos de prueba de cliente nuevo (Sheila).
- **Ojo:** el login **ya no pide contraseña**; entra con el código por WhatsApp. Los documentos de octubre y noviembre hablan de código más contraseña. El hallazgo 🔴: el límite de 3 códigos al día deja sin salida.
- **No consta:** el resultado de la presentación A/B del 25 nov, ni que la web mida login o registro.
- **Dónde:** [`portal-web/30-acceso-y-cuenta/`](./portal-web/30-acceso-y-cuenta/README.md) · [auditoría del 17 dic](./portal-web/30-acceso-y-cuenta/auditoria-experta-acceso-y-compra.md) · [dudas abiertas](./portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md)

### Financiamiento en Totalplay Shop (Préstamo Totalplay)

- **Estado:** en curso.
- **Qué sigue:** el journey completo de la sección 1.
- **Dueño:** por asignar. Lo llevaba Jeremy.
- **Reglas dadas el 16 dic:**
  - Al cliente Telco con préstamo se le muestra primero el Préstamo; el botón de Banco Azteca va segundo y solo en el checkout.
  - Al que no es Telco solo se le ofrecen pagos fijos.
  - El plazo por defecto es el más alto disponible. El préstamo solo tiene 3, 5 y 7 plazos.
  - Rostro, INE y contrato no se pueden quitar (regulación). El orden y el cómo se pueden proponer, y el área de crédito los valida.
  - La web no tiene proveedor de biométrico: manda a la app.
- **Frena:** falta una cuenta de prueba con préstamo activo (QA). El logo oficial del Préstamo Totalplay nunca se compartió con diseño.
- **No consta:** si el bug del 7 dic (la web dejó comprar con préstamo sin biometría) se reportó a TI y si se corrigió.
- **Dónde:** [discovery de crédito](./portal-web/30-acceso-y-cuenta/discovery-login-registro-y-credito.md) · [roadmap → Préstamo Totalplay](./docs/roadmap.md) · FigJam, zona 40 del [mapa](./docs/figjam-scratchpad-mapa.md)

### Checkout y plazos fijos

- **Estado:** en curso, junto con financiamiento.
- **Qué sigue:** entrar en el mismo journey de financiamiento. Los plazos fijos se pueden probar ya con productos de Pacar (zapatos).
- **Dueño:** por asignar. Lo llevaba Jeremy.
- **No consta:** qué se corrigió de los errores de compra que se subieron a Notion en octubre.
- **Dónde:** [`portal-web/40-checkout-y-pago/`](./portal-web/40-checkout-y-pago/README.md) · [sesión del 10 dic sobre pagos a plazos](./fuentes/transcripciones/2026-12-10_experiencia-de-pagos-a-plazos.txt). La demo del 10 dic no se grabó; hay capturas.

### Sellers

- **Estado:** entregado a TI (landing y correos). El registro sigue el portal que construyó TI.
- **Qué sigue:** lo abierto está en la tabla «Abierto» de [`docs/sellers.md`](./docs/sellers.md): motivos de rechazo de Mesa de Control (CRM), flujo de «aclaración» (TI), vistas por rol y usuarios de prueba (TI), longitud del código de verificación y el Excel obligatorio en el paso 1.
- **Dueño:** Jessica lleva el Figma «Portal de sellers» y el paso 3, Documentos, en alta fidelidad. El flujo y los documentos los llevaba Jeremy: por asignar.
- **No consta:** la revisión de la fase 1 del portal con Mariana (TI), prevista para el 1 dic. Faltaban imágenes, testimonios reales y la página legal de la landing (estado al 9 nov).
- **Dónde:** [`docs/sellers.md`](./docs/sellers.md) · [`portal-web/60-sellers/`](./portal-web/60-sellers/README.md)

### Categorías (CLP) y PLP

- **Estado:** entregado por Jira. Hechos: la plantilla predeterminada, Moda, Belleza y Bebés en escritorio, tablet y móvil, y Tecnología y TV y Video en escritorio.
- **Qué sigue:**
  - **PLP:** el brief de Odilia primero; después mapear los componentes con la matriz de Jessica; después los responsivos.
  - **Falta decidir** los 8 filtros de las secciones de referencia.
  - **Mandar a Nallely** el Excel del árbol con el que se prototipó, para que diga qué sigue vigente, porque van a limpiar atributos.
  - **Cerrar la barrida de nivel 5 a nivel 4** en las fichas de componentes (acción del 15 dic). No consta que esté cerrada.
  - **Actualizar la barra secundaria** en Figma cuando el equipo de Ana Ceci la envíe.
- **Dueño:** Jessica (matriz y ajustes del CLP) y Beto (curación de componentes, fuente de verdad en Navegabilidad, medidas de banners). Los responsivos de la PLP los llevaba Jeremy: por asignar.
- **Dónde:** [`portal-web/10-catalogo-y-categorias/`](./portal-web/10-catalogo-y-categorias/) · Figma «Navegabilidad» (`MWkhxOKC4UyTPqy5XH61sA`, una página por categoría)

### Experiencias y salud

- **Experiencias (antes Servicios):**
  - **Estado:** prototipo de escritorio Experiencias › Deportes › Sportium (nivel 1, nivel 2 y tienda), en Navegabilidad, página «UI caos de uso», frame «Sportium» (`1179:32799`).
  - **Feedback de Yuvia (11 dic):** en Experiencias todo vendedor es tienda oficial, así que se quita «Marcas destacadas» y queda «Tiendas oficiales». La regla de 50 productos por tienda no encaja, porque sus tiendas tienen muchos menos; Jorge propone una tarjeta de tienda más visual. El banner rojo navideño le recuerda a Cinemex y pide una opción neutra; Jorge quiere presentar primero el rojo y definir con Cristina las reglas de marketing. Sportium y Wax Revolution dejan elegir tienda o sucursal: hay que registrar qué productos llevan variantes.
  - **Qué sigue:** las ligas del prototipo (Figma no las acepta mientras «Sportium» sea un frame y no una sección), un filtro de precio y «Ver todos los resultados». Sportium no ha respondido qué incluye cada gama ni si la inscripción sola da acceso.
  - **Dueño:** Jessica hace los ajustes del CLP de Experiencias desde el 14 dic. El prototipo lo hizo Jeremy.
- **Salud:**
  - **Estado:** taller de diseño de servicios del 8 dic. El objetivo real es el financiamiento. El mapa de actores está en borrador.
  - **MVP de febrero:** mover el catálogo existente de laboratorio, estudios y medicinas a su propia vertical. Lo lidera Jessica. La reserva de citas tipo Doctoralia queda fuera.
  - **Dueño:** Jessica el MVP; el mapa de actores lo llevaba Jeremy: por asignar.
- **Dónde:** [`portal-web/70-experiencias-y-salud/`](./portal-web/70-experiencias-y-salud/) · [oferta de Sportium por club](./portal-web/70-experiencias-y-salud/sportium_oferta-por-club.md) · FigJam, sección `1019:18509` (mapa de actores)

### Footer y páginas de ayuda

- **Estado:** espera la validación de Cristina.
- **Qué sigue:** Beto le dejó 4 decisiones por tomar el 7 dic. De las tres páginas de Jeremy (Métodos de pago, Preguntas frecuentes y Facturación) falta revisarlas con Beto y negocio, y hacer el prototipo y la ficha para TI.
- **Dueño:** Beto y Cristina desde el 27 nov. Si Jeremy sigue a cargo de sus tres páginas no consta; con su salida, quedan con Beto.
- **Dónde:** [`portal-web/50-footer-y-ayuda/`](./portal-web/50-footer-y-ayuda/README.md) · Figma «Marketplace páginas del footer»

### Videos

- **Video de líderes:** cerrado, en la v12 (16 nov).
- **Video de logros (fiesta de fin de año, encargo de Rafa):**
  - **Estado:** la versión vigente es la **v8k**, de 125 s (15 dic), con música A. En 4K: el plan cita `cine_v2_v8k_completo_A_4K_IA.mp4`, pero ese archivo no existe en la carpeta. Sí hay `cine-v2/mezcla/video_cena_fin_de_año4K.mp4` (4K, 125 s, del 14 dic) y `video-corto-40s/loop_video_cena_vozF_4K.mp4` (4K, 66.5 s); no consta que sean la v8k y el teaser v4.
  - **Qué sigue:** que Rafa la valide y una revisión a oído. No consta su validación.
  - **Dueño:** Jeremy. Por asignar.
  - **Aparte:** Jorge bloqueó el video de «bloopers» que pidió Anabel, porque no tiene idea ni material.
- **Dónde:** [`Presentación líderes 2026/`](<./Presentación líderes 2026/README.md>) · [plan para el 4K](<./Presentación líderes 2026/Fin de año/cine-v2/Plan 4K (traspaso para otro agente).md>)
- **Videos:** los 3 vigentes (líderes v12 en 4K, cine v2 v8k en 1080p y teaser v4) están en el [release «Videos vigentes»](https://github.com/alanjasso-coder/totalplay-repo/releases/tag/videos-2026-12-17), privado, en la pestaña Releases del repo. Los demás (más de 120 versiones intermedias, audios y frames, ~14 GB) no están en GitHub. Ver la sección 5.

### Rediseño de la app y Web Commerce

- **Estado:** los dos, en pausa. El rediseño desde el 13 oct; Hibrids ya no participa. Web Commerce es el PRD original y no describe el portal publicado.
- **Dueño:** nadie asignado.
- **Para retomarlos:** [`docs/gaps-rediseno.md`](./docs/gaps-rediseno.md), [`docs/perfilamiento-progresivo.md`](./docs/perfilamiento-progresivo.md), [`archivo/rediseno-app/`](./archivo/rediseno-app/) y [`docs/prd.md`](./docs/prd.md). Las historias de usuario de la app se rehacerán con producto.

---

## 4. Acuerdos del 11 al 16 dic

Hasta hoy estaban solo en las transcripciones. Lo dicho, sin interpretar, está en cada archivo.

**11 dic · CLP aplicado a Servicios** · [transcripción](./fuentes/transcripciones/2026-12-11_clp-aplicado-a-servicios.txt)
- Feedback de Yuvia sobre Experiencias: ver el frente «Experiencias y salud».
- Los jueves hay una alineación de la célula con producto de Marketplace, en piloto, para traer a stakeholders a validar.

**14 dic · Daily** · [transcripción](./fuentes/transcripciones/2026-12-14_daily-temporary.txt)
- El foco de Jeremy era la auditoría de login hasta el checkout y el crédito. Jorge agenda la sesión con Cris y Roberto.
- Jorge le pidió convertir en infografía el texto final del flujo de trabajo.
- **Regla nueva:** avances, requerimientos y «listo X» se reportan por correo con copia al equipo, para dejar trazabilidad.
- Los ajustes del CLP de Experiencias pasan a Jessica.

**15 dic · Ajustes CLP** · [transcripción](./fuentes/transcripciones/2026-12-15_ajustes-clp.txt)
- El título y la descripción de la sección se muestran en los niveles 2 a 4 en todos los breakpoints.
- Category Results: sin paginador. El video de «Lo más vendido» se silencia en vez de repetirse.
- Mini cards: de 4 a N, tomadas del árbol.
- Facetas: las listas largas se expanden en la misma página, sin ventana emergente; el precio usa una barra de rango.
- Las historias de usuario no se cambian después de entregadas.
- **Acciones:**
  - Jeremy: quitar toda referencia al nivel 5 en las fichas y dejarlas en nivel 4. Beto: página fuente de verdad en Navegabilidad, 3 tamaños de banner hero y especificaciones del video.
  - Jorge: preguntar a Adri por el peso del video.

**15 dic · Flujo de trabajo | Brief PLP** · [transcripción](./fuentes/transcripciones/2026-12-15_flujo-de-trabajo-brief-plp.txt)
- La propuesta de Jorge, de 8 etapas (antes 15), se aceptó **como piloto**. Orden: historias de usuario en Jira, solicitud de refinamiento y entrega formal.
- Tres puntos de decisión: la aprobación de Anabel, la revisión de Odilia (backend y Page Designer) y el visto bueno para pruebas.
- La trazabilidad básica es la posición de cada ficha en el backlog y las fechas de release.
- **Nomenclatura:** el equipo se alinea a los nombres de Totalplay. La página de tienda es la «PLP de tienda»; las tiendas chicas usan la PLP por defecto y las grandes, como Telmov, tienen la suya. Odilia manda a Jorge la lista de equivalencias.
- **PLP:** se parte del wireframe existente, homologado con los últimos cambios del CLP. No hay insumo comercial todavía.

**16 dic · Sistema de diseño y componentes de categoría** · [transcripción](./fuentes/transcripciones/2026-12-16_sistema-de-diseno-y-componentes-de-categoria.txt)
- La librería «Total Play Shop · Sistema final» es del equipo de Ana Ceci. Beto la consume cuando la publiquen y, junto con Jeremy, arma casos de uso sobre el CLP general en Navegabilidad.
- **Cambia lo del 15 dic:** Category Results es **PLP, no CLP**. El CLP termina en el nivel 4, el nivel 5 es la lista de resultados y el conteo es el **número exacto** del backend, ya no redondeado.
- Discount Card con el texto arriba y una sola variante. Mini cards cuadradas de 158×158. Un carrusel de Einstein por nivel, con flechas desde la sexta tarjeta y sin «Ver todo». La tarjeta de producto tiene altura fija y máximo 3 colores.
- Anabel pidió ocultar el monto de crédito disponible en el header.
- **Abierto:** si las tarjetas de Einstein llevan etiquetas (Internacional, Pre-venta, Patrocinado, Promo exclusiva) lo decide Odilia; Beto define los colores de Pre-venta y Promo exclusiva.

**16 dic · Financiamiento y experiencia de compra** · [transcripción](./fuentes/transcripciones/2026-12-16_financiamiento-y-experiencia-de-compra.txt)
- Resumido en el frente de financiamiento y en el [discovery de crédito](./portal-web/30-acceso-y-cuenta/discovery-login-registro-y-credito.md).

---

## 5. Lo que se queda sin dueño

| Qué | Situación | Qué hace falta |
|---|---|---|
| **Este repo** | Vive en la cuenta personal de GitHub de Jeremy (`alanjasso-coder`). La subida automática de cada commit corre en su laptop, con una llave y un hook que no viajan con el repo. Al irse, nadie más sube cambios solo. | Transferirlo a la cuenta de Jorge o a una de Multiplica o Totalplay, y revocar la llave de despliegue. Mientras tanto, quien cambie algo trabaja en una rama propia y abre un pull request (ver [`COMO-CONSULTAR.md`](./COMO-CONSULTAR.md)). |
| **Videos y material pesado** | Los 3 videos vigentes están en el [release «Videos vigentes»](https://github.com/alanjasso-coder/totalplay-repo/releases/tag/videos-2026-12-17). Las más de 120 versiones intermedias, los audios y los frames de `Presentación líderes 2026/` (~14 GB) y los 4 PDFs grandes de Hibrids no están en GitHub; solo existen en la laptop de Jeremy. | Copiar a un Drive compartido lo que se quiera conservar, en especial los videos 4K, antes de que devuelva el equipo; el resto se puede descartar. Los PDFs de Hibrids ya están en el Drive, según [su índice](./fuentes/documentacion-contextual/_indice.md). |
| **Archivos de Figma** | El repo guarda notas y ligas, no los diseños. | Antes del 18 dic, comprobar que cada archivo de la tabla siguiente está en el espacio del equipo y no en los borradores de Jeremy. |
| **Notion** | Ya no es la vía de entrega. El plan de pago terminó el 27 nov y la cuenta nueva está a nombre de Alex. | Nada urgente; las fichas viejas están en el repo. |
| **Jira** | Las entregas van por Jira. Lo sube Odilia, porque Jorge no tiene acceso. | Que Jorge consiga el acceso o acuerde con Odilia quién sube cada ticket. |

### Archivos de Figma y FigJam

| Archivo | Tipo | Para qué |
|---|---|---|
| [Scratchpad del sprint](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK/Scratchpad-del-sprint) | FigJam | Todas las notas de trabajo, ordenadas por zonas. Su [mapa](./docs/figjam-scratchpad-mapa.md) y sus [fichas de lectura](./docs/figjam-scratchpad-fichas.md) dicen qué hay en cada sección. |
| [Auditoría experta · acceso y compra](https://www.figma.com/board/eH03dJnjau0Jwc2WFo0AfA) | FigJam | Los 20 hallazgos del 17 dic. También hay una copia en el Scratchpad, zona 30. |
| [Benchmark de servicios](https://www.figma.com/board/Sdh1mSesVrsXdNR3BucgOY) | FigJam | Presentado en el taller del 2 dic. No estaba enlazado en el repo: la clave viene de las notas de Jeremy. |
| [Navegabilidad](https://www.figma.com/design/MWkhxOKC4UyTPqy5XH61sA) | Diseño | CLP por categoría y prototipo de Sportium. |
| [marketplace-UX-UI-refinement](https://www.figma.com/design/C3CXTEKITTvZQWXsqnwSg9/marketplace-UX-UI-refinement) | Diseño | Login, plantilla de tienda y otros. |
| [Marketplace páginas del footer](https://www.figma.com/design/aXlxq4hu8Uh657I8jMao3l/Marketplace-paginas-del-footer) | Diseño | Métodos de pago, Preguntas frecuentes y Facturación. |
| [Landing, onboarding y correos](https://www.figma.com/design/2NzMBuJHrpQgSGhs1hW6lb/Landing-onboarding-y-correos) | Diseño | Sellers. |
| [Imágenes de Page Designer (Tecnología)](https://www.figma.com/design/WyaiH0YVrlOXPQfnQgemSO) | Diseño | Imágenes para producción; la lista está en `portal-web/10-catalogo-y-categorias/paginas-de-categoria/Imagenes-Page-Designer_Tecnologia/carga.csv`. |
| Rediseño de la app (en pausa): [sprint 01](https://www.figma.com/design/je1aXJ7SLy6vZM6yx8xKqH), [02](https://www.figma.com/design/LbKQqb0lXManTTDNc9cplq), [03](https://www.figma.com/design/BhjzUM9wZSosEuwjIKLk6c), [web 04](https://www.figma.com/design/5OjCjUutYclXyc7PZ5DZKn), [foundations](https://www.figma.com/design/ecdaaD2VkGjvYb2TuXm5ss), [design system](https://www.figma.com/design/J0tvhyTKbjPl4C2H1QDMSo) | Diseño | Contexto para retomar el rediseño. |

---

## 6. Dónde está cada cosa

| Necesitas… | Ve a |
|---|---|
| Entender el repo de un vistazo | [`README.md`](./README.md) |
| Consultarlo con tu IA | [`COMO-CONSULTAR.md`](./COMO-CONSULTAR.md) |
| Prioridades y quién decide | [`docs/roadmap.md`](./docs/roadmap.md) |
| Qué se hizo y cuándo | [`changelog/`](./changelog/) (los nombres empiezan por fecha) |
| Los archivos de más de 100 MB (videos y PDF de Hibrids) y los documentos de traspaso | [Drive del equipo](https://drive.google.com/drive/folders/1s8CXZNJuCamkxvNM3yvLXL5d0V-ztKBB): mismo árbol y mismos nombres que este repo, con un Léeme por carpeta |
| Lo dicho en cada sesión | [`fuentes/transcripciones/_indice.md`](./fuentes/transcripciones/_indice.md) |
| Cómo está ordenado el repo | [`docs/estructura-del-repo.md`](./docs/estructura-del-repo.md) |
