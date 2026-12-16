# Correcciones del doc «Inconsistencias · CLP» en las tres secciones de referencia

**Fecha:** 2026-12-03 19:38
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió aplicar las correcciones del bloque 2 del doc «Inconsistencias · CLP» a las tres secciones de referencia de la
página. Antes había pedido no tocarlas (ver `2026-12-03_18-47_correcciones-del-doc-de-inconsistencias-en-nuestros-clp.md`).
Las secciones son:
- «CLP Niveles cuando sí hay título de sección» (`674:11972`)
- «CLP Niveles cuando no hay título de sección» (`674:8234`)
- «CLP Niveles cuando no hay título de sección TABLET Y MOBILE» (`711:16936`)

**1. Filtros sin «Limpiar filtros», rango de precio ni opiniones.**
- **Regla:** esos tres elementos quedan fuera de esta versión.
- **Dónde:** en los 13 paneles de filtros: 8 de desktop, 4 de tablet y el de «Categoria Mobile» (`714:25102`). Los otros
  boards de mobile no muestran panel.
- **Cómo:** se ocultaron, no se borraron, por si vuelven en otra versión. Son 39 capas.
- **Resultado:** el panel baja de 1717 a 1411 px en desktop y a 1383 en tablet. Sigue más corto que la columna principal,
  así que las pantallas no cambian de alto.

**2. Casillas en lugar de círculos, menos en Precio.**
- **Regla:** los filtros usan casillas y solo Precio es de opción única.
- **Dónde:** en cuatro grupos de cada panel. Sus capas se llaman Tamaño de pantalla, Tecnología, Entrega y Beneficios
  Totalplay, y en pantalla se ven como Marcas y tres «Envío». Son 13 controles por panel y 169 en total.
- **Control:** el ícono «check-box-outline-blank» de Shop — Icons, a 20 px para conservar el alto de cada fila. Es el mismo
  ícono que usa el checkbox de Shop — Components.
- **Cómo:** se cambió el componente de la misma capa, sin borrar ni crear capas.
- **Precio** sigue con el «Radios Button» azul que ya tenía.

**3. Botones de categoría del mismo ancho.**
- **Regla:** todos los botones miden lo mismo y el texto largo se corta con «…».
- **Desktop y tablet:** 245 px. Es lo que mide el más largo («Pantallas 75–85 pulgadas») y lo que miden los del CLP del
  manual.
- **Chips de mobile:** 211 px, lo que mide el más largo.
- **Texto:** centrado, y se corta con «…» si no cabe. Con estas medidas no se corta ninguno.
- **Cuántos:** 47 botones en 9 filas.

**4. Nivel 1 sin encabezado aparte.**
- **Regla:** en el nivel 1, el nombre de la categoría va dentro del banner principal.
- **Dónde:** en el nivel 1 de la sección «sí hay título» (`674:11973`). Se ocultó el bloque «Crumbs and header»
  (`674:12265`), que tenía el título «Televisión y Video» y su descripción.
- **No se agregó texto al banner:** ya dice «El Buen Mes · Grandes ofertas en Tecnología». El título que se quitó además
  no coincidía con la categoría del board (Tecnología).
- **Resultado:** la pantalla baja de 5174 a 5035 px. El nivel 1 de las otras dos secciones no tenía encabezado aparte.

**Tabla del doc en Figma.** El check de la fila 3 (`855:13405`) pasó de «Ya cumplía», en gris, a «Corregido». Antes se
refería solo a nuestros CLP, y ahora también está corregido en el board al que apunta el doc.

**Revisión con capturas.** Se revisaron:
- El panel de filtros del nivel 2 de desktop.
- El nivel 1 de la sección «sí hay título».
- Los botones de desktop, tablet y mobile.
- El panel de «Categoria Mobile».

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso»:
  - **Paneles de filtros:**
    - Desktop: `674:8235`, `674:9284`, `674:10274`, `674:11131`, `674:11973`, `674:13028`, `674:14024`, `674:14887`.
    - Tablet: `711:17683`, `711:18543`, `711:19328`, `711:21264`.
    - Mobile: `714:25102`.
  - **Filas de botones:**
    - Desktop: `674:9577`, `674:10567`, `674:13327`, `674:14323`.
    - Tablet: `711:18848`, `711:19633`.
    - Chips de mobile: `711:20103`, `711:20498`, `714:25239`.
  - **Encabezado del nivel 1:** `674:12265`, oculto.
  - **Check de la tabla:** `855:13405`.

## Por qué

Para que las secciones de referencia, que son las que señala el doc, sigan las reglas ya definidas del bloque 2.

**Pendiente, necesita decisión de Alan:**
- **Los 8 filtros.** La regla pide Precio, Marcas, Envío, 4 filtros propios de la categoría y Descuento, y los paneles de
  referencia no tienen esa estructura:
  - El grupo de Precio se titula «Computadoras y tablets».
  - Hay tres grupos «Envío», y uno es en realidad de beneficios: «Con descuento» y «Meses sin intereses con Totalplay».
  - Faltan los 4 filtros propios y Descuento.

  Armarlos requiere decidir el contenido.

**No se tocó:**
- Lo que se decide el lunes 7.
- La lista «Categoría» (Departamento) del panel, que es navegación y no un filtro.
- Las filas de Moda de la tabla. No hay CLP de Moda en esta página.
