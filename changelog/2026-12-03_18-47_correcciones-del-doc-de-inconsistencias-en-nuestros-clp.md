# Correcciones del doc «Inconsistencias · CLP» en nuestros dos CLP de TV y video

**Fecha:** 2026-12-03 18:47
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

El manager del design system dejó el doc «Inconsistencias · CLP» (Google Doc
`1LweIHGIVqKALaWlrc7P6KFXhYnVuGaBYY0QojnNbpsQ`). Tiene 11 decisiones pendientes (7 para el lunes 7 de diciembre),
8 correcciones en Figma que ya tienen regla y 3 ajustes a la especificación funcional.

Alan pidió aplicar a nuestros dos CLP las correcciones que ya tienen regla: el del manual (`675:14754`) y el de nuestras
medidas (`679:27113`). Se aplicaron tres:

**1. Botones de categoría del mismo ancho.** La regla dice que todos los botones miden lo mismo y que el texto largo se
corta con «…».
- **Dónde:** en nuestras medidas, niveles 2 (`679:22557`) y 3 (`679:23882`). Ahí cada botón medía según su texto. En el
  manual ya medían todos 245.
- **Medida:** 215 px, para que quepan cuatro en la columna de 908. El texto queda centrado.
- **Texto largo:** «Muebles y soportes para TV» se corta como «Muebles y soportes para…».

**2. Precio de opción única.** Los filtros usan casillas y solo Precio es de opción única.
- En los 8 boards (niveles 1 a 4 de las dos versiones), las 5 casillas de Precio se cambiaron por círculos (40 en total).
- **Estilo:** el ícono de Material «radio_button_unchecked», de 24 px y en el mismo gris que las casillas (#E3E3E3). Así
  combina con los demás filtros, que usan casillas de Material.
- No se usó el «Radios Button» de la librería, porque es azul y de 20 px y no combina con las casillas de nuestros filtros.

**3. Ocho filtros en el nivel 4.** La regla pide Precio, Marcas, Envío, 4 propios de la categoría y Descuento. El nivel 4
tenía solo 3 propios: Tamaño de pantalla, Sistema operativo y Tipo de pantalla.
- Se agregó **Conectividad** antes de Descuento, copiado del nivel 2 de cada versión. Sus opciones son HDMI, Wi-Fi, USB,
  RCA y DisplayPort.
- **Por qué Conectividad y no Resolución:** el 2 de diciembre se quitó Resolución del nivel 4 porque solo tenía una opción
  (todo es 4K).
- El panel de filtros crece a 1968 px y sigue más corto que la columna principal, así que la pantalla no cambia de alto.

**Regla de Alan:** nunca se tocan las tres secciones de referencia de la página, aunque el doc apunte a ellas:
- «CLP Niveles cuando sí hay título de sección» (`674:11972`)
- «CLP Niveles cuando no hay título de sección» (`674:8234`)
- «CLP Niveles cuando no hay título de sección TABLET Y MOBILE» (`711:16936`)

Los scripts de esta sesión revisaban que ningún nodo editado estuviera dentro de esas secciones.

**Revisión con capturas.** Se revisaron los botones de los niveles 2 y 3 de nuestras medidas, el filtro de Precio y los
paneles de filtros del nivel 4 en las dos versiones.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso»:
  - **Botones:** `679:22565`, `679:22567`, `679:22569`, `679:22571` (nivel 2) y `679:23890` a `679:23900` (nivel 3).
  - **Precio:** los filtros de Precio de `675:19895`, `675:14755`, `675:16092`, `675:17542`, `679:27114`, `679:22188`,
    `679:23522` y `679:24455`.
  - **Conectividad, nuevo en el nivel 4:** `848:13395` (manual) y `848:13433` (nuestras medidas).

## Por qué

Para que nuestros dos CLP sigan las reglas que ya documentan las fichas de componentes.

**Pendiente, necesita decisión de Alan:**
- **Nombre de la categoría dentro del banner del nivel 1.** Hoy «Tecnología» no aparece en ningún lado del nivel 1,
  porque la imagen de Tavi dice «Tu mundo, más conectado».
- **Listado en 5 columnas.** Los dos CLP están en 4.

**No se tocó:**
- Lo que se decide el lunes 7: las flechas en tablet, el contador del nivel 4, el «Ordenar por» duplicado y la lupa.
- Los «Casos de uso de componentes». Ahí Precio usa casillas y los botones de tablet y mobile miden distinto, así que
  conviene consultarlo con el manager del design system.
- El CLP DEFAULT y las copias viejas del nivel 1 (`626:46110`).
