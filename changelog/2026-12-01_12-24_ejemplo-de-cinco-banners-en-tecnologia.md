# Ejemplo de cinco banners en la CLP de Tecnología (A y B)

**Fecha:** 2026-12-01 12:24
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

En el daily del 1 de diciembre se acordó pintar un caso extraordinario para sensibilizar a Anabel: cómo se ve una CLP
con cinco banners. Odi y Christy habían comentado que podría haber hasta cinco a lo largo de la página, y con las
medidas de Page Designer (hero de 1088 × 458 px) se pierde el foco de los productos. Jess repartió el encargo: Alan
pinta el caso con los cinco banners del tamaño de Page Designer y el contraste con uno principal grande y los otros
cuatro al mínimo.

Se armaron dos pantallas completas de Tecnología nivel 1 en la página nueva «ejemplo banner» del archivo
`WyaiH0YVrlOXPQfnQgemSO` (`239:54562`), las dos con el ancho de la versión con medidas del manual (1460 px, columna de
1088 px) y partiendo de esa misma versión (`140:42100`):

| Pantalla | Nodo | Banners | Alto de la página | «Productos destacados» empieza en |
|---|---|---|---|---|
| Versión actual (referencia) | `140:42100` | 1 de 1088 × 458 | 6,641 px | 2,916 px |
| A | `242:39654` | 5 de 1088 × 458 | 8,505 px | 4,314 px |
| B, primera versión (descartada) | `242:41607` | 1 de 1088 × 458 + 4 de 1088 × 240 | 7,633 px | 3,660 px |
| **B, corregida** | `239:55539` | 5 de 908 × 240 (medida nuestra, página de 1280 px) | 7,480 px (1,025 px menos que A) | 3,267 px (1,047 px antes que en A) |

Los cuatro banners extra van en el mismo lugar en las dos pantallas: después del carrusel de subcategorías, después de
Imperdibles, después de Tiendas oficiales y después de Productos destacados. Cada banner lleva una etiqueta con su
número y su medida, y cada pantalla tiene un encabezado con las cifras de arriba.

**Decisiones propias, por confirmar con Jess y Jorge:**
- Medida «propuesta» de B: 1088 × 240 px, es decir, la altura del banner de nuestra versión (240 px) a lo ancho de la
  columna de 1088 px. Son las mismas capas del hero de «Caso de uso DESK» con la foto recorrida igual que allá.
- Los banners 2 a 5 repiten el arte del hero y solo cambian la segunda línea del mensaje («Hasta 18 MSI», «Envío
  gratis», «Lo más visto», «Grandes ofertas»), tomada de textos que ya aparecen en la página.
- Posiciones de los banners: elegidas por Alan y la IA para repartirlos a lo largo de la página, no vienen del acuerdo.

## Corrección de B y banners distintos (12:50)

Alan señaló que B debía llevar las medidas nuestras (página de 1280 px, columna de 908 px, banner de 908 × 240 px) y
no las de Page Designer: la primera versión de B usaba la columna de 1088 px. Alan dejó en la página una copia de
«CLP [Tecnología-Nivel_1]» de nuestra versión (`239:55539`) como base. B se rehízo sobre ese marco: el hero se queda y
se agregaron cuatro banners de 908 × 240 px. La primera versión de B queda en la página con el nombre «versión
anterior (descartada)».

Además pidió banners que no se repitan y sigan la lógica de la navegación. Cada uno lleva una foto generada nueva
(cuatro imágenes de Figma AI, sin logos ni texto) y un mensaje propio, y apunta a un punto distinto del árbol de
Tecnología:

| # | Banner | Destino | Dónde va |
|---|---|---|---|
| 1 | Hero «El Buen Mes · Grandes ofertas en Tecnología» | campaña de Tecnología (nivel 1) | arriba |
| 2 | «Juega sin límites · Videojuegos y consolas» | Videojuegos (nivel 2), que no aparece en las tarjetas de subcategorías | después de las subcategorías |
| 3 | «Marcas originales · Tiendas oficiales en un solo lugar» | Tiendas oficiales | antes del módulo de tiendas oficiales |
| 4 | «Trabaja y estudia · Laptops y tablets hasta 12 MSI» | Computadoras y tablets (nivel 2); el «12 MSI» sale de la tarjeta de esa subcategoría | antes de Productos destacados |
| 5 | «Completa tu setup · Accesorios para tu equipo» | Accesorios de cómputo y tablets (nivel 3) | antes de «Complementa tu equipo» |

Cada banner lleva una etiqueta con su número, su medida y su destino. B tiene encabezado con las cifras y una nota con
la lógica de navegación.

**Pantalla A con los mismos banners (13:05).** Alan pidió hacer lo mismo en A. Los cuatro banners extra de A
(`242:41584`, `242:41561`, `242:41538`, `242:41515`) ahora llevan las mismas fotos y mensajes que los de B, a la medida
de Page Designer (1088 × 458 px), y se movieron al mismo lugar que en B (la primera versión los tenía en otros
lugares). Las fotos se reflejaron en horizontal para que el sujeto quede a la derecha, porque en A la foto cubre todo
el ancho del banner y el degradado tapa la izquierda. A tiene encabezado actualizado y su propia nota de lógica de
navegación (`252:41121`). La primera versión de B se movió a la derecha de la página para que no estorbe.
Las cifras de A no cambian: 8,505 px de alto y «Productos destacados» a 4,314 px.

**Límites:** el ícono de oferta (etiqueta) es el mismo en los cinco banners, porque no se encontró en la biblioteca la
familia de íconos para cambiarlo. Las fotos de A y B son las mismas, recortadas a cada proporción.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`: página «ejemplo banner» nueva, con las pantallas A y B y sus dos encabezados. No se
  tocaron las demás páginas ni las versiones originales.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Tener a mano para la sesión con Anabel el contraste de scroll entre cinco banners grandes y uno grande más cuatro
chicos, con cifras, y poder responder con evidencia si dicen que Amazon usa banners enormes.

**Pendiente:**
- Confirmar con Jess y Jorge la medida de 1088 × 240 y las posiciones de los banners.
- Decidir si el ejemplo se queda en escritorio o también se necesita en tablet y móvil.
